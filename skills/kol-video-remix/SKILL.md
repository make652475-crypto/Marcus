---
name: kol-video-remix
description: Download videos from YouTube, X/Twitter, TikTok, Instagram, Facebook, and similar direct video links; choose original/default audio, merge split video/audio streams, convert to edit-ready H.264/AAC MP4, download English-only SRT subtitles, and import source-preparation drafts into the configured local JianYing Pro draft library. Reference edits require explicit user approval of the finished video in Codex before any JianYing draft creation or import. Use when the user asks to download videos, batch-download social/video links, create edit-ready MP4 files, prepare JianYing editing drafts, or edit KOL videos to a reference framework while preserving English-only subtitles and the complete ending.
---

# kol视频下载混剪（KOL Video Remix）

Prepare source videos for editing: download → normalize codecs → obtain English-only subtitles → import a new draft directly into the configured local JianYing draft library. Reference-editing mode: render locally → verify → present the finished video in Codex → obtain explicit approval of that version → create/import the matching JianYing draft. Previously named `video-download`.

Default mode prepares full-length source media. When the user requests reference-based editing, follow the reference-editing branch below after codec normalization. The bundled preparation script does not implement this editing branch; use the installed ffmpeg-skill to render locally before approval; existing JianYing project data may be read as source, but do not create, modify or import JianYing drafts before approval. JianYing deliveries must use a 9:16 portrait layout and separate editable English subtitle tracks. Do not add music unless requested. Browser authentication uses the selected browser (explicitly selected when login is required); signing into the Codex in-app browser does not automatically supply cookies to yt-dlp.


## 分享版环境配置

首次使用先阅读 [安装说明](安装说明.md)，根据接收者实际环境配置工具，不照搬分享者电脑路径。

- `local-config.example.json` 是配置模板，不能直接作为可运行配置。核实实际路径后保存为同目录 `local-config.json`，只保存路径，不保存凭据。命令行工具未配置时脚本会从 PATH 查找。
- 使用 `python scripts/prepare_video_projects.py --doctor` 检查实际工具和草稿路径。Windows 用户必须明确配置 `projects_root`，不能采用脚本历史 macOS 默认路径。
- 参考混剪审核前只运行 `--download-only --output-dir 本地素材目录`。必须在 Codex 交付具体版本并得到明确批准后，才能创建、修改或导入剪映草稿；此限制优先于默认导入命令。准备脚本不实现参考混剪，需另装 `ffmpeg-skill` 执行本地剪辑导出。
- Windows 草稿适配器依赖具有 `pyJianYingDraft`、`draft_profiles`、`jianying_pro_10` 模板的兼容 VectCutAPI 安装，以及其 Python 环境。缺少或版本不匹配时报告缺口，不宣称剪映导入已完成。本包不包含这些第三方运行时。
- 仅准备完整素材的默认模式可导入已配置的草稿库。核实实际目录，不改写用户现有草稿，不关闭正在编辑的剪映项目。新建草稿目录并复制无字幕媒体到 assets；剪映交付统一为 1080×1920、9:16 竖屏。仅下载时保留源画幅。
- YouTube 自动字幕可能重叠：交付 `english.srt` 保留原时间码，草稿另用 `draft-subtitles.srt` 裁剪结束时间并保存调整记录，无法形成正时长则报错。
- 默认不读取浏览器 cookies。需要登录时使用用户授权的浏览器；禁止浏览器扩展接管录屏路线。
- 每次使用独立 staging 目录，拒绝复用已有目录。仅删除本次 staging，且最终输出不得位于被删除目录中。
- 编码使用 UTF-8；Windows 运行时设置 `PYTHONUTF8=1`，避免中文路径导致子进程解码错误。准备脚本不再调用 Codex CLI 生成中文翻译；英文字幕缺失或校验失败时保留中间文件并报告。
- 检查下载合并后的媒体是否同时包含视频和音轨，不能将下载残留的静音分流当作完整源片。

## 宣传目标（混剪默认规则）

- 以宣传 **Atoms 应用** 为主要目标，优先呈现产品价值、真实操作、生成成果和发布能力。仅下载或准备完整素材时不据此裁剪源片；用户明确指定其他宣传对象时以当次要求为准。
- 删除博主宣传自己频道、邀请订阅／加入频道、推荐其他视频及无关个人业务的内容。博主讲解 Atoms 或展示产品的镜头可以保留，不能把“减少频道宣传”理解为删除所有人物镜头。
- 结尾保留完整的 **Atoms 试用、访问或注册引导**，以原片实际台词为依据；不得把“订阅频道”误译为“注册 Atoms”。原片没有产品引导时，以完整的产品成果展示或价值总结自然收尾，不捏造原声。
- 本节优先于下文所有“完整结尾”表述：“完整”指产品相关语句和自然尾音完整，不要求保留源片全部片尾或频道推广。

## 剪映交付硬性要求

- **独立英文字幕轨。** 导入剪映的视频必须是无字幕底片，英文字幕必须位于 `EnglishSubtitles` 独立文本轨，每条可修改文字、时间、字体、字号和位置。禁止把烧录了字幕的 MP4 当作剪映字幕交付，也禁止在烧录字幕上再叠一层文字。原片仅有硬字幕时先找无字幕素材；找不到则报告缺口，不能声称已交付可编辑字幕。
- **字幕不含标点。** 只清理显示文字，不破坏 SRT 时间码；去掉句号、逗号、冒号、引号、问号、感叹号、括号、连字符等。缩写和所有格结合语义改写，例如 `don't` 改为 `do not`，不机械拼成错误单词。网址、数字、单位和品牌名需核对，必要时用不含标点的等义口语表达，例如台词中的 `atoms.dev` 可显示为 `Atoms`；不擅自删除关键数值或改变意思。原始台词保留在源字幕备份中。
- **按音频节奏分成短字幕。** 正常速度听审，结合逐词时间戳或经核对的强制对齐，在语音停顿、换气、短语边界和语义转折处分段。优先单行，通常每条 3–6 个英文词、约 1–3 秒；不是强制等长。不要一条塞入整句长台词，不按字符数均分时间，不截断单词，不把词组拆得支离破碎。字幕出现与对应发音同步，结束不抢下一句；剪辑/变速后重新对齐。没有可靠逐词时间或听审依据时，先补对齐再交付，不冒称自动按节奏完成。
- **竖屏 9:16。** 剪映画布为 1080×1920。先逐段设计人物与真实录屏的竖屏布局，再导出无字幕底片；优先保护人物脸部、Atoms 产品名、关键按钮和成果。横版录屏可完整缩放置入竖屏，或经实际检查后裁切/分区布局；不得拉伸人物、盲目居中裁切或生成假界面。字幕留在画布安全区，避让脸部、操作按钮及平台底部 UI；缩小预览检查手机端可读性。
- **审核版与工程分开。** Codex 可播放审核版允许渲染字幕供审阅，同时必须保留同一剪点/音频/画幅的无字幕底片和独立英文字幕数据。导入剪映时只用无字幕底片与文本轨，不用带字幕审核版代替。改成竖屏后应审核竖屏版本，不能用旧横版批准冒充新竖屏批准；用户明确要求“修改后直接导入”时按该授权执行。
- **脚本边界。** 辅助脚本不会听音频或自动完成语音节奏分段，也不能可靠检测硬字幕。助手须先目视确认底片无字幕并完成听审对齐。Windows 导入前检查 9:16 素材、必需英文字幕、无标点、无中文、短句和时长；超出 8 词、48 字符或 4 秒的条目拒绝导入并要求按音频重新分段，不自动删词或均分时间。其他后端未适配这些要求时停止导入并报告，不回退到横屏或烧录字幕。

## Core Workflow

以下编号将 Windows 适配与主流程合并；第 7 步为格式处理，第 8–9 步为新增的参考混剪分支。仅下载或准备完整素材时跳过混剪分支，不擅自裁剪内容。

1. **检查环境。** 读取 `local-config.json`，用 `scripts/prepare_video_projects.py --doctor` 核实工具及实际草稿目录，不猜测路径。
2. **提取输入。** 提取直接视频／帖子链接；除非用户指定，否则跳过主页、频道、合集。混剪任务也可复用用户指定的本地源片、参考片和既有工程，无需重新下载。
3. **确定模式。** 仅完整素材准备的默认项目模式直接导入配置的剪映草稿库；参考混剪在用户审核通过前，准备素材必须使用 `--download-only --output-dir 本地素材目录` 或复用现有本地文件，不能运行默认导入命令。仅下载用 `--download-only`，不要字幕用 `--skip-subtitles`。优先复用 `scripts/prepare_video_projects.py`；它只负责完整素材准备，混剪成片及可编辑时间线需后续处理。
4. **按需登录。** 默认禁用 cookies；遇到登录／限流错误，说明实际错误，经用户授权后指定浏览器。不导出无关凭据。
5. **选择原声。** 优先原始／默认音轨，结合 original、default、语言偏好和码率选择。容器语言标签不能单独证明口播语言；核对实际音频与字幕，不把葡语误当英语或改用配音轨。
6. **下载与合并。** 在独立 staging 目录下载，分离流选择 best video + best audio；检查可疑平台是否缺音轨。本地素材先检查媒体信息。
7. **转换剪辑格式。** 保留已有 H.264/AAC MP4；将 AV1、VP9、HEVC 等转换为 H.264/AAC MP4。保留源片，避免无必要的重复编码。
8. **拆解参考视频框架（混剪任务）。** 实际观看参考片及源片，再记录各段的起止时间、叙事作用、人物／录屏切换、节奏、转场、字幕布局和结尾引导。不能仅凭标题、链接或缩略图推测；无法观看时明确缺口。框架来自当前参考片，不把某次咖啡店案例顺序套到所有视频。
9. **按框架剪辑（混剪任务）。** 先核实下文的原版字幕来源，再建立源片入出点到成片时间的映射，记录同一素材的全部复用位置。按参考片组织开场、演示、结果及结尾，并按上文宣传目标筛选内容；删除频道自我推广，保留 Atoms 产品讲解的原声和完整语义；按自然动作或语音停顿剪切，避免中间截词和人物／界面叠化造成重影。保留完整结尾要求见下文。审核前使用已安装 `ffmpeg-skill` 在本地渲染，可读取现有剪映工程作为素材依据，但不得写入剪映草稿。用户要成片时必须实际导出，不能只交下载素材或方案。现有准备脚本生成的完整素材草稿不等于混剪时间线。
10. **制作独立英文短字幕。** 按上文硬性要求去标点、根据音频节奏分段，并保留独立英文 SRT/ASS 或逐条文本数据。 优先复用准确的现有英文字幕，其次下载平台人工英文字幕，再次使用英文自动字幕。只输出英文，不追加中文，也不保留中英双语排版。非英文原声保持原声不变；没有英文字幕时可依据真实台词另行生成英文翻译并明确标注，准备脚本不实现翻译或 ASR，不能伪造或声称已经完成。若只有烧录中英字幕，优先寻找无字幕底片及独立字幕；无法无损去除中文时明确报告，不用遮盖或裁切破坏画面。按最终时间线重映射英文字幕并检查位置、可读性和口播对应。
11. **处理字幕重叠。** 先按音频完成短句分段，再检查重叠；不能只缩短整句的显示时间来冒充分段。 完整素材的 `english.srt` 保留原始编号与时间码；草稿使用独立 `draft-subtitles.srt`，仅裁剪重叠结束时间并记录调整，不丢文本。混剪另保存与最终成片对齐的字幕，不覆盖源字幕；无法形成正时长或句子被错误切分时修正剪点／分句并复核，不能静默删词。
12. **导出与自检。** 先核对全片以 Atoms 为宣传对象，确认无博主频道或其他视频推广残留，且结尾指向产品。混剪先在项目目录导出 9:16 带英文短字幕及完整结尾的审核成片，同时保存同时间线的 9:16 无字幕底片与独立英文字幕，执行下文连续帧、正常速度视听及技术校验。修复发现的问题后复验，保留源片、上一版及对应剪辑时间线；此时不创建或导入剪映草稿。
13. **在 Codex 交付审核。** 在对话中提供成片预览（可用时）及绝对路径链接，标明版本、修改内容、验证结果与未验证项，明确“待用户审核，尚未导入剪映”。等待用户明确确认该版本通过，例如“这版通过，导入剪映”。用户对明确当前版本的“审核通过”也足以进入下一步，无需重复询问导入。没有回复、仅说继续处理、提出修改意见或助手自检通过均不算用户批准。收到修改意见后修改、复验并重新交付；旧版批准不自动适用于新版。在项目状态中记录待审／已通过、文件路径与版本，以及用户批准依据。
14. **审核通过后进入剪映。** 仅在第 13 步获得当前版本的明确批准后，创建或导入与该版成片对应的剪映草稿；审批前可整理本地时间线数据，但不能以预创建草稿或运行默认准备命令绕过审核。无字幕竖屏媒体放入 assets，画布设为 1080×1920，视频在 MainVideo、英文短字幕在独立可编辑的 EnglishSubtitles 文本轨，保留批准版本的剪点、原声、字幕和完整结尾。不要重跑完整源片导入并冒充混剪工程，也不要重复叠加已烧录的字幕。不把单一渲染视频导回主轨称为逐段可编辑工程；若只能做到该交付，应明确能力缺口，不宣称已交付可编辑时间线。
15. **验证剪映交付。** 检查画布确为 9:16、视频未烧录字幕，字幕轨存在且每条可编辑、纯英文无标点、按音频节奏短句显示。必须在剪映中查看字幕轨和实际布局，抽查首段、中段、结尾的文字编辑、音频对应与安全区；未完成界面验收则明确标注。 核对草稿位置、素材引用、轨道、时长及与批准成片的一致性，报告名称与完整路径；文件检查与剪映内实际播放验收分开说明，维护项目状态。仅下载任务不进入剪映；完整素材准备任务不含成片审核，可沿用原默认导入流程，但仍需执行草稿验证。

### 参考混剪：原版字幕与完整结尾

- **成片只显示英文。** 已有中英双语独立字幕时只保留英文行，原字幕文件保留备份；不可仅按字符粗暴删除而误伤专名。仅在有依据时沿用原英文字幕的字体、字号、底框和布局，不保留空白中文行或双语高度。没有英文字幕或只有烧录双语时按第 10 步处理。
- **先修画面，再叠字幕。** 优先使用无字幕底片及独立字幕轨。不得用带字幕的静帧补画面而冻结上一句；硬字幕源需保证原文与时间一致，不能直接覆盖造成缺字。结尾延长、片段复用、变速或切点调整后，重新映射并校验英文字幕及片尾字幕。
- **完整保留产品结尾引导。** 检查源片中与 Atoms 相关的完整行动引导，保留试用、访问或注册等真实台词及自然尾音，删除订阅博主频道、推荐其他视频等自我推广。优先延长同一连续镜头，在句末停顿结束，避免带入下一句半个词。没有产品引导时按上文宣传目标自然收尾。以实际原声核对中文含义，例如葡语 se inscreve no canal 是“订阅频道”，不得改译为“注册网站”或“注册 Atoms”；这类频道推广应删除。
- **字幕避让看整个区间。** 检查同一句字幕持续期间所有人物与界面变化，尤其切回人物、前倾和滚动。不要只看字幕中点；对白字幕避免盖住眼睛、嘴部、关键操作按钮及产品行动引导。仅调整有问题的条目位置／字号，保持其余原版风格，不擅自统一移到画面上方。

### 参考混剪：闪帧、重叠与验收

- **先定位再修。** 对用户报告的时刻与源片逐帧对照，记录帧号、帧率及异常区间，区分源片自带异常和剪辑引入的问题。源片自带也要处理，不直接带入成片。检查人物突然闪入、咖啡机等物体叠图、UI 残影、黑帧及错误字幕跳位。
- **覆盖所有复用位置。** 依据源片—成片映射查找同一素材每一次出现，逐处检查并修复；不能只修第 35 秒而漏掉第 9 秒的同源异常。
- **连续帧与原尺寸复核。** 检查异常前后及全部切点的连续帧；放大对象边缘和淡残影，不能只挑一张干净帧下结论。修补边界前后都检查，避免遗漏末端 1–2 帧或孤立干净帧造成闪动。必要时使用最短的相邻真实干净画面补齐，检查短暂停留是否自然；不生成假界面、不用叠化掩盖问题、不复制错误帧，也不在说话人物上冻结画面造成口型错位。
- **验证最终导出文件。** 正常速度完整观看并听审，检查转场、停顿、原声同步、英文字幕完整、字幕遮挡和完整结尾；对修补处及所有复用位置再逐帧复核。抽帧、自动转录、文件存在和解码成功都不能代替完整视听验收。未能完成时明确未验证项，不声称“绝无穿帮”或完整验收通过。
- **重编码后再测音频。** 完整解码并检查最终分辨率、帧率、时长、声画起止、音频对齐、响度和真峰值。不能沿用上一版测量结果；发现削波／超峰需修正后复验。记录补帧、尾画面保持及音频处理引起的时长／帧数变化；做过响度或编码处理时不能声称音频字节不变。

## Common Commands

以下不带 `--download-only` 的导入示例仅用于完整素材准备。参考混剪审核前必须使用仅下载模式；审核后按批准时间线创建草稿，不能直接套用完整源片导入命令。

Pure downloads to `~/Downloads`:

```bash
python3 ~/.codex/skills/kol-video-remix/scripts/prepare_video_projects.py --download-only URL1 URL2
```

Pure downloads to a specific folder:

```bash
python3 ~/.codex/skills/kol-video-remix/scripts/prepare_video_projects.py --download-only --output-dir ~/Downloads/videos URL1 URL2
```

Create and directly import a new draft into the configured local JianYing draft library:

```bash
python3 ~/.codex/skills/kol-video-remix/scripts/prepare_video_projects.py URL1 URL2
```

Batch links from a text file:

```bash
python3 ~/.codex/skills/kol-video-remix/scripts/prepare_video_projects.py --links-file links.txt
```

Skip subtitle work:

```bash
python3 ~/.codex/skills/kol-video-remix/scripts/prepare_video_projects.py --skip-subtitles URL1 URL2
```

## Configuration

- `--download-only`: write final media/subtitles directly to `--output-dir`.
- `--output-dir`: final output directory for `--download-only`; default is `~/Downloads`.
- `--projects-root`: explicit override for the JianYing draft root. Priority: command-line option → `$JY_DRAFTS_ROOT` → `local-config.json` `projects_root` (recipient's verified draft library) → legacy macOS path `~/Movies/JianyingPro/User Data/Projects/com.lveditor.draft`.
- `--jianying-root`: installed `jianying-editor` skill root; default is `$JY_SKILL_ROOT` or `~/.codex/skills/jianying-editor`.
- `--jianying-python`: Python executable for the JianYing skill environment; default is `$JY_PYTHON` or `~/.local/share/jianying-editor-env/bin/python`.
- `--cookies-from-browser`: browser for yt-dlp cookies; default is `$YTDLP_COOKIES_FROM_BROWSER` or `none`.
- `--sleep-interval 10 --max-sleep-interval 20`: default cooldowns between downloads.
- `--delete-staging`: delete the temporary working folder only after a fully successful run.

## Requirements

Required command-line tools:

- `yt-dlp`
- `ffmpeg`
- `ffprobe`

Optional:

- English transcription/translation tooling when English captions are unavailable; not bundled.
- `jianying-editor` skill plus its Python environment, for project mode.

## Verification

Before reporting completion:

- Confirm each final MP4 exists.
- Run `ffprobe` and report video/audio codecs, resolution, and missing audio if any.
- Confirm English SRTs exist when subtitles were available; for reference edits, verify English-only captions, final-timeline alignment, original styling where evidenced, and the complete ending. Execute the reference-editing checks above and report actual coverage and unverified items.
- For reference edits awaiting user approval, report the video as pending review and do not create a draft merely to satisfy the following checks. After approval and import (or in source-preparation project mode), confirm the draft is inside the resolved draft root, its metadata names that same location, media references exist inside its `assets`, and video/subtitle tracks are present as applicable. Report the draft name and full path. Distinguish file validation from actual UI opening/playback; Verify editable subtitle clips and the portrait layout in JianYing; report explicitly if UI verification was not performed.
- Mention skipped links, failed downloads, unavailable subtitles, subtitle validation failures, or missing audio.
