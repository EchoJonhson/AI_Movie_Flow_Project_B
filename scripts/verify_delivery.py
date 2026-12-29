#!/usr/bin/env python3
"""
Automated delivery audit for AI_Movie_Flow_Project_B (Stage B6 Hard Stop).
Verifies:
1. All 35 clean delivery PNG files + 5 QC sheets exist and are non-empty.
2. Exact pixel dimensions via macOS `sips`; verifies portrait aspect (H > W) for 9:16 assets.
3. Zero broken relative file references in 00_LibTV_EP01_分镜导入表.csv & 00_LibTV_EP01_导拍与节点连线总表.md.
4. Zero .mp4 files anywhere inside AI_Movie_Flow_Project_B (Hard Stop Boundary compliance).
5. Original template repo /Users/gpr/Documents/Daily/AI_Movie_Flow git working tree is clean.
"""
import csv, json, os, re, subprocess

ROOT = "/Users/gpr/Documents/Daily/AI_Movie_Flow_Project_B"
PACK = os.path.join(ROOT, "04_libtv_import_pack")
AUDIT_OUT = os.path.join(PACK, "_qc_sheets/asset_dimensions_audit.json")

def sips_dims(path):
    out = subprocess.check_output(["sips", "-g", "pixelWidth", "-g", "pixelHeight", path], text=True)
    w = int([l for l in out.splitlines() if "pixelWidth" in l][0].split()[-1])
    h = int([l for l in out.splitlines() if "pixelHeight" in l][0].split()[-1])
    return w, h

clean_pngs = []
for sub in ("01_characters", "02_scenes", "03_props_and_details", "04_ep01_keyframes_9x16"):
    d = os.path.join(PACK, sub)
    for fn in sorted(os.listdir(d)):
        if fn.lower().endswith(".png"):
            p = os.path.join(d, fn)
            w, h = sips_dims(p)
            sz = os.path.getsize(p)
            is_turnaround = "三视图" in fn
            ok_ratio = (w > h) if is_turnaround else (h > w and abs((w/h) - (9/16)) < 0.03)
            clean_pngs.append({
                "folder": sub, "file": f"{sub}/{fn}", "width": w, "height": h,
                "size_bytes": sz, "expected_orientation": "16:9_landscape" if is_turnaround else "9:16_portrait",
                "ratio_ok": ok_ratio
            })

qc_pngs = []
qc_dir = os.path.join(PACK, "_qc_sheets")
for fn in sorted(os.listdir(qc_dir)):
    if fn.lower().endswith(".png"):
        p = os.path.join(qc_dir, fn)
        w, h = sips_dims(p)
        qc_pngs.append({"file": f"_qc_sheets/{fn}", "width": w, "height": h, "size_bytes": os.path.getsize(p)})

# Verify CSV links
csv_path = os.path.join(PACK, "00_LibTV_EP01_分镜导入表.csv")
missing_refs = []
checked_refs = 0
with open(csv_path, encoding="utf-8-sig") as f:
    reader = csv.DictReader(f)
    rows = list(reader)
    for row in rows:
        for col in ("character_ref_files", "scene_ref_file", "prop_or_detail_ref_file", "first_frame_file", "last_frame_file"):
            val = (row.get(col) or "").strip()
            if not val or val.upper() in ("NONE", "—", "-"):
                continue
            for part in [p.strip() for p in val.split(";") if p.strip()]:
                checked_refs += 1
                if not os.path.exists(os.path.join(PACK, part)):
                    missing_refs.append({"source": "CSV", "shot": row["shot_id"], "col": col, "ref": part})

# Verify MD links
md_path = os.path.join(PACK, "00_LibTV_EP01_导拍与节点连线总表.md")
md_txt = open(md_path, encoding="utf-8").read()
md_refs = set(re.findall(r"(?:01_characters|02_scenes|03_props_and_details|04_ep01_keyframes_9x16)/[^\s`\"',;)]+\.png", md_txt))
for r in sorted(md_refs):
    checked_refs += 1
    if not os.path.exists(os.path.join(PACK, r)):
        missing_refs.append({"source": "MD", "ref": r})

# Check zero .mp4 files
mp4_files = []
for dp, _, fns in os.walk(ROOT):
    for fn in fns:
        if fn.lower().endswith(".mp4"):
            mp4_files.append(os.path.join(dp, fn))

# Check original repo clean
git_status = subprocess.check_output(["git", "-C", "/Users/gpr/Documents/Daily/AI_Movie_Flow", "status", "--short"], text=True).strip()

summary = {
    "clean_delivery_png_count": len(clean_pngs),
    "expected_clean_delivery_png_count": 35,
    "qc_sheet_png_count": len(qc_pngs),
    "expected_qc_sheet_png_count": 5,
    "csv_shot_rows": len(rows),
    "checked_relative_refs": checked_refs,
    "missing_refs": missing_refs,
    "ratio_failures": [x for x in clean_pngs if not x["ratio_ok"]],
    "mp4_files_found": mp4_files,
    "template_repo_git_dirty": git_status,
    "clean_assets": clean_pngs,
    "qc_sheets": qc_pngs,
    "all_checks_pass": (
        len(clean_pngs) == 35
        and len(qc_pngs) == 5
        and len(rows) == 16
        and not missing_refs
        and not [x for x in clean_pngs if not x["ratio_ok"]]
        and len(mp4_files) == 0
        and git_status == ""
    )
}
with open(AUDIT_OUT, "w", encoding="utf-8") as f:
    json.dump(summary, f, ensure_ascii=False, indent=2)

print(json.dumps({k: v for k, v in summary.items() if k not in ("clean_assets", "qc_sheets")}, ensure_ascii=False, indent=2))
