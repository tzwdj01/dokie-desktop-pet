<div align="center">

<img src="assets/logo.png" width="112" height="112" alt="朵朵琪桌宠图标" />

# 朵朵琪桌宠 · Dokie Desktop Pet

**一只住在你桌面上的抹茶绿毛绒小精灵 —— 别着粉红小雏菊、穿着大红绒鞋，软萌元气、抱心治愈，陪你专注写代码与放松摸鱼。**

[![Release](https://img.shields.io/github/v/release/tzwdj01/dokie-desktop-pet?color=5e7a26&label=Release)](https://github.com/tzwdj01/dokie-desktop-pet/releases/latest)
![macOS](https://img.shields.io/badge/macOS-arm64%20%7C%20x64-111111?logo=apple&logoColor=white)
![Windows](https://img.shields.io/badge/Windows-x64%20NSIS%20%7C%20ZIP-0078D4?logo=windows&logoColor=white)
[![License: MIT](https://img.shields.io/badge/License-MIT-798021.svg)](./LICENSE)
[![Based on dsh-pet](https://img.shields.io/badge/Based%20on-dsh--pet-6e7781)](https://github.com/PC2005-cloud/dsh-pet)

[⬇️ 下载最新版安装包（macOS / Windows）](https://github.com/tzwdj01/dokie-desktop-pet/releases/latest) · [🎬 P0 核心动画与扩展套件](#-p0-核心动画与-google-flow-升级套件) · [🖼️ 表情包图鉴](#-p0-6-张朵朵琪专属表情包) · [💻 AI 编程陪伴联动](#-ai-编程陪伴联动codex--ccswitch--通用-hook) · [🛠️ 本地开发](#️-本地开发与构建)

</div>

> **开源声明与致谢**：本项目的核心桌面运行时、多端同步、编程状态联动与独立 AI/语音框架致谢上游开源项目 [`tzwdj01/mifan-desktop-pet`](https://github.com/tzwdj01/mifan-desktop-pet) 与 [`PC2005-cloud/dsh-pet`](https://github.com/PC2005-cloud/dsh-pet)（MIT）。仓库内的「朵朵琪（Dokie）」角色设定、极简无嘴毛绒视觉规范、奶油抹茶 × 雏菊粉主题 UI、P0 15 支透明 VP9 核心动画、6 张表情包、小手光标、多语种音色列表、全新绒球轻啵点击音效与中文语音探针、`dokie-flow-kit/` 动画扩展套件均面向 Dokie 独立重制。详情见 [LICENSE](./LICENSE)。

---

## 🌼 认识「朵朵琪（Dokie）」

<table>
<tr>
<td width="280" align="center">
  <img src="assets/main-character.png" width="240" alt="朵朵琪标准立绘" />
  <br />
  <sub><b>朵朵琪（Dokie）</b> · 抹茶苔藓绿毛绒小精灵</sub>
</td>
<td>

- **外观特征**：来自阳光软绒草坡的抹茶苔藓绿毛绒小团子——左大右小不对称圆耳，左侧大耳别着一朵粉瓣黄心五瓣小雏菊；黑豆高光圆眼、亮黄小圆鼻、**极简无嘴毛绒设计**，穿着大红绒面小红鞋，怀里常抱着一颗毛绒粉红爱心。
- **核心性格**：软萌元气（热情招手、蹦跳欢呼、红鞋哒哒跑）+ 轻度害羞与小认真（被夸或被戳小黄鼻会捂手害羞）+ 治愈陪伴（疲惫、卡壳或熬夜时抱粉红爱心温柔打气，不说教不嘲讽）。
- **默认声音与多语种音色**：内置微软 Edge 免费音色 `edge/zh-CN-XiaoyiNeural`（晓伊 · 活泼，默认），并补充台湾女声 `zh-TW-HsiaoChenNeural` 与英文软萌音色 `en-US-AnaNeural`、`en-US-JennyNeural`，支持设置页一键试听。
- **自由字体切换**：内置「软糖体」及系统字体共 **7 种字体预设**（见 `src/shared/fonts.ts`），可在设置页自由切换字体种类、字号与「跟随宠物缩放」。
- **物理手感**：支持拖拽拎起（`悬空晃红鞋`）、Q 弹抛掷回弹，默认开启**多显示器跨屏自主漫游**与单趟步行统一步态控制（支持设置页/菜单随时切换开关、单屏锁定、活动范围与步伐节奏，工作状态联动时自动暂停并在任务完成后继续漫游）。
- **经典睡梦台词**：
  - _「呼呼……小红鞋先脱好，朵朵琪眯一会儿哒～」_
  - _「唔……别戳小黄鼻头嘛，再让我睡五秒钟……」_
  - _「揉揉眼睛整理好小花，朵朵琪满电复活啦！」_

</td>
</tr>
</table>

---

## 🎬 P0 核心动画与 Google Flow 升级套件

### 1. 内置 P0 15 支立即可用透明 VP9 动画（`assets/webm/*.webm`）

全部素材均为 `640×360`、`24fps`、VP9 带透明通道（`yuva420p` + `alpha_mode=1`），并在 `assets/config.jsonc` 完成闭环映射：

| 分类                   | 数量 | 动作名称                                          | 用途说明                                                           |
| ---------------------- | :--: | ------------------------------------------------- | ------------------------------------------------------------------ |
| **待机 / 转向 / 拖拽** |  3   | `待机呼吸`、`东张西望转向`、`悬空晃红鞋`          | 日常呼吸待机、转身张望、拎起晃小红鞋（兼作 `events.balance` 兜底） |
| **点击互动反应**       |  3   | `点击-热情招手`、`点击-抱心贴贴`、`点击-开心蹦跳` | 轻点随机互动反应（同时兼作 `workStatus` 等待/异常/庆祝回落）       |
| **全屏无缝漫游**       |  2   | `漫游-红鞋悠闲走`、`漫游-哒哒开心跑`              | `seamlessLoop: true, nativeFacing: "left"`，并兼作短步移动         |
| **日常与玩耍**         |  3   | `歪头眨眼发呆`、`照镜整理小雏菊`、`哒哒敲小键盘`  | 闲置随机、右键点播及 `workStatus` 思考/结果/工作态回落             |
| **碎碎念气泡演出**     |  1   | `碎碎念-晃小花嘀咕`                               | 自动碎碎念与对话气泡联动                                           |
| **三段式睡觉**         |  3   | `睡觉-开始`、`睡觉-循环`、`睡觉-起来`             | 蜷缩月牙眼趴睡 → 揉眼起身整理小雏菊                                |

> **扩展动作包预置**：`assets/config.jsonc` 已按朵朵琪规范名预置 **四季**、**元气打工**、**情绪**、**时节（±3 天自动开启）** 四个扩展 `actionPacks`。未放入对应 `.webm` 前会自动静默跳过；素材补齐入库 `assets/webm/` 后即自动解锁。

### 2. 使用 `dokie-flow-kit/` 通过 Google Flow 升级全量动画

仓库内置了 `dokie-flow-kit/` 套件与批处理管线脚本 `scripts/dokie-webm-pipeline.py`，方便使用 Google Flow（Veo）First-Last Frame 模式生成更丰富的朵朵琪高清动画并一键入库：

1. **查看对齐关键帧与提示词**：
   - 关键帧目录 `dokie-flow-kit/keyframes/`：已按 `1280×720` 纯无影宝蓝底 `#1A6BFF`、水平居中、鞋底锚点统一对齐与极简无嘴规范备好首尾帧。
   - 提示词文档 [`dokie-flow-kit/FLOW_PROMPTS.md`](./dokie-flow-kit/FLOW_PROMPTS.md)：逐条提供中英双语 First-Last Frame Prompt。
2. **生成并放入原始视频**：在 Google Flow 中上传对应关键帧与提示词生成视频后，将原视频按规范动作名（如 `点击-害羞捂手.mp4`）放入 `dokie-flow-kit/flow-raw/`。
3. **一键抠像转码入库**：运行批处理管线脚本自动完成 `#1A6BFF` 宝蓝幕抠像、边缘去溢色（Despill）、鞋底对齐（`FEET_Y=330`）与 `640×360 24fps VP9 alpha` 转码：
   ```bash
   python scripts/dokie-webm-pipeline.py
   ```
   生成的 `.webm` 会自动输出到 `assets/webm/` 并校验四角透明度与体积上限。

---

## 🖼️ P0 6 张朵朵琪专属表情包

开启 AI 对话或自动碎碎念后，朵朵琪会根据语境在气泡与聊天窗中自动配图（严格遵循**无嘴毛绒**设定，可在右键菜单「配图」中自由开关）：

| 键名       | 适用语境                   | 键名       | 适用语境                     |
| ---------- | -------------------------- | ---------- | ---------------------------- |
| `招手元气` | 打招呼、欢迎上线、开心附和 | `抱心贴贴` | 温柔安慰、比心感谢、加油打气 |
| `捂手期待` | 害羞被夸、乖巧期待、求投喂 | `困成团子` | 犯困、熬夜、想睡觉、精力见底 |
| `开心蹦哒` | 大功告成、超开心、庆祝收工 | `吓到蹦起` | 突发反转、出 Bug 慌张、吃惊  |

> Web 端（DSH 浮层）同时保留兼容性互动玩法 **「投喂小茶点」**（`src/client/baifan/*`，配置 `animations.baifan` 后生效，使用花蜜布丁杯与雏菊小曲奇及 7 组朵朵琪暖萌台词；独立 Electron 桌面端默认不挂载该 Web 浮层）。

---

## 🎙️ 能听能说的独立 AI 与语音体验

在桌面右键朵朵琪（或 `Cmd + 左键` / 右键 → **「打开朵朵琪设置」**）即可打开奶油抹茶主题本地设置面板，所有配置与 API 密钥仅保存在本机 `~/.dsh/dokie-pet/`：

- **对话模型连接**：支持 **OpenAI 兼容**、**Anthropic 兼容**、**DeepSeek 官方**（支持开启「对话联网搜索」）、**opencode Go** 与 **commandcode**。
- **语音播报（TTS）**：内置微软 Edge 免费多语种音色（`zh-CN-XiaoyiNeural`、`zh-TW-HsiaoChenNeural`、`en-US-AnaNeural`、`en-US-JennyNeural` 等）及 DeepSeek TTS，设置页支持一键试听。
- **语音识别（ASR · 双协议）**：支持 `/v1/audio/transcriptions` 与 `chat-audio`（`/v1/chat/completions` 纯音频分段），内置真实中文语音探针 `assets/sound/asr-probe.wav`（「你好朵朵琪」）连通性测试与点击音效 `assets/sound/click-duck.wav`（柔和绒球轻啵木琴双音）。

---

## 💻 AI 编程陪伴联动（Codex + ccswitch / 通用 Hook）

朵朵琪默认开启 **「工作状态联动」**，支持零侵入接入：

1. **Codex 免配置只读监听**：自动监听 `CODEX_HOME/sessions`、`~/.codex/sessions/` 与 `DSH_PET_CODEX_SESSIONS_DIRS`，在 `thinking / working / result / waiting / success / error` 6 档状态间实时切换动画与气泡。
2. **通用外部 Hook 脚本**：应用启动后会导出本机端口与令牌到 `~/.dsh/dokie-pet/standalone-runtime.json`，可通过 [`scripts/agent-hook.mjs`](./scripts/agent-hook.mjs) 或安装脚本 `node scripts/install-codex-hook.mjs` / `node scripts/install-antigravity-hook.mjs` 一键接入：
   ```bash
   node scripts/agent-hook.mjs thinking "正在认真想办法…"
   node scripts/agent-hook.mjs working "哒哒敲代码赶工中"
   node scripts/agent-hook.mjs success "全部搞定！原地蹦个高庆祝"
   node scripts/agent-hook.mjs clear
   ```

---

## 📦 下载安装与快捷键

前往 [**GitHub Releases 页面**](https://github.com/tzwdj01/dokie-desktop-pet/releases/latest) 下载对应平台安装包：

- **macOS（`arm64` / `x64`）**：下载 `DokiePet-mac-arm64.dmg` 或 `DokiePet-mac-x64.dmg`，拖入 **Applications**。若首次打开遇到系统未公证提示，可执行 `xattr -cr /Applications/DokiePet.app`。
- **Windows（`x64`）**：下载 `DokiePet-win-x64.exe` 安装向导或 `DokiePet-win-x64.zip` 绿色版（快捷方式名称为 **「朵朵琪桌宠」**）。
- **应用内增量热更新与镜像加速**：v1.3.2 起支持 `Ed25519` 离线验签增量热更新（含崩溃自动回滚），发现新版后可在桌宠气泡或「朵朵琪设置 → 版本与更新」点击 **一键热更新** 并重启生效；网络受限时可在同一卡片开启 **启用下载加速镜像** 并填写可信 HTTPS 代理前缀（校验失败或不可达时自动回退 GitHub 直连）。

| 操作 / 按键             | 说明                                                                   |
| ----------------------- | ---------------------------------------------------------------------- |
| `Cmd + 左键` / 右键菜单 | 打开「朵朵琪设置」（AI 模型 / ASR / 音色 / 7 种字体预设 / 动作与配图） |
| `L` 键                  | 打开与朵朵琪对话窗口（支持语音识别、文字、表情配图与动作联动）         |
| `D` 键                  | 打开桌面待办事项与定时语音提醒                                         |
| `Z` 键                  | 哄朵朵琪进入三段式睡觉 / 唤醒朵朵琪                                    |
| 左键拖拽                | 拎起朵朵琪（`悬空晃红鞋`），松手按速度产生 Q 弹抛掷与边缘回弹          |

---

## 🛠️ 本地开发与构建

> 环境要求：Node.js `>= 22.12.0`（推荐 Node 24）。

```bash
git clone https://github.com/tzwdj01/dokie-desktop-pet.git
cd dokie-desktop-pet
npm ci

npm run build          # 构建宿主/客户端/独立应用产物与 TypeScript 类型声明
npm run typecheck      # 严格类型检查
npm run lint           # ESLint 代码规范检查
npm test               # 运行全量单元测试
npm run prepack        # 完整预检（含 OpenAPI 契约、循环依赖、打包资产对齐检查）

npm run dist:mac       # 在 macOS 上本地打包 arm64 DMG 与 ZIP
npm run dist:win       # 打包 Windows NSIS EXE 与 ZIP
```

---

## 📄 开源协议

本项目基于 [MIT License](./LICENSE) 开源；核心架构与桌面运行时致谢上游开源项目 [`tzwdj01/mifan-desktop-pet`](https://github.com/tzwdj01/mifan-desktop-pet) 与 [`PC2005-cloud/dsh-pet`](https://github.com/PC2005-cloud/dsh-pet)。
