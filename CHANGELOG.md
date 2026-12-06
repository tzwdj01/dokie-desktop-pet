# Changelog

All notable changes to **朵朵琪桌宠（Dokie Desktop Pet）** are documented in this file.

## [1.3.6] - 2026-12-06

### Added

- **全动作演示模式（Showcase / 演示全部动作）**：
  - 新增跨端共享状态机 `src/shared/showcase.ts` 与桌面端播放驱动 `runtime/electron-helper/sprite/showcase.js`，按「待机 → 转向 → 拖拽 → 点击回应 → 漫游移动 → 动作分类（含已激活扩展动作包）→ 事件反应 → 睡姿」逻辑顺序去重收集全部可用动作。
  - 在桌面端与浏览器端右键菜单「动作」正下方新增「演示全部动作（N 支）」/「停止动作演示」快捷入口；演示期间顶部气泡实时显示当前分组、动作名与总进度，并提供「上一支 / 暂停继续 / 下一支 / 停止」交互控制。
  - 演示期间自动暂停漫游与拖拽跟随、自动跳过异常或缺失素材，全部播完后自动给出收尾提示并恢复待机或工作状态联动。

## [1.3.5] - 2026-12-06

### Added

- **Batch 3 全量 25 支透明 VP9 动作入库（全库扩容至 89 支动作 + 20 张表情）**：
  - **第 2 套仰睡睡姿（`SECOND_SLEEP_SET` +3）**：`仰睡-开始`、`仰睡-循环`、`仰睡-起来`，落盘自动解锁抱心仰睡循环。
  - **元气打工动作包（`actionPacks.work` +6）**：`打工-戴圆框镜看屏`（银色 MacBook）、`打工-开会点脑袋`（笔记本+铅笔记录）、`打工-下班伸懒腰`、`打工-摸鱼被抓慌张`（身侧小手机刷视频）、`打工-端抹茶拿铁续命`（星巴克杯）、`打工-红鞋冲刺打卡`。
  - **情绪动作包（`actionPacks.mood` +6）**：`情绪-委屈捂脸`、`情绪-得意翘红鞋`、`情绪-抱臂背过身`、`情绪-抱心撒娇晃`、`情绪-星星眼崇拜`、`情绪-震惊石化`。
  - **日常分类动作补齐（+10）**：`小动作`（`原地红鞋踩节奏`、`擦擦宝贝小红鞋`、`缩成抹茶团打盹`、`摇扇纳凉`、`偷吃曲奇被抓包`）、`玩耍`（`扑萤火虫光点`、`摇摇蒲公英`）、`茶点时光`（`捧草莓果冻条`、`喝奶绿沾奶泡`、`闻小雏菊发呆`）。

## [1.3.4] - 2026-12-06

### Added

- **独立模式发图与多模态透传**：新增 `src/standalone/attachments.ts` 本地附件落盘（PNG / JPEG / WebP / GIF 头部校验与宽高解析、SHA-256 寻址与旧文件淘汰），打通 OpenAI / Anthropic 协议多模态图像消息组装，并对不支持视觉的纯文本模型提供清晰中文切换提示。
- **自定义语音合成（Xiaomi MiMo TTS 与声音克隆）**：新增 `src/host/voice/builtin-custom-tts.ts`，支持小米 `mimo-v2.5-tts` 预置音色、`mimo-v2.5-tts-voiceclone` 本地参考音频克隆与标准 OpenAI `/v1/audio/speech`；支持一键复用 ASR 密钥、缓存指纹防串播与持久化设置。
- **全局快捷键语音输入（模式 A：停顿自动直发）**：支持自定义全局快捷键（默认 `Alt+Space`），任意界面按下即开说、端侧实时能量 VAD 静音停顿自动停录并直接发送对话，无弹窗不抢焦点；开启 `voiceAutoSend` 后悬停与对话框麦克风同样自动直发。
- **Batch 1 + Batch 2 动作与表情包扩容**：透明 VP9 动作库扩充至 64 支（新增「才艺演出」「童趣游乐」分类，含弹琵琶、红蓝 Switch 打游戏急眼、打羽毛球、荡花藤秋千等），表情包扩充至 20 张。
- **本地开发一键热更新覆写脚本**：新增 `scripts/apply-local-hot-update.mjs`（`npm run hot-update:apply` / `hot-update:status` / `hot-update:clear`），可将本地构建与素材写入热更覆写层，重启已安装应用即可免重装生效。

### Changed

- 优化设置页 `voiceEnabled` 开关文案为「对话回复与手动碎碎念播报」，明确开启后对话回复会自动朗读。
- 优化应用内检查更新遇到 GitHub `HTTP 404`（尚无线上正式 Release）时的中文提示文案。

## [1.3.3] - 2026-12-04

### Added

- **GitHub Release 发布正文自动化**：新增 `scripts/extract-release-notes.mjs` 并在 `.github/workflows/release.yml` 接入，后续每次发版自动从 `CHANGELOG.md` 提取对应版本更新日志并附带热更新/安装指引。

### Fixed

- **均衡漫游步行循环轮换并修复旧配置丢失步态池**：
  - 将 `src/shared/roam.ts` 中 `pickWeightedGait` 跨回合重复惩罚从 `0.65` 收紧到 `0.15`（单回合连走仍锁定同一套步态不中途切换，回合之间在 `漫游-红鞋悠闲走` 与 `漫游-哒哒开心跑` 间自然轮换）。
  - 修复用户旧版 `main-config.jsonc` 含自定义 `animations` 块但缺少 `moves.roam` 时丢失漫游步态池的问题（自动继承内置 `base.animations.moves.roam`）。
- **修复 L 型与不等高多显示器跨屏规划卡死**：
  - 在 `src/shared/roam.ts` 增加 `horizontalCrossSegmentValid` / `verticalCrossSegmentValid` 接缝交点重叠区校验；当朵朵琪处于高屏非重叠区或 `bottom` 模式下较低屏幕底边时，先在当前屏内主动朝接缝与共享重叠带靠拢，再顺滑跨进邻屏，并在桌面漫游驱动加入 `[dsh-pet] roam` 运行诊断日志。

## [1.3.2] - 2026-12-04

### Added

- **应用内增量热更新系统（含 Ed25519 离线验签与自动回滚底座）**：
  - 引入不可变单文件引导层 `lib/app.js`（`src/app/bootstrap.ts`）与核心包 `lib/app-core.js`（`src/app/main.ts`）双段启动架构，统一所有宿主及桌面助手资源读取优先走热更覆写层并透明回落内置包；新版本启动异常或连续未健康就绪时自动回滚，手动安装新版安装包后自动清理旧覆写层。
  - 集成零外部依赖增量分包与 `Ed25519` 离线清单验签（`src/host/hot-update/`），纯代码/UI 更新仅需下载增量代码包，新增或修改素材仅按组下载变动资源包（`dokie-code-*.mpack` / `dokie-pack-*.mpack`）并在跨版本升级时继承未变动覆写层文件。
  - 新增可选 GitHub Release **下载加速镜像开关与 HTTPS 前缀配置**（`updateMirrorEnabled` / `updateMirrorUrl`），镜像校验失败或不可达时自动回退 GitHub 直连；底层运行环境（Electron 主版本等）升级时自动提示前往下载全量包。
  - 在设置页「版本与更新」卡片及桌宠更新提示气泡接入一键热更新、实时下载进度展示与一键重启激活流程，并在 GitHub Actions 发布流水线增加 `build-hot-update` 自动打包签名任务。

## [1.3.1] - 2026-12-04

### Fixed

- **单次连续走路锁定步态（消除中途切换动作）**：
  - 在 `src/shared/roam.ts` 新增 `pickRoamBoutGait` 并同步接入 Web 与桌面端，单趟连续漫游回合（`chainLeft > 0`）内严格锁定当前步态，仅在回到休息、开启新回合或切换节奏档位失效时才轮换下一套步态。
- **支持多显示器跨屏自由走路**：
  - 将默认 `confineToScreen` 改为 `false`（支持设置页热刷新与一键切回单屏锁定）；基于完整显示面板 `panels` 识别上下左右接壤屏缝，在 `full`、`edges`、`bottom` 及害羞躲鼠标模式下均支持平滑跨屏与多点避空洞校验；修复显示器热插拔触发 `relayout` 后漫游停滞及跨屏 DPI `resize` 误回弹问题。

## [1.3.0] - 2026-12-04

### Added

- **「朵朵琪（Dokie）」独立品牌与角色重构**：
  - 确立抹茶苔藓绿毛绒小精灵形象、极简无嘴毛绒视觉自洽规范及全场景软萌治愈系交互台词。
  - 重写 `assets/config.jsonc` 默认配置，完成 P0 15 支透明 VP9 核心动画（`待机呼吸`、`东张西望转向`、`悬空晃红鞋`、3 支点击反应、2 支无缝循环漫游、3 支日常玩耍、1 支碎碎念、3 支三段式睡觉）与 6 张 P0 专属表情包（`招手元气`、`捂手期待`、`开心蹦哒`、`抱心贴贴`、`困成团子`、`吓到蹦起`）的零 404 闭环映射，并按朵朵琪动作名预置 `四季` / `元气打工` / `情绪` / `时节` 四个可扩展 `actionPacks`。
  - 新增 `dokie-flow-kit/`（含 15 支动作 `#1A6BFF` 宝蓝对齐关键帧与 Google Flow 中英双语提示词 `FLOW_PROMPTS.md`）与 `scripts/dokie-webm-pipeline.py` 自动化抠像转码脚本，支持一键扩充后续全部动作库。
  - 新增柔和绒球轻啵木琴点击音效（`assets/sound/click-duck.wav`）、真实中文语音探针（「你好朵朵琪」`assets/sound/asr-probe.wav`）、抹茶绿绒毛小手光标及朵朵琪专属应用图标与 macOS 模板托盘图标。
  - 扩充 `src/host/voice/voices.ts` 多语种内置音色清单：保留 `zh-CN-XiaoyiNeural` 为默认，新增 `zh-TW-HsiaoChenNeural`、`en-US-AnaNeural` 与 `en-US-JennyNeural`。

### Changed

- **全量品牌、数据目录与奶油抹茶 × 雏菊粉 UI 主题**：
  - 全量迁移应用标识为 `com.dokie.pet` / `DokiePet` / `dokie-desktop-pet` / `~/.dsh/dokie-pet/`，全面更新桌面外壳、托盘、设置页、CLI、Hook 安装器、人设拼装、联网搜索提示与工具气泡文案，去除称呼隔阂与动物拟声词。
  - 将设置页、悬浮气泡、右键菜单、待办卡片与互动覆盖层统一改造为暖治愈 **「奶油抹茶 × 雏菊粉」** 视觉主题，同时完整保留设置页 7 种内置字体预设自由切换能力。
  - 将 Web 端互动覆盖层（`src/client/baifan/*`）适配改造为 **「投喂小茶点」**（花蜜布丁杯与雏菊小曲奇台词、奶油抹茶计分胶囊与 `mouthRatio: 0.55` 落点对齐）。
  - 面向 `tzwdj01/mifan-desktop-pet` 与 `PC2005-cloud/dsh-pet`（MIT）上游开源基础完成独立化迁出与文档整理。
