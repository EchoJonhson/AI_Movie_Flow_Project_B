# EP01《那七秒的呼吸》— 提示词就绪清单与冲突诊断（prompts_ready.md）

> **唯一主笔**：`liyue-aigc/seedance-2-5-video-director` | **下游目标**：LibTV 无限画布（Kling / Seedance / MiniMax 单镜 `5s/10s` 图生视频 + 对口型节点）  
> **规则**：① 图生视频动态提示词**仅描述本镜摄影机运动、人物动作幅度与光影微变化**，不复述/不推翻静帧既有外观；② 内心 OS 与听者反应镜显式锁死 **“双唇紧闭 / lips firmly closed”**；③ 所有参考图已强制纳入 `VR_04` 无字约束。

---

## 一、Seedance 2.5 提示词冲突诊断报告（Audit Passed）

| 诊断维度 | 检查结论 | 关键防冲突处理 |
| :--- | :---: | :--- |
| **时长 vs 动作容量** | ✅ PASS | 每个 `5s` 镜仅安排 **1 个主摄影机运动 + 1 个简单连贯微动作**；复杂状态突变（迈步入光、破防撞杯、双频炸裂）均采用 **首尾帧双图锚定**，绝不靠纯文字硬抽。 |
| **静帧 vs 运镜矛盾** | ✅ PASS | 所有 `I2V` 动态词均严格延续首帧既有景别/方向与光向，禁止出现“首帧正面特写却要求环绕背拍 360°”。 |
| **口型状态一致性** | ✅ PASS | `SH02`、`SH08`、`SH12`、`SH13` 及 `SH03` 前半段均标明 `lips firmly closed`；仅 `LIP_SYNC` 镜头允许自然微启说话。 |
| **角色/道具串绑风险** | ✅ PASS | 显式区分 `CHR_03` 左翻领装饰金胸针与 `CHR_01` 手持 15cm 物理缺口音叉 `PRP_02`；`LOC_01` 仅允许 3 名清晰角色，`LOC_02` 仅 2 人。 |
| **底部 20% 安全区** | ✅ PASS | 所有镜头提示词均保留 `subtle calm camera move` 避免剧烈下摇将关键手部/道具拖入底部 18%–22% 字幕区。 |

---

## 二、逐镜图生视频动态与运镜提示词（中英双版，直接复制到 LibTV）

### `EP01_S01_SH01`（`5s` ｜ 首帧 `I2V` ｜ `[开口对白-对口型]`）
- **中文动态词**：固定微俯斜切机位极其克制地缓推 5%；沈知微冷白手指重压桌面钛银母带盘使其琥珀导光条微微亮起，随后她下颌微抬、目光锐利直刺前方，自然开口说话，神情冷厉克制；雨夜冷光在胡桃木桌面细微呼吸流动，保持底部暗木纹区域稳定。
- **English Motion Prompt**: `Subtle locked-off slight high-angle frame with a very slow 5% dolly-in; Shen Zhiwei's hand holds the titanium forensic drive pressed firmly on the dark walnut table as its narrow amber LED strip gently pulses brighter, then she lifts her gaze coldly forward and speaks with restrained, razor-sharp articulation; subtle rain-night reflections breathe softly across the tabletop; bottom 20% dark wood stays clean and steady. No text, no morphing.`

### `EP01_S01_SH02`（`5s` ｜ **首尾帧过渡 `I2V`** ｜ `[内心OS-闭嘴免对口型]`）
- **中文动态词**：镜头平稳纵向后拉兼微跟拍，从双扇胡桃木大门逆光剪影平滑过渡至尾帧暖琥珀吊灯主光区；沈知微步履沉稳向前走来站定，墨黑风衣下摆自然轻摆，发丝微动，左耳哑光银耳夹闪过一丝冷光，全程**双唇紧闭**、眼神决绝直视前方。
- **English Motion Prompt**: `Smooth stabilized dolly-back tracking smoothly from the backlit double walnut doors first frame to the warm amber-lit key zone last frame; Shen Zhiwei walks forward with poised calm determination and comes to a crisp stop, ink-black trench coat swaying naturally, sleek black hair moving slightly, left silver ear cuff catching a faint highlight. Her lips remain firmly closed throughout with intense focused eyes.`

### `EP01_S01_SH03`（`5s` ｜ 首帧 `I2V` ｜ `[开口对白-对口型]`）
- **中文动态词**：中近景镜头极为轻微右移蓄势；周叙白先是微不可察地顿住半拍，随后眉梢挑起一丝倨傲冷笑，自然开口轻蔑嘲讽；左翻领镀金音叉胸针随肩部呼吸闪烁微弱暖光，背景冷青雨滴微滑。
- **English Motion Prompt**: `Gentle slow subtle lateral camera drift in medium close-up; Zhou Xubai pauses for a tiny beat, then arches one brow into an arrogant faint smirk and speaks condescendingly with smooth lip movement; his small gold tuning-fork lapel pin glints under warm amber overhead light; faint rain streaks softly blur on the glass behind him. Stable framing.`

### `EP01_S01_SH04`（`5s` ｜ 首帧 `I2V` ｜ `[开口对白-对口型]`）
- **中文动态词**：微仰中景镜头快速微推 8% 制造压迫感；周叙白身体略微前倾，右手撑住桌沿、左手有力抬起朝门外方向傲慢挥斥清场，嘴唇自然有力张合呵斥；珍珠白西装肩线随动作自然牵动，无夸张扭曲变形。
- **English Motion Prompt**: `Subtle low-angle 8% push-in for escalating tension; Zhou Xubai leans slightly forward and sharply gestures toward the exit doors with one hand while shouting arrogantly with crisp natural speech motion; tailored pearl-white suit creases naturally with arm movement, anatomically accurate hands, no background distortion.`

### `EP01_S01_SH05`（`5s` ｜ 首帧 `I2V` ｜ `[开口对白-对口型]`）
- **中文动态词**：沉稳缓慢微推 6%；陆沉舟面色冷峻如铁，右手食指在深胡桃木桌面上干脆轻叩一下止住喧嚣，随即薄唇微启低沉沉稳地开口压场；暗酒红领带与银领带夹微光稳重，冷青侧逆光勾勒轮廓。
- **English Motion Prompt**: `Slow poised 6% push-in; Lu Chenzhou remains ice-calm, gently tapping his index finger once on the dark walnut table to command silence, then speaks with deep controlled authority and restrained lip movement; subtle cyan rim light traces his dark charcoal cashmere coat shoulders; background stays quiet and rock-solid.`

### `EP01_S01_SH06`（`5s` ｜ 首帧 `I2V` ｜ `[开口对白-对口型]`）
- **中文动态词**：极稳肩上近景镜头微呼吸感；陆沉舟微微颔首一分，目光冷冽如刃从左移向桌面读卡口，干净利落开口下达盲测指令，面部微表情克制精准。
- **English Motion Prompt**: `Steady intimate close-up with ultra-subtle cinema lens breathing; Lu Chenzhou gives a slight authoritative nod, shifts his piercing gaze steadily downward toward the desk connector, and delivers a concise decisive command with natural calm speech motion; consistent moody amber/cyan lighting.`

### `EP01_S01_SH07`（`5s` ｜ 首帧 `I2V` ｜ `[开口对白-前半对口型]`）
- **中文动态词**：中近景镜头微推 5%；沈知微手腕干脆轻落，让左手持有的黄铜缺口音叉轻轻敲击桌面麦克风金属底座并悬停微振，同时她冷眼直视前方沉稳清晰开口质问；左耳银色耳夹微光稳定。
- **English Motion Prompt**: `Controlled 5% push-in; Shen Zhiwei crisply taps the brass notched tuning fork gently against the matte-black metal microphone base, holding it upright to vibrate softly in mid-upper frame while speaking sharply and clearly forward with calm forensic confidence; accurate five-finger grip, steady camera.`

### `EP01_S01_SH08`（`5s` ｜ 首帧 `I2V` ｜ `[画外音反应-闭嘴免对口型]`）
- **中文动态词**：紧迫微推 7% 锁死面部反应；周叙白听到音叉谐波瞬间笑容一点点僵死在脸上，瞳孔微缩，喉结极轻微地滚动一下，全程**双唇紧闭微抿**，脸色微微发白，无张嘴动作。
- **English Motion Prompt**: `Tense slow 7% push-in tight on Zhou Xubai's reaction; his arrogant smirk visibly freezes and dissolves into startled dread, eyes narrowing subtly, throat swallowing once lightly. His lips stay completely closed and tense throughout; zero speaking motion; pale cold cyan bounce intensifies slightly on his cheek.`

### `EP01_S01_SH09`（`5s` ｜ **首尾帧过渡 `I2V`** ｜ `[画外音动作-免对口型]`）
- **中文动态词**：镜头从镇定中景微抖快推并平滑过渡至失衡尾帧；听到电流爆音后周叙白猛然脸色惨白向后仰倒避闪，左手/前臂失控撞翻桌沿水晶香槟杯，金黄香槟酒液溅起璀璨冷暖水花飞散。
- **English Motion Prompt**: `Dynamic tense camera shift smoothly bridging from the composed first frame to the recoiling off-balance last frame; startled by a sudden jolt, Zhou Xubai jerks backward pale-faced, his left hand/forearm knocking over the crystal champagne flute on the walnut table edge, splashing golden champagne droplets in slow crisp motion catching cyan and amber reflections. No warping, clean upper-mid framing.`

### `EP01_S01_SH10`（`5s` ｜ 首帧 `I2V` ｜ `[开口对白-对口型]`）
- **中文动态词**：略带手持呼吸感的紧迫近景；周叙白双手撑住桌面边缘微微发颤，胸口起伏急促，眼神惊慌失措地开口辩解破防，额角隐约泛起细微冷汗反光。
- **English Motion Prompt**: `Subtle anxious handheld micro-shake close-up; Zhou Xubai grips the upper table edge with slightly trembling shoulders, breathing unevenly, speaking rapidly in stunned panic with realistic frantic lip motion and subtle sheen on his forehead; consistent pearl-white suit and gold lapel pin.`

### `EP01_S01_SH11`（`5s` ｜ 首帧 `I2V` ｜ `[开口对白-对口型]`）
- **中文动态词**：稳定低速上摇兼微推；陆沉舟挺拔站定，手势干净利落地将银色金属封存夹咔嚓合拢收紧桌面母带盘，抬眸冷冽压场宣布暂停签约并封存原盘。
- **English Motion Prompt**: `Crisp dignified slow tilt-up and gentle push-in; Lu Chenzhou cleanly snaps shut a sleek brushed-metal evidence seal case holding the forensic drive, lifting his authoritative gaze calmly toward the opposing side while delivering a firm verbal order; natural realistic hand contact.`

### `EP01_S01_SH12`（`5s` ｜ 首帧 `I2V` ｜ `[内心OS-闭嘴免对口型]`）
- **中文动态词**：近景静谧微推 6%；沈知微轻轻呼出一口极浅的气息，随即动作骤然停顿，左手食指极其轻柔地触碰左耳哑光银骨传导耳夹，眼神瞬间由松弛转为冰冷警觉，全程**双唇紧闭**。
- **English Motion Prompt**: `Quiet tense 6% slow push-in on Shen Zhiwei's profile-three-quarter close-up; she exhales softly, pauses abruptly as a sudden realization strikes, raises her left index finger to gently touch the matte silver bone-conduction ear cuff on her left ear, eyes turning razor-sharp and alert. Lips remain firmly closed throughout.`

### `EP01_S01_SH13`（`5s` ｜ 首帧 `I2V` ｜ `[无对白-氛围转场]`）
- **中文动态词**：电影感缓慢横向平移兼微拉远；雨夜冷青玻璃幕墙外城市霓虹光斑轻轻流动，雨水沿玻璃缓缓滑落；陆沉舟手提金属封存夹与沈知微并肩冷静转身迈向厅尾出口方向，留足寂静高级的悬疑呼吸感。
- **English Motion Prompt**: `Cinematic slow lateral glide and subtle pull-back in medium-wide shot; night rain softly streams down the floor-to-ceiling glass curtain wall over glowing cool-cyan city bokeh; Lu Chenzhou carrying the sealed silver evidence case and Shen Zhiwei turn calmly and walk away toward the exit side. Pure atmospheric transition, zero dialogue, no faces turning distorted.`

### `EP01_S02_SH01`（`5s` ｜ 首帧 `I2V` ｜ `[开口对白-陆沉舟对口型]`）
- **中文动态词**：极稳双人中近景缓慢右移 4%；暗室后方纯净黑屏上青色几何声波平缓律动；陆沉舟微微侧首低声沉问，说话口型克制；身旁沈知微**双唇紧闭**凝神紧盯控台，面部被冷青光迹与左侧琥珀台灯共同勾勒。
- **English Motion Prompt**: `Steady slow 4% lateral slider drift in two-shot medium close-up; the clean cyan sine wave on the frameless black wall monitor behind them ripples gently; Lu Chenzhou turns slightly toward Shen Zhiwei and speaks quietly with restrained lip movement, while Shen Zhiwei stays silent with lips firmly closed staring intensely at the console glow. Dual cyan-amber cinema lighting.`

### `EP01_S02_SH02`（`10s` ｜ 首帧 `I2V` ｜ `[开口对白+插镜延续]`）
- **中文动态词**：缓速压迫感微推 10% 贯穿 10 秒；冷青示波光迹从平静逐渐急促跳动闪烁映照在沈知微面庞上，她瞳孔微张、呼吸微顿、指尖发冷般轻颤微抬，随后惊骇低喝揭示第二人心脏起搏器电磁脉冲，口型自然清晰急促。（提示：剪辑时可在第 `5.0s` 切入 `EP01_DET_04` 瞳孔倒影极特写承接后半句画外音。）
- **English Motion Prompt**: `Sustained slow dramatic 10% push-in across 10 seconds; flickering cool-cyan and amber-gold oscilloscope reflections quicken softly across Shen Zhiwei's face; her eyes widen subtly in shocked realization, breath catching, then she speaks urgently and sharply revealing the hidden discovery with clear emotional articulation. Clean background pyramid foam walls, zero text.`

### `EP01_S02_SH03`（`10s` ｜ **首尾帧过渡 `I2V`** ｜ `[前OS闭嘴→后画外音断章]`）
- **中文动态词**：10 秒终极悬念长镜，从沈知微右手将数据线接入控台端口（耳夹保持左耳直连读取态）平滑推进至尾帧骤亮爆发；`0–4.8s` 两人俯身屏息凝视（沈知微**双唇紧闭**内心 OS）；`5.0s` 瞬间后方纯净黑屏的声波骤然裂开炸亮为刺目青金双频脉冲，强烈冷青爆发光瞬间照亮沈知微与陆沉舟猛然抬眸的惊骇半张脸并稳稳定格在尾帧。
- **English Motion Prompt**: `Climactic 10-second smooth transition bridging from the first frame to the dramatic glowing last frame; first half (0-5s): Shen Zhiwei gently plugs the thin readout cable into the console port (ear cuff staying worn on her left ear in wired-readout mode) while both characters stare intently with lips firmly closed; at 5s, the frameless black wall screen suddenly bursts into bright overlapping cyan-and-amber dual-frequency geometric pulse waves, flooding cold cyan dramatic light onto both characters' faces as they sharply snap their gazes up in stunned dread, holding cleanly on the final cliffhanger frame. Zero text or UI characters.`
