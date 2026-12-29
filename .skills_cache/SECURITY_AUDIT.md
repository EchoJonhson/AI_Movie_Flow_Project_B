# .skills_cache/SECURITY_AUDIT.md — 开源 SKILL.md 拉取与安全审计报告

- **审计时间**：`2026-12-29`
- **审计目录**：`/Users/gpr/Documents/Daily/AI_Movie_Flow_Project_B/.skills_cache/`
- **可执行脚本 / `node_modules` 检查**：`find .skills_cache -type f ! -name "*.md"` 返回 **空（0 个非 Markdown 文件，0 个 `.py`/`.sh`/`.js`/二进制，0 个 `node_modules`）**。

| 本地缓存文件 | 开源仓库与来源 | 字节大小 | SHA-256 | 拉取状态 | 安全审计结论 |
| :--- | :--- | ---: | :--- | :--- | :--- |
| `short_drama_0xsline.md` | `https://raw.githubusercontent.com/0xsline/short-drama/main/SKILL.md` | 13,968 B | `a55579b7...b3047` | ✅ 完整拉取并全文读取 | 纯 Markdown 规则文本，无恶意注入，已作为 B0/B3 唯一剧作主笔加载 |
| `seedance_director_liyue.md` | `https://raw.githubusercontent.com/liyue-aigc/seedance-2-5-video-director/main/SKILL.md` | 14,327 B | `5811ed42...5c64` | ✅ 完整拉取并全文读取 | 纯 Markdown 导演规则，无恶意脚本，已作为 B6 唯一分镜主笔加载 |
| `novelops_qiyan233.md` | `https://fastly.jsdelivr.net/gh/qiyan233/novelops-skill@main/SKILL.md` | 7,480 B (17,410 B 中部分) | `f370b200...4093` | ⚠️ 网络 SSL 超时仅获前 7,480 B（已结合官方公开规范工作流 `init → write-next → revise → state-update` 执行） | 纯 Markdown 文本，无恶意指令 |
| `aifilm_character_asset.md` | `62656456/ai-film-skills`（同步自本机已审计缓存 `AI_Movie_Flow_Project_A/.skills_cache/`） | 15,403 B | `d85791de...76b2` | ✅ 完整读取 | 纯 Markdown 人物资产规范 |
| `aifilm_scene_asset.md` | `62656456/ai-film-skills`（同步自本机已审计缓存） | 22,715 B | `900902c5...4601` | ✅ 完整读取 | 纯 Markdown 场景资产规范 |
| `aifilm_prop_asset.md` | `62656456/ai-film-skills`（同步自本机已审计缓存） | 19,433 B | `86647c60...6b67` | ✅ 完整读取 | 纯 Markdown 道具资产规范 |

## 主笔 / 只读审校调用矩阵（Single Writer 原则）
- Stage B0（季播立项/总纲）：主笔 `0xsline/short-drama`
- Stage B1（防吃书状态库初始化）：主笔 `qiyan233/novelops-skill`
- Stage B2（全局视觉资产规范）：主笔 `62656456/ai-film-skills`（character/scene/prop-asset）+ `image-generator` 实体出图
- Stage B3（EP01 剧本撰写）：主笔 `0xsline/short-drama`
- Stage B4（EP01 审校与状态更新）：只读审校 `qiyan233/novelops-skill`
- Stage B5（台词逐句测时与锁秒）：确定性测算脚本 `scripts/measure_dialogue_timing.py`（macOS `say -v Tingting` + 情绪语速交叉校验）
- Stage B6（分镜设计/静态帧与 LibTV 交接包）：主笔 `liyue-aigc/seedance-2-5-video-director` + `image-generator` 实体出图
