#!/usr/bin/env python3
"""
Pure stdlib PNG contact sheet builder (uses macOS /usr/bin/sips to decode PNG -> BMP,
then composites tiles with crisp 5x7 bitmap labels + translucent red 20% bottom safe-zone dashed line,
and writes clean PNG via zlib+struct — ZERO external Python dependencies required!).
"""
import os, struct, subprocess, tempfile, zlib

BASE = "/Users/gpr/Documents/Daily/AI_Movie_Flow_Project_B/04_libtv_import_pack"
QC_DIR = os.path.join(BASE, "_qc_sheets")
os.makedirs(QC_DIR, exist_ok=True)

# Compact 5x7 bitmap font for ASCII uppercase/digits/_/-/.
FONT = {
    "A": ["01110","10001","10001","11111","10001","10001","10001"],
    "B": ["11110","10001","10001","11110","10001","10001","11110"],
    "C": ["01110","10001","10000","10000","10000","10001","01110"],
    "D": ["11100","10010","10001","10001","10001","10010","11100"],
    "E": ["11111","10000","10000","11110","10000","10000","11111"],
    "F": ["11111","10000","10000","11110","10000","10000","10000"],
    "G": ["01110","10001","10000","10111","10001","10001","01110"],
    "H": ["10001","10001","10001","11111","10001","10001","10001"],
    "I": ["01110","00100","00100","00100","00100","00100","01110"],
    "J": ["00111","00010","00010","00010","10010","10010","01100"],
    "K": ["10001","10010","10100","11000","10100","10010","10001"],
    "L": ["10000","10000","10000","10000","10000","10000","11111"],
    "M": ["10001","11011","10101","10101","10001","10001","10001"],
    "N": ["10001","11001","10101","10011","10001","10001","10001"],
    "O": ["01110","10001","10001","10001","10001","10001","01110"],
    "P": ["11110","10001","10001","11110","10000","10000","10000"],
    "Q": ["01110","10001","10001","10001","10101","10010","01101"],
    "R": ["11110","10001","10001","11110","10100","10010","10001"],
    "S": ["01111","10000","10000","01110","00001","00001","11110"],
    "T": ["11111","00100","00100","00100","00100","00100","00100"],
    "U": ["10001","10001","10001","10001","10001","10001","01110"],
    "V": ["10001","10001","10001","10001","10001","01010","00100"],
    "W": ["10001","10001","10001","10101","10101","11011","10001"],
    "X": ["10001","10001","01010","00100","01010","10001","10001"],
    "Y": ["10001","10001","01010","00100","00100","00100","00100"],
    "Z": ["11111","00001","00010","00100","01000","10000","11111"],
    "0": ["01110","10011","10101","10101","11001","10001","01110"],
    "1": ["00100","01100","00100","00100","00100","00100","01110"],
    "2": ["01110","10001","00001","00110","01000","10000","11111"],
    "3": ["11110","00001","00001","01110","00001","00001","11110"],
    "4": ["00010","00110","01010","10010","11111","00010","00010"],
    "5": ["11111","10000","11110","00001","00001","10001","01110"],
    "6": ["01110","10000","11110","10001","10001","10001","01110"],
    "7": ["11111","00001","00010","00100","01000","01000","01000"],
    "8": ["01110","10001","10001","01110","10001","10001","01110"],
    "9": ["01110","10001","10001","01111","00001","00001","01110"],
    "_": ["00000","00000","00000","00000","00000","00000","11111"],
    "-": ["00000","00000","00000","11111","00000","00000","00000"],
    ":": ["00000","00100","00100","00000","00100","00100","00000"],
    "/": ["00001","00010","00010","00100","01000","01000","10000"],
    " ": ["00000","00000","00000","00000","00000","00000","00000"],
    ".": ["00000","00000","00000","00000","00000","01100","01100"],
}

def read_bmp_rgb(path):
    with open(path, "rb") as f:
        data = f.read()
    bf_off = struct.unpack_from("<I", data, 10)[0]
    w, h = struct.unpack_from("<ii", data, 18)
    bpp = struct.unpack_from("<H", data, 28)[0]
    top_down = h < 0
    h = abs(h)
    row_bytes = ((w * bpp + 31) // 32) * 4
    rows = []
    for y in range(h):
        sy = y if top_down else (h - 1 - y)
        off = bf_off + sy * row_bytes
        row = bytearray(w * 3)
        if bpp == 32:
            for x in range(w):
                b, g, r, _ = data[off + x*4 : off + x*4 + 4]
                row[x*3:x*3+3] = (r, g, b)
        elif bpp == 24:
            for x in range(w):
                b, g, r = data[off + x*3 : off + x*3 + 3]
                row[x*3:x*3+3] = (r, g, b)
        else:
            raise ValueError(f"Unsupported BMP bpp={bpp}")
        rows.append(row)
    return w, h, rows

def save_png(path, w, h, buf):
    raw = bytearray()
    stride = w * 3
    for y in range(h):
        raw.append(0)
        raw.extend(buf[y*stride:(y+1)*stride])
    def chunk(ctype, data):
        c = ctype + data
        return struct.pack(">I", len(data)) + c + struct.pack(">I", zlib.crc32(c) & 0xffffffff)
    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(bytes(raw), 6)) + chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)

def draw_text(buf, cw, ch, x0, y0, text, color=(240, 244, 248), scale=2):
    text = text.upper()
    cx = x0
    for ch_c in text:
        g = FONT.get(ch_c, FONT[" "])
        for ry, line in enumerate(g):
            for rx, bit in enumerate(line):
                if bit == "1":
                    for dy in range(scale):
                        for dx in range(scale):
                            px, py = cx + rx*scale + dx, y0 + ry*scale + dy
                            if 0 <= px < cw and 0 <= py < ch:
                                idx = (py*cw + px)*3
                                buf[idx:idx+3] = color
        cx += 6 * scale

def fit_bmp(src_png, target_w, target_h, tmpdir, idx):
    bmp = os.path.join(tmpdir, f"t_{idx}.bmp")
    # Scale to fit bounding box while preserving aspect ratio via sips -Z
    # First read dims
    out = subprocess.check_output(["sips", "-g", "pixelWidth", "-g", "pixelHeight", src_png], text=True)
    sw = int([l for l in out.splitlines() if "pixelWidth" in l][0].split()[-1])
    sh = int([l for l in out.splitlines() if "pixelHeight" in l][0].split()[-1])
    scale = min(target_w / sw, target_h / sh)
    nw, nh = max(1, int(round(sw * scale))), max(1, int(round(sh * scale)))
    subprocess.run(["sips", "-z", str(nh), str(nw), "-s", "format", "bmp", src_png, "--out", bmp],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    return read_bmp_rgb(bmp)

def make_sheet(out_name, title, items, cols, cell_w, cell_h, draw_safe_zone=True):
    pad = 20
    header_h = 56
    label_h = 34
    rows = (len(items) + cols - 1) // cols
    cw = pad + cols * (cell_w + pad)
    ch = header_h + rows * (cell_h + label_h + pad) + pad
    buf = bytearray([18, 22, 28] * (cw * ch))
    draw_text(buf, cw, ch, pad, 16, title, color=(245, 200, 120), scale=3)

    with tempfile.TemporaryDirectory() as tmpdir:
        for i, (label, rel_path) in enumerate(items):
            r, c = divmod(i, cols)
            tx = pad + c * (cell_w + pad)
            ty = header_h + r * (cell_h + label_h + pad)
            # Subtle tile frame
            for x in range(tx-1, tx+cell_w+1):
                for y in (ty-1, ty+cell_h):
                    if 0 <= x < cw and 0 <= y < ch:
                        idx = (y*cw+x)*3; buf[idx:idx+3] = (62, 74, 88)
            for y in range(ty-1, ty+cell_h+1):
                for x in (tx-1, tx+cell_w):
                    if 0 <= x < cw and 0 <= y < ch:
                        idx = (y*cw+x)*3; buf[idx:idx+3] = (62, 74, 88)
            full_path = os.path.join(BASE, rel_path)
            if os.path.exists(full_path):
                w, h, pixels = fit_bmp(full_path, cell_w, cell_h, tmpdir, i)
                ox = tx + (cell_w - w) // 2
                oy = ty + (cell_h - h) // 2
                for y in range(h):
                    dst_off = ((oy + y) * cw + ox) * 3
                    buf[dst_off:dst_off + w*3] = pixels[y]
                # Draw bottom 20% caption safe-zone dashed red line on portrait (h > w) frames
                if draw_safe_zone and h > w:
                    sy = oy + int(h * 0.80)
                    for x in range(ox, ox + w):
                        if (x // 6) % 2 == 0:
                            for dy in (0, 1):
                                py = sy + dy
                                if 0 <= py < ch:
                                    idx = (py*cw + x)*3
                                    buf[idx:idx+3] = (235, 72, 72)
                    # Also faint 12% top headroom line (cyan)
                    hy = oy + int(h * 0.12)
                    for x in range(ox, ox + w):
                        if (x // 8) % 2 == 0:
                            idx = (hy*cw + x)*3
                            buf[idx:idx+3] = (80, 195, 225)
            else:
                draw_text(buf, cw, ch, tx + 16, ty + cell_h//2, "MISSING", color=(240, 80, 80), scale=2)
            draw_text(buf, cw, ch, tx + 4, ty + cell_h + 10, label, color=(225, 232, 240), scale=2)

    out_path = os.path.join(QC_DIR, out_name)
    save_png(out_path, cw, ch, buf)
    print(f"WROTE {out_path} ({cw}x{ch})")

def main():
    make_sheet(
        "QC_01_characters_assets.png",
        "QC01 GLOBAL CHARACTERS (CYAN=12% HEAD / RED=20% SAFE)",
        [
            ("CHR_01 PORTRAIT 9X16", "01_characters/CHR_01_沈知微_LOOK_A_定妆立绘_9x16.png"),
            ("CHR_01 4-VIEW SHEET", "01_characters/CHR_01_沈知微_LOOK_A_三视图.png"),
            ("CHR_02 PORTRAIT 9X16", "01_characters/CHR_02_陆沉舟_LOOK_A_定妆立绘_9x16.png"),
            ("CHR_02 4-VIEW SHEET", "01_characters/CHR_02_陆沉舟_LOOK_A_三视图.png"),
            ("CHR_03 PORTRAIT 9X16", "01_characters/CHR_03_周叙白_LOOK_A_定妆立绘_9x16.png"),
            ("CHR_03 4-VIEW SHEET", "01_characters/CHR_03_周叙白_LOOK_A_三视图.png"),
        ],
        cols=2, cell_w=460, cell_h=440, draw_safe_zone=True
    )
    make_sheet(
        "QC_02_scenes_and_props.png",
        "QC02 SCENES (MAIN+REV) AND HERO PROPS 9X16",
        [
            ("LOC_01 MASTER 9X16", "02_scenes/LOC_01_天衡听证签约厅_主视角_9x16.png"),
            ("LOC_01 REVERSE 9X16", "02_scenes/LOC_01_天衡听证签约厅_反打视角_9x16.png"),
            ("LOC_02 MASTER 9X16", "02_scenes/LOC_02_地下声纹鉴定舱_主视角_9x16.png"),
            ("LOC_02 REVERSE 9X16", "02_scenes/LOC_02_地下声纹鉴定舱_反打视角_9x16.png"),
            ("PRP_01 DRIVE 9X16", "03_props_and_details/PRP_01_加密声纹母带盘_设定图.png"),
            ("PRP_02 FORK 9X16", "03_props_and_details/PRP_02_缺口基准音叉_设定图.png"),
        ],
        cols=3, cell_w=270, cell_h=480, draw_safe_zone=True
    )
    make_sheet(
        "QC_03_ep01_insert_details.png",
        "QC03 EP01 INSERT DETAIL CUTAWAYS 9X16",
        [
            ("EP01_DET_01 DRIVE", "03_props_and_details/EP01_DET_01_母带拍案微距_9x16.png"),
            ("EP01_DET_02 FORK", "03_props_and_details/EP01_DET_02_缺口音叉激振特写_9x16.png"),
            ("EP01_DET_03 CHAMPAGNE", "03_props_and_details/EP01_DET_03_香槟倾洒碎光_9x16.png"),
            ("EP01_DET_04 EYE WAVE", "03_props_and_details/EP01_DET_04_沈知微瞳孔倒影极特写_9x16.png"),
        ],
        cols=4, cell_w=260, cell_h=462, draw_safe_zone=True
    )
    make_sheet(
        "QC_04_ep01_keyframes_SH01_SH08.png",
        "QC04 EP01 KEYFRAMES S01_SH01..SH08 + SH02 END",
        [
            ("SH01 FIRST", "04_ep01_keyframes_9x16/EP01_S01_SH01_首帧.png"),
            ("SH02 FIRST", "04_ep01_keyframes_9x16/EP01_S01_SH02_首帧.png"),
            ("SH02 LAST", "04_ep01_keyframes_9x16/EP01_S01_SH02_尾帧.png"),
            ("SH03 FIRST", "04_ep01_keyframes_9x16/EP01_S01_SH03_首帧.png"),
            ("SH04 FIRST", "04_ep01_keyframes_9x16/EP01_S01_SH04_首帧.png"),
            ("SH05 FIRST", "04_ep01_keyframes_9x16/EP01_S01_SH05_首帧.png"),
            ("SH06 FIRST", "04_ep01_keyframes_9x16/EP01_S01_SH06_首帧.png"),
            ("SH07 FIRST", "04_ep01_keyframes_9x16/EP01_S01_SH07_首帧.png"),
            ("SH08 FIRST", "04_ep01_keyframes_9x16/EP01_S01_SH08_首帧.png"),
        ],
        cols=3, cell_w=260, cell_h=462, draw_safe_zone=True
    )
    make_sheet(
        "QC_05_ep01_keyframes_SH09_SH16.png",
        "QC05 EP01 KEYFRAMES S01_SH09..S02_SH03 + ENDS",
        [
            ("SH09 FIRST", "04_ep01_keyframes_9x16/EP01_S01_SH09_首帧.png"),
            ("SH09 LAST", "04_ep01_keyframes_9x16/EP01_S01_SH09_尾帧.png"),
            ("SH10 FIRST", "04_ep01_keyframes_9x16/EP01_S01_SH10_首帧.png"),
            ("SH11 FIRST", "04_ep01_keyframes_9x16/EP01_S01_SH11_首帧.png"),
            ("SH12 FIRST", "04_ep01_keyframes_9x16/EP01_S01_SH12_首帧.png"),
            ("SH13 FIRST", "04_ep01_keyframes_9x16/EP01_S01_SH13_首帧.png"),
            ("S02_SH01 FIRST", "04_ep01_keyframes_9x16/EP01_S02_SH01_首帧.png"),
            ("S02_SH02 FIRST", "04_ep01_keyframes_9x16/EP01_S02_SH02_首帧.png"),
            ("S02_SH03 FIRST", "04_ep01_keyframes_9x16/EP01_S02_SH03_首帧.png"),
            ("S02_SH03 LAST", "04_ep01_keyframes_9x16/EP01_S02_SH03_尾帧.png"),
        ],
        cols=4, cell_w=240, cell_h=426, draw_safe_zone=True
    )

if __name__ == "__main__":
    main()
