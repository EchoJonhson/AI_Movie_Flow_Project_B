# 《第七秒不在场》EP01 — LibTV 无限画布导拍与节点连线总表

> **剧名 / 集数**：《第七秒不在场》 · `EP01：《那七秒的呼吸》`  
> **画幅 / 安全区标准**：`9:16` 竖屏｜头顶留 `10%–14%` 呼吸空间｜**底部 `18%–22%` 强制留作花字/字幕安全区**  
> **总镜数 / 档位总长**：**16 镜**（14 × `5s` + 2 × `10s` = **`90s` 原始生成档位**，剪辑成片目标 **`88.5s`**）｜纯对白+OS汉字 **`290 字`**  
> **素材纯净声明**：`01_characters/`、`02_scenes/`、`03_props_and_details/`、`04_ep01_keyframes_9x16/` 内 **全部 35 张 PNG 均为零文字、零角标、零 UI 框、零水印的纯净素材**（带编号与 20% 红色安全线校验图隔离保存在 `_qc_sheets/`）。

---

## 🚀 LibTV 三步快速导入与节点连线上手指引

1. **第一步｜整包拖入资产面板**：打开 LibTV 无限画布新建 `9:16` 项目，将本目录下的 `01_characters/`、`02_scenes/`、`03_props_and_details/`、`04_ep01_keyframes_9x16/` 四个文件夹整体拖入画布素材区；建议同时用 Excel/Numbers 打开 `00_LibTV_EP01_分镜导入表.csv` 作为进度勾选单。
2. **第二步｜按镜搭建图生视频节点（单首帧 / 首尾帧）**：
   - **常规单镜（13 镜）**：创建 Kling / Seedance / MiniMax **`首帧 I2V`** 节点 → 挂入对应 `EP01_Sxx_SHxx_首帧.png` + 该镜标注的角色/场景/道具参考图 → 选择建议时长档位（`5s` 或 `10s`）→ 粘贴下文**中/英文动态运镜提示词**。
   - **首尾帧过渡关键镜（3 镜：`SH02`、`SH09`、`S02_SH03`）**：改用 **`首尾帧过渡 I2V`** 节点 → 同时挂入 `_首帧.png` 与 `_尾帧.png`，运镜自然丝滑零崩坏！
3. **第三步｜精准分流配音与对口型节点（省算力、防口型崩坏）**：
   - 凡标有 **`[开口对白-需走LibTV对口型]`**：先按 `VOICE_ID` 合成对应干声 WAV，再连入 LibTV 对口型节点驱动（*注：因沙盒内无法实测本地中文 TTS，导入后建议重点复听 **`L02`、`L05`、`L11`、`L13`、`L15`** 的停顿气口*）。
   - 凡标有 **`[内心OS/旁白-闭嘴微表情免对口型]`**、**`[画外音反应镜-闭嘴免对口型]`** 或 **`[无对白-氛围转场]`**：**直接跳过对口型节点**，保留原生闭嘴微表情并在剪辑轨铺入配音/音效即可！

---

## 逐镜 LibTV 节点连线与导拍卡（EP01_S01_SH01 → EP01_S02_SH03）

### 1. `EP01_S01_SH01` ｜ 建议档位：**`5s`** ｜ `S01`（`0.0–5.0s`）
- **节点类型**：`首帧 I2V` + `对口型节点`
- **挂载素材清单**：
  - 首帧：`04_ep01_keyframes_9x16/EP01_S01_SH01_首帧.png`
  - 角色：`01_characters/CHR_01_沈知微_LOOK_A_定妆立绘_9x16.png`、`01_characters/CHR_01_沈知微_LOOK_A_三视图.png`
  - 场景：`02_scenes/LOC_01_天衡听证签约厅_主视角_9x16.png`
  - 道具/插镜：`03_props_and_details/PRP_01_加密声纹母带盘_设定图.png`（剪辑可叠切 `03_props_and_details/EP01_DET_01_母带拍案微距_9x16.png`）
- **动态运镜词（中文）**：固定微俯斜切机位极其克制地缓推 5%；沈知微冷白手指重压桌面钛银母带盘使其琥珀导光条微微亮起，随后她下颌微抬、目光锐利直刺前方，自然开口说话，神情冷厉克制；雨夜冷光在胡桃木桌面细微呼吸流动，保持底部暗木纹区域稳定。
- **Motion Prompt (EN)**：`Subtle locked-off slight high-angle frame with a very slow 5% dolly-in; Shen Zhiwei's hand holds the titanium forensic drive pressed firmly on the dark walnut table as its narrow amber LED strip gently pulses brighter, then she lifts her gaze coldly forward and speaks with restrained, razor-sharp articulation; bottom 20% dark wood stays clean.`
- **口型与台词**：**`[开口对白-需走LibTV对口型]`** ｜ `CHR_01` (`VOICE_CHR_01_ZH_FEMALE_COOL_ALTO`) ｜ 语速估算 `2.5s`（余量 `+2.5s`）
  > “这七秒空白，你剪得真干净。”
- **情绪与音效卡点**：冷厉克制、字字砸地（黄金前 3 秒暴击钩子）｜音效：母带重拍胡桃木桌面闷响 + 琥珀导光槽微鸣。

### 2. `EP01_S01_SH02` ｜ 建议档位：**`5s`** ｜ `S01`（`5.0–10.0s`）
- **节点类型**：**`首尾帧过渡 I2V`**（免对口型）
- **挂载素材清单**：
  - 首帧：`04_ep01_keyframes_9x16/EP01_S01_SH02_首帧.png`
  - 尾帧：`04_ep01_keyframes_9x16/EP01_S01_SH02_尾帧.png`
  - 角色：`01_characters/CHR_01_沈知微_LOOK_A_定妆立绘_9x16.png`、`01_characters/CHR_01_沈知微_LOOK_A_三视图.png`
  - 场景：`02_scenes/LOC_01_天衡听证签约厅_反打视角_9x16.png`
- **动态运镜词（中文）**：镜头平稳纵向后拉兼微跟拍，从双扇胡桃木大门逆光剪影平滑过渡至尾帧暖琥珀吊灯主光区；沈知微步履沉稳向前走来站定，墨黑风衣下摆自然轻摆，发丝微动，左耳哑光银耳夹闪过一丝冷光，全程双唇紧闭、眼神决绝直视前方。
- **Motion Prompt (EN)**：`Smooth stabilized dolly-back tracking smoothly from the backlit double walnut doors first frame to the warm amber-lit key zone last frame; Shen Zhiwei walks forward with poised calm determination and comes to a crisp stop, coat swaying naturally, left silver ear cuff catching a faint highlight. Lips remain firmly closed throughout.`
- **口型与台词**：**`[内心OS/旁白-闭嘴微表情免对口型]`** ｜ `CHR_01` (`VOICE_CHR_01_ZH_FEMALE_COOL_ALTO`) ｜ 语速估算 `4.6s`（余量 `+0.4s`，*复核提示：可微留 J-cut 入下镜*）
  > “三年前你偷走我的算法，今天就当众连本带利还回来。”
- **情绪与音效卡点**：冷静决绝内心独白｜音效：皮靴叩击静音地板声 + 大提琴低音起势。

### 3. `EP01_S01_SH03` ｜ 建议档位：**`5s`** ｜ `S01`（`10.0–15.0s`）
- **节点类型**：`首帧 I2V` + `对口型节点`
- **挂载素材清单**：
  - 首帧：`04_ep01_keyframes_9x16/EP01_S01_SH03_首帧.png`
  - 角色：`01_characters/CHR_03_周叙白_LOOK_A_定妆立绘_9x16.png`、`01_characters/CHR_03_周叙白_LOOK_A_三视图.png`
  - 场景：`02_scenes/LOC_01_天衡听证签约厅_主视角_9x16.png`
- **动态运镜词（中文）**：中近景镜头极为轻微右移蓄势；周叙白先是微不可察地顿住半拍，随后眉梢挑起一丝倨傲冷笑，自然开口轻蔑嘲讽；左翻领镀金音叉胸针随肩部呼吸闪烁微弱暖光，背景冷青雨滴微滑。
- **Motion Prompt (EN)**：`Gentle slow subtle lateral camera drift in medium close-up; Zhou Xubai pauses for a tiny beat, arches one brow into an arrogant faint smirk and speaks condescendingly; gold tuning-fork lapel pin glints subtly; faint rain streaks blur behind him.`
- **口型与台词**：**`[开口对白-需走LibTV对口型]`** ｜ `CHR_03` (`VOICE_CHR_03_ZH_MALE_SMOOTH_TENOR`) ｜ 语速估算 `4.2s`（余量 `+0.8s`）
  > “一个被行业除名的罪人，也配闯百亿并购签约厅？”
- **情绪与音效卡点**：轻蔑挑眉、倨傲冷笑｜音效：皮椅轻响 + 窗外暴雨低频环境音。

### 4. `EP01_S01_SH04` ｜ 建议档位：**`5s`** ｜ `S01`（`15.0–20.0s`）
- **节点类型**：`首帧 I2V` + `对口型节点`
- **挂载素材清单**：
  - 首帧：`04_ep01_keyframes_9x16/EP01_S01_SH04_首帧.png`
  - 角色：`01_characters/CHR_03_周叙白_LOOK_A_定妆立绘_9x16.png`、`01_characters/CHR_03_周叙白_LOOK_A_三视图.png`
  - 场景：`02_scenes/LOC_01_天衡听证签约厅_主视角_9x16.png`
- **动态运镜词（中文）**：微仰中景镜头快速微推 8% 制造压迫感；周叙白身体略微前倾，右手撑住桌沿、左手有力抬起朝门外方向傲慢挥斥清场，嘴唇自然有力张合呵斥；珍珠白西装肩线随动作自然牵动，无夸张扭曲变形。
- **Motion Prompt (EN)**：`Subtle low-angle 8% push-in for escalating tension; Zhou Xubai leans slightly forward and sharply gestures toward the exit doors with one hand while shouting arrogantly with crisp natural speech motion; pearl-white suit creases naturally, 5 fingers accurate.`
- **口型与台词**：**`[开口对白-需走LibTV对口型]`** ｜ `CHR_03` (`VOICE_CHR_03_ZH_MALE_SMOOTH_TENOR`) ｜ 语速估算 `2.4s`（余量 `+2.6s`）
  > “叫安保，把疯女人轰出去！”
- **情绪与音效卡点**：陡然拔高音量、嚣张清场｜音效：手掌拍桌震响 + 急促节奏顿挫。

### 5. `EP01_S01_SH05` ｜ 建议档位：**`5s`** ｜ `S01`（`20.0–25.0s`）
- **节点类型**：`首帧 I2V` + `对口型节点`
- **挂载素材清单**：
  - 首帧：`04_ep01_keyframes_9x16/EP01_S01_SH05_首帧.png`
  - 角色：`01_characters/CHR_02_陆沉舟_LOOK_A_定妆立绘_9x16.png`、`01_characters/CHR_02_陆沉舟_LOOK_A_三视图.png`
  - 场景：`02_scenes/LOC_01_天衡听证签约厅_主视角_9x16.png`
- **动态运镜词（中文）**：沉稳缓慢微推 6%；陆沉舟面色冷峻如铁，右手食指在深胡桃木桌面上干脆轻叩一下止住喧嚣，随即薄唇微启低沉沉稳地开口压场；暗酒红领带与银领带夹微光稳重，冷青侧逆光勾勒轮廓。
- **Motion Prompt (EN)**：`Slow poised 6% push-in; Lu Chenzhou remains ice-calm, gently tapping his index finger once on the dark walnut table to command silence, then speaks with deep controlled authority and restrained lip movement; subtle cyan rim light traces his charcoal cashmere shoulders.`
- **口型与台词**：**`[开口对白-需走LibTV对口型]`** ｜ `CHR_02` (`VOICE_CHR_02_ZH_MALE_DEEP_BARITONE`) ｜ 语速估算 `4.3s`（余量 `+0.7s`，*复核提示：慢语速下请抽查 L05*）
  > “慢着。天衡的风控只听证据，不听谁的头衔更大。”
- **情绪与音效卡点**：低沉磁稳、强势压场截胡（第 20–25s 首次翻转）｜音效：指节轻叩桌面实响 + 音乐骤静半拍。

### 6. `EP01_S01_SH06` ｜ 建议档位：**`5s`** ｜ `S01`（`25.0–30.0s`）
- **节点类型**：`首帧 I2V` + `对口型节点`
- **挂载素材清单**：
  - 首帧：`04_ep01_keyframes_9x16/EP01_S01_SH06_首帧.png`
  - 角色：`01_characters/CHR_02_陆沉舟_LOOK_A_定妆立绘_9x16.png`、`01_characters/CHR_02_陆沉舟_LOOK_A_三视图.png`
  - 场景：`02_scenes/LOC_01_天衡听证签约厅_主视角_9x16.png`
- **动态运镜词（中文）**：极稳肩上近景镜头微呼吸感；陆沉舟微微颔首一分，目光冷冽如刃从左移向桌面读卡口，干净利落开口下达盲测指令，面部微表情克制精准。
- **Motion Prompt (EN)**：`Steady intimate close-up with ultra-subtle cinema lens breathing; Lu Chenzhou gives a slight authoritative nod, shifts his piercing gaze steadily downward toward the desk connector, and delivers a concise decisive command with natural calm speech motion.`
- **口型与台词**：**`[开口对白-需走LibTV对口型]`** ｜ `CHR_02` (`VOICE_CHR_02_ZH_MALE_DEEP_BARITONE`) ｜ 语速估算 `2.5s`（余量 `+2.5s`）
  > “给她三分钟，现场只读盲测。”
- **情绪与音效卡点**：果断利落、一锤定音｜音效：金属读卡器接入锁扣咔嗒声。

### 7. `EP01_S01_SH07` ｜ 建议档位：**`5s`** ｜ `S01`（`30.0–35.0s`）
- **节点类型**：`首帧 I2V` + `对口型节点`（前半句）
- **挂载素材清单**：
  - 首帧：`04_ep01_keyframes_9x16/EP01_S01_SH07_首帧.png`
  - 角色：`01_characters/CHR_01_沈知微_LOOK_A_定妆立绘_9x16.png`、`01_characters/CHR_01_沈知微_LOOK_A_三视图.png`
  - 场景：`02_scenes/LOC_01_天衡听证签约厅_主视角_9x16.png`
  - 道具/插镜：`03_props_and_details/PRP_02_缺口基准音叉_设定图.png`（前可切 `03_props_and_details/EP01_DET_02_缺口音叉激振特写_9x16.png`）
- **动态运镜词（中文）**：中近景镜头微推 5%；沈知微手腕干脆轻落，让左手持有的黄铜缺口音叉轻轻敲击桌面麦克风金属底座并悬停微振，同时她冷眼直视前方沉稳清晰开口质问；左耳银色耳夹微光稳定。
- **Motion Prompt (EN)**：`Controlled 5% push-in; Shen Zhiwei crisply taps the brass notched tuning fork gently against the matte-black metal microphone base, holding it upright to vibrate softly in mid-upper frame while speaking sharply forward with calm forensic confidence; accurate five-finger grip.`
- **口型与台词**：**`[开口对白-需走LibTV对口型]`** ｜ `CHR_01` (`VOICE_CHR_01_ZH_FEMALE_COOL_ALTO`) ｜ `L07` 前半句约 `3.5s`（余量 `+1.5s`）
  > “我的拼接算法自带十九赫兹相位水印。”
- **情绪与音效卡点**：冷静凌厉、技术碾压起势｜音效：缺口音叉 440Hz 清越敲击 + 谐波差拍余振。

### 8. `EP01_S01_SH08` ｜ 建议档位：**`5s`** ｜ `S01`（`35.0–40.0s`）
- **节点类型**：`首帧 I2V`（**听者反应反打，免对口型**）
- **挂载素材清单**：
  - 首帧：`04_ep01_keyframes_9x16/EP01_S01_SH08_首帧.png`
  - 角色：`01_characters/CHR_03_周叙白_LOOK_A_定妆立绘_9x16.png`、`01_characters/CHR_03_周叙白_LOOK_A_三视图.png`
  - 场景：`02_scenes/LOC_01_天衡听证签约厅_反打视角_9x16.png`
- **动态运镜词（中文）**：紧迫微推 7% 锁死面部反应；周叙白听到音叉谐波瞬间笑容一点点僵死在脸上，瞳孔微缩，喉结极轻微地滚动一下，全程双唇紧闭微抿，脸色微微发白，无张嘴动作。
- **Motion Prompt (EN)**：`Tense slow 7% push-in tight on Zhou Xubai's reaction; his arrogant smirk visibly freezes into startled dread, eyes narrowing subtly, throat swallowing once lightly. Lips stay completely closed and tense throughout; zero speaking motion.`
- **口型与台词**：**`[画外音反应镜-闭嘴免对口型]`** ｜ 音频由 `CHR_01` 画外延续（`L07` 后半句约 `4.3s`）
  > “用四百四十赫兹做差拍解调，你降噪一百遍也擦不掉。”
- **情绪与音效卡点**：沈知微冷声压迫 / 周叙白僵死惊恐｜音效：谐波持续低鸣 + 低音提琴升调。

### 9. `EP01_S01_SH09` ｜ 建议档位：**`5s`** ｜ `S01`（`40.0–45.0s`）
- **节点类型**：**`首尾帧过渡 I2V`**（动作破防，免对口型）
- **挂载素材清单**：
  - 首帧：`04_ep01_keyframes_9x16/EP01_S01_SH09_首帧.png`
  - 尾帧：`04_ep01_keyframes_9x16/EP01_S01_SH09_尾帧.png`
  - 角色：`01_characters/CHR_03_周叙白_LOOK_A_定妆立绘_9x16.png`
  - 场景：`02_scenes/LOC_01_天衡听证签约厅_主视角_9x16.png`
  - 插镜：`03_props_and_details/EP01_DET_03_香槟倾洒碎光_9x16.png`（剪辑接于尾帧后半拍强化爽点！）
- **动态运镜词（中文）**：镜头从镇定中景微抖快推并平滑过渡至失衡尾帧；听到电流爆音后周叙白猛然脸色惨白向后仰倒避闪，左手/前臂失控撞翻桌沿水晶香槟杯，金黄香槟酒液溅起璀璨冷暖水花飞散。
- **Motion Prompt (EN)**：`Dynamic tense camera shift smoothly bridging from composed first frame to recoiling off-balance last frame; startled by a sudden jolt, Zhou Xubai jerks backward pale-faced, his left hand/forearm knocking over the crystal champagne flute on the walnut table edge, splashing golden droplets catching cyan-amber reflections.`
- **口型与台词**：**`[画外音反应镜-闭嘴免对口型]`** ｜ 音频为 `CHR_01` 画外补刀 `L08`（约 `4.3s`）
  > “听见了吗？那就是你亲手拔掉电源时的电流爆音。”
- **情绪与音效卡点**：打脸高潮爆点｜音效：尖锐电流切音爆响 + 水晶高脚杯撞倒脆响。

### 10. `EP01_S01_SH10` ｜ 建议档位：**`5s`** ｜ `S01`（`45.0–50.0s`）
- **节点类型**：`首帧 I2V` + `对口型节点`
- **挂载素材清单**：
  - 首帧：`04_ep01_keyframes_9x16/EP01_S01_SH10_首帧.png`
  - 角色：`01_characters/CHR_03_周叙白_LOOK_A_定妆立绘_9x16.png`、`01_characters/CHR_03_周叙白_LOOK_A_三视图.png`
  - 场景：`02_scenes/LOC_01_天衡听证签约厅_主视角_9x16.png`
- **动态运镜词（中文）**：略带手持呼吸感的紧迫近景；周叙白双手撑住桌面边缘微微发颤，胸口起伏急促，眼神惊慌失措地开口辩解破防，额角隐约泛起细微冷汗反光。
- **Motion Prompt (EN)**：`Subtle anxious handheld micro-shake close-up; Zhou Xubai grips the upper table edge with slightly trembling shoulders, breathing unevenly, speaking rapidly in stunned panic with realistic frantic lip motion and subtle sheen on forehead.`
- **口型与台词**：**`[开口对白-需走LibTV对口型]`** ｜ `CHR_03` (`VOICE_CHR_03_ZH_MALE_SMOOTH_TENOR`) ｜ 语速估算 `3.8s`（余量 `+1.2s`）
  > “不可能……那段底噪我当年明明彻底抹平了！”
- **情绪与音效卡点**：声线发颤、彻底失态破防｜音效：香槟酒液飞溅嘶声 + 重低音咚击。

### 11. `EP01_S01_SH11` ｜ 建议档位：**`5s`** ｜ `S01`（`50.0–55.0s`）
- **节点类型**：`首帧 I2V` + `对口型节点`
- **挂载素材清单**：
  - 首帧：`04_ep01_keyframes_9x16/EP01_S01_SH11_首帧.png`
  - 角色：`01_characters/CHR_02_陆沉舟_LOOK_A_定妆立绘_9x16.png`、`01_characters/CHR_02_陆沉舟_LOOK_A_三视图.png`
  - 场景：`02_scenes/LOC_01_天衡听证签约厅_主视角_9x16.png`
  - 道具：`03_props_and_details/PRP_01_加密声纹母带盘_设定图.png`
- **动态运镜词（中文）**：稳定低速上摇兼微推；陆沉舟挺拔站定，手势干净利落地将银色金属封存夹咔嚓合拢收紧桌面母带盘，抬眸冷冽压场宣布暂停签约并封存原盘。
- **Motion Prompt (EN)**：`Crisp dignified slow tilt-up and gentle push-in; Lu Chenzhou cleanly snaps shut a sleek brushed-metal evidence seal case holding the forensic drive, lifting his authoritative gaze calmly while delivering a firm verbal order.`
- **口型与台词**：**`[开口对白-需走LibTV对口型]`** ｜ `CHR_02` (`VOICE_CHR_02_ZH_MALE_DEEP_BARITONE`) ｜ 语速估算 `4.1s`（余量 `+0.9s`）
  > “并购签约即刻暂停。原盘母带由风控双人封存。”
- **情绪与音效卡点**：威严沉稳、公事公办锁死物证链｜音效：金属风控封存夹咔嚓闭合声。

### 12. `EP01_S01_SH12` ｜ 建议档位：**`5s`** ｜ `S01`（`55.0–60.0s`）
- **节点类型**：`首帧 I2V`（免对口型）
- **挂载素材清单**：
  - 首帧：`04_ep01_keyframes_9x16/EP01_S01_SH12_首帧.png`
  - 角色：`01_characters/CHR_01_沈知微_LOOK_A_定妆立绘_9x16.png`、`01_characters/CHR_01_沈知微_LOOK_A_三视图.png`
  - 场景：`02_scenes/LOC_01_天衡听证签约厅_反打视角_9x16.png`
- **动态运镜词（中文）**：近景静谧微推 6%；沈知微轻轻呼出一口极浅的气息，随即动作骤然停顿，左手食指极其轻柔地触碰左耳哑光银骨传导耳夹，眼神瞬间由松弛转为冰冷警觉，全程双唇紧闭。
- **Motion Prompt (EN)**：`Quiet tense 6% slow push-in on Shen Zhiwei's three-quarter close-up; she exhales softly, pauses abruptly as a sudden realization strikes, raises her left index finger to gently touch the matte silver bone-conduction ear cuff on her left ear, eyes turning alert. Lips firmly closed.`
- **口型与台词**：**`[内心OS/旁白-闭嘴微表情免对口型]`** ｜ `CHR_01` (`VOICE_CHR_01_ZH_FEMALE_COOL_ALTO`) ｜ 语速估算 `4.5s`（余量 `+0.5s`）
  > “等等……刚才厅外擦肩那人，耳夹扫到了奇怪的脉冲。”
- **情绪与音效卡点**：警觉骤凝悬念过渡｜音效：极轻微耳夹电感哔声 + 悬疑低音推进。

### 13. `EP01_S01_SH13` ｜ 建议档位：**`5s`**（剪辑裁为 `3.5s`）｜ `S01`（`60.0–63.5s`）
- **节点类型**：`首帧 I2V`（氛围转场，免对口型）
- **挂载素材清单**：
  - 首帧：`04_ep01_keyframes_9x16/EP01_S01_SH13_首帧.png`
  - 角色：`01_characters/CHR_01_沈知微_LOOK_A_定妆立绘_9x16.png`、`01_characters/CHR_02_陆沉舟_LOOK_A_定妆立绘_9x16.png`
  - 场景：`02_scenes/LOC_01_天衡听证签约厅_主视角_9x16.png`
- **动态运镜词（中文）**：电影感缓慢横向平移兼微拉远；雨夜冷青玻璃幕墙外城市霓虹光斑轻轻流动，雨水沿玻璃缓缓滑落；陆沉舟手提金属封存夹与沈知微并肩冷静转身迈向厅尾出口方向，留足悬疑呼吸感。
- **Motion Prompt (EN)**：`Cinematic slow lateral glide and subtle pull-back in medium-wide shot; night rain softly streams down floor-to-ceiling glass curtain walls over glowing cool-cyan city bokeh; Lu Chenzhou carrying the sealed silver case and Shen Zhiwei turn calmly and walk toward the exit. Pure atmospheric transition.`
- **口型与台词**：**`[无对白-氛围转场]`** ｜ 音效：暴雨声渐压 + 电梯下行低沉机械嗡鸣转场嗖声。

### 14. `EP01_S02_SH01` ｜ 建议档位：**`5s`** ｜ `S02`（`63.5–68.5s`）
- **节点类型**：`首帧 I2V` + `对口型节点`（仅陆沉舟说话）
- **挂载素材清单**：
  - 首帧：`04_ep01_keyframes_9x16/EP01_S02_SH01_首帧.png`
  - 角色：`01_characters/CHR_01_沈知微_LOOK_A_定妆立绘_9x16.png`、`01_characters/CHR_02_陆沉舟_LOOK_A_定妆立绘_9x16.png`
  - 场景：`02_scenes/LOC_02_地下声纹鉴定舱_主视角_9x16.png`
- **动态运镜词（中文）**：极稳双人中近景缓慢右移 4%；暗室后方纯净黑屏上青色几何声波平缓律动；陆沉舟微微侧首低声沉问，说话口型克制；身旁沈知微双唇紧闭凝神紧盯控台，冷青与暖琥珀光交错映面。
- **Motion Prompt (EN)**：`Steady slow 4% lateral slider drift in two-shot medium close-up; clean cyan sine wave on frameless black wall monitor ripples gently; Lu Chenzhou turns slightly and speaks quietly with restrained lip movement, while Shen Zhiwei stays silent with lips firmly closed staring intensely at the console.`
- **口型与台词**：**`[开口对白-需走LibTV对口型]`** ｜ `CHR_02` (`VOICE_CHR_02_ZH_MALE_DEEP_BARITONE`) ｜ 语速估算 `3.4s`（余量 `+1.6s`）
  > “他咬死只做了降噪。你到底在找什么？”
- **情绪与音效卡点**：压低嗓音、审慎试探｜音效：鉴定舱服务器微风 + 示波扫描低频嗡声。

### 15. `EP01_S02_SH02` ｜ 建议档位：**`10s`** ｜ `S02`（`68.5–78.5s`）
- **节点类型**：`首帧 I2V` + `对口型节点`（`5.0s` 处建议剪入 `EP01_DET_04` 瞳孔波纹极特写）
- **挂载素材清单**：
  - 首帧：`04_ep01_keyframes_9x16/EP01_S02_SH02_首帧.png`
  - 角色：`01_characters/CHR_01_沈知微_LOOK_A_定妆立绘_9x16.png`、`01_characters/CHR_01_沈知微_LOOK_A_三视图.png`
  - 场景：`02_scenes/LOC_02_地下声纹鉴定舱_主视角_9x16.png`
  - 细节插镜：`03_props_and_details/EP01_DET_04_沈知微瞳孔倒影极特写_9x16.png`
- **动态运镜词（中文）**：缓速压迫感微推 10% 贯穿 10 秒；冷青示波光迹从平静逐渐急促跳动闪烁映照在沈知微面庞上，她瞳孔微张、呼吸微顿、指尖发冷般轻颤微抬，随后惊骇低喝揭示第二人心脏起搏器电磁脉冲。
- **Motion Prompt (EN)**：`Sustained slow dramatic 10% push-in across 10 seconds; flickering cool-cyan and amber-gold oscilloscope reflections quicken softly across Shen Zhiwei's face; eyes widen in shocked realization, breath catching, then she speaks urgently and sharply revealing the hidden discovery. Zero text.`
- **口型与台词**：**`[开口对白-需走LibTV对口型]`** ｜ `CHR_01` (`VOICE_CHR_01_ZH_FEMALE_COOL_ALTO`) ｜ 语速估算 `7.2s`（余量 `+2.8s`）
  > “残轨底层还有第二个人——心脏起搏器的微漏磁脉冲！那晚拔电源的根本不是周叙白！”
- **情绪与音效卡点**：指尖发冷、震惊低喝（核心反转揭晓）｜音效：示波单线骤裂双频尖鸣 + 心电脉冲滴滴声。

### 16. `EP01_S02_SH03` ｜ 建议档位：**`10s`** ｜ `S02`（`78.5–88.5s`，集尾终极断章！）
- **节点类型**：**`首尾帧过渡 I2V`**（前半 OS 闭嘴 → 后半画外音冷问骤切）
- **挂载素材清单**：
  - 首帧：`04_ep01_keyframes_9x16/EP01_S02_SH03_首帧.png`
  - 尾帧：`04_ep01_keyframes_9x16/EP01_S02_SH03_尾帧.png`
  - 角色：`01_characters/CHR_01_沈知微_LOOK_A_定妆立绘_9x16.png`、`01_characters/CHR_02_陆沉舟_LOOK_A_定妆立绘_9x16.png`
  - 场景：`02_scenes/LOC_02_地下声纹鉴定舱_主视角_9x16.png`
  - 道具：`03_props_and_details/PRP_01_加密声纹母带盘_设定图.png`
- **动态运镜词（中文）**：10 秒终极悬念长镜，从沈知微右手将数据线接入控台端口（耳夹保持左耳直连读取态）平滑推进至尾帧骤亮爆发；`0–4.8s` 两人俯身屏息凝视（沈知微双唇紧闭内心 OS）；`5.0s` 瞬间后方纯净黑屏的声波骤然裂开炸亮为刺目青金双频脉冲，强烈冷青爆发光瞬间照亮沈知微与陆沉舟猛然抬眸的惊骇半张脸并定格尾帧。
- **Motion Prompt (EN)**：`Climactic 10-second smooth transition bridging first frame to glowing last frame; 0-5s: Shen Zhiwei gently plugs the readout cable into console port (ear cuff remaining on her left ear) while both stare intently with lips firmly closed; at 5s, the frameless black wall screen suddenly bursts into bright overlapping cyan-and-amber dual-frequency geometric pulse waves, flooding cold cyan light onto both faces as they sharply snap up in stunned dread, holding cleanly on the cliffhanger frame.`
- **口型与台词**：
  - `0.0–4.8s` **`[内心OS/旁白-闭嘴微表情免对口型]`** ｜ `CHR_01` (`VOICE_CHR_01_ZH_FEMALE_COOL_ALTO`, 估算 `3.6s`)：“和刚才厅外近场擦肩的缓存……一模一样。”
  - `5.2–10.0s` **`[画外音反应镜-闭嘴免对口型]`** ｜ `CHR_02` (`VOICE_CHR_02_ZH_MALE_DEEP_BARITONE`, 估算 `4.2s`, *复核提示：后半窗 `4.8s` 留 `0.6s`*)：“你是说，真正的那个人……今晚就在厅外盯着你？”
- **情绪与音效卡点**：寒意席卷极限悬念断章｜音效：双轨重合清脆锁定音 + 低频心跳重击双响后骤切归零留白。
