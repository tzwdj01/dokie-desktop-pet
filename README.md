<div align="center">

<img src="assets/logo.png" width="112" height="112" alt="朵朵琪桌宠图标" />

# 朵朵琪桌宠 · Dokie Desktop Pet

**面向桌面陪伴与 AI 编程协同的跨平台开源桌面宠物 —— 原型致敬 SUNNYMORE 毛绒玩具 IP「朵朵琪（Dokie）」，集 125 支透明动画、物理交互引擎、多模态 AI 语音、编程状态联动与签名增量热更新于一体。**

[![Release](https://img.shields.io/github/v/release/tzwdj01/dokie-desktop-pet?color=5e7a26&label=Release)](https://github.com/tzwdj01/dokie-desktop-pet/releases/latest)
![macOS](https://img.shields.io/badge/macOS-arm64%20%7C%20x64-111111?logo=apple&logoColor=white)
![Windows](https://img.shields.io/badge/Windows-x64%20NSIS%20%7C%20ZIP-0078D4?logo=windows&logoColor=white)
![Electron](https://img.shields.io/badge/Electron-43.3.0-47848F?logo=electron&logoColor=white)
[![License: MIT](https://img.shields.io/badge/License-MIT-798021.svg)](./LICENSE)
[![Based on dsh-pet](https://img.shields.io/badge/Based%20on-dsh--pet-6e7781)](https://github.com/PC2005-cloud/dsh-pet)
[![Support Original](https://img.shields.io/badge/支持正版-SUNNYMORE%20朵朵琪-e86f7c)](https://item.jd.com/10218341260624.html)

[下载安装包](https://github.com/tzwdj01/dokie-desktop-pet/releases/latest) · [产品定位](#产品定位与核心价值) · [角色与体验规范](#角色设定与体验语言) · [核心功能矩阵](#核心功能矩阵) · [AI 与语音](#多模态-ai-与全链路语音交互) · [编程联动](#ai-编程陪伴联动) · [架构与安全](#系统架构增量热更新与安全边界) · [安装与快捷键](#安装指南与交互速查) · [开发者指南](#本地开发与资产管线)

</div>

> **原型 IP 致敬与非商用声明**：本项目角色形象致敬治愈系潮流毛绒玩具品牌 **SUNNYMORE** 旗下原创 IP **「朵朵琪（Dokie）」**。作者因喜爱正版实体毛绒公仔而基于个人兴趣制作本桌面软件，**完全开源且不用于任何商业盈利用途**；原始角色与品牌知识产权均归原版权方 SUNNYMORE 所有。如权利方认为存在任何侵权或不妥之处，请通过 GitHub Issues 联系，本人将在收到通知后第一时间下架或删除相关内容。欢迎支持官方正版实体公仔 👉 [**前往京东正版页面**](https://item.jd.com/10218341260624.html)。
>
> **开源协议与上游致谢**：软件代码基于 [MIT License](./LICENSE) 开源；核心桌面运行时、跨端配置架构、增量热更新底座与独立 AI 框架致谢上游开源项目 [`tzwdj01/mifan-desktop-pet`](https://github.com/tzwdj01/mifan-desktop-pet) 与 [`PC2005-cloud/dsh-pet`](https://github.com/PC2005-cloud/dsh-pet)（MIT）。仓库内围绕朵朵琪制作的 125 支透明 VP9 动画、20 张无嘴毛绒表情包、奶油抹茶 × 雏菊粉主题 UI、无指小球手光标、通知徽章、中文语音探针及动画生产管线均属非商用致敬二创资产。

---

## 产品定位与核心价值

**朵朵琪桌宠（Dokie Desktop Pet）** 是一款兼顾**情绪陪伴**与**轻量化桌面效率**的跨平台开源桌面伴侣。不同于传统仅播放固定循环图的静态桌宠，产品以「低打扰、强反馈、纯本地隐私」为设计原则，将治愈系毛绒形象与实时物理模拟、端到端多模态 AI 语音、以及 AI 编程工具状态可视化深度融合，让桌面角落常驻一位既能安静陪写代码、又能随时语音对话和互动解闷的小搭子。

### 核心使用场景

| 使用场景             | 目标痛点                                 | 朵朵琪产品方案                                                                              |
| -------------------- | ---------------------------------------- | ------------------------------------------------------------------------------------------- |
| **专注编程陪伴**     | AI Agent 长任务执行/等待审批时易漏看进度 | 免配置只读监听 Codex 与 Antigravity 会话日志，通过 6 档专属工作动画与气泡实时映射运行状态   |
| **零切窗 AI 助手**   | 临时提问、识图或记待办需要频繁切换浏览器 | 全局快捷键语音直发（`Alt+Space` 端侧 VAD）、拖图/截图识图（上限 5 MiB）、桌面待办与语音提醒 |
| **多屏治愈桌面氛围** | 单调桌宠易审美疲劳、多显示器跨屏易卡顿   | 125 支透明 VP9 动画 + 24 节气天文历法自动联动 + 跨 DPI 多屏漫游 + 多子步 Q 弹物理互动       |

### 产品规格一览

| 维度           | 规格说明                                                                                              |
| -------------- | ----------------------------------------------------------------------------------------------------- |
| **运行形态**   | 双形态运行：macOS / Windows 独立桌面应用（Electron `43.3.0`）+ DSH Cordis 浏览器插件                  |
| **平台支持**   | macOS（Apple Silicon `arm64` / Intel `x64`，DMG & ZIP）、Windows（`x64`，NSIS 安装向导 & 绿色 ZIP）   |
| **动态资产**   | 内置 **125 支** `640×360` `24fps` `VP9 + Alpha` 全透明动画，覆盖 15 个分类与 4 大可开关扩展动作包     |
| **表情与视觉** | **20 张** 极简无嘴毛绒表情包、高分屏无指小球手抓握光标（`1x`/`@2x`）、5 类通知徽章、7 种内置/系统字体 |
| **AI 协议**    | 原生支持 OpenAI 兼容、Anthropic 兼容、DeepSeek 官方（含联网搜索与余额查询）、opencode Go、commandcode |
| **语音链路**   | Edge 免费 7 组多语种 TTS、小米 MiMo TTS（风格指令 + 3–10s 音色克隆）、OpenAI/MiMo ASR、端侧能量 VAD   |
| **更新与安全** | 双段引导 + Ed25519 离线验签增量 `.mpack` 热更新、连续失败自动回滚、配置与密钥 100% 本机持久化         |

---

## 角色设定与体验语言

<table>
<tr>
<td width="270" align="center">
  <img src="assets/main-character.png" width="230" alt="朵朵琪标准立绘" />
  <br />
  <sub><b>朵朵琪（Dokie）</b> · SUNNYMORE 原型致敬重绘</sub>
</td>
<td>

- **创作初衷**：作者在购买 SUNNYMORE 正版实体「朵朵琪」毛绒公仔后，被其柔软治愈的仙人掌小精灵设定所打动——外表独立坚强，触感细腻柔软，给予日常“安全拥抱”的温柔陪伴。本项目据此将这份桌面陪伴延伸至电脑屏幕，坚持**完全开源、零商业化**；喜欢实体公仔欢迎支持[正版周边](https://item.jd.com/10218341260624.html)。
- **视觉识别规范**：抹茶苔藓绿毛绒小团子、左大右小不对称圆耳（左耳别粉瓣黄心五瓣小雏菊）、黑豆高光圆眼、亮黄小圆鼻、**极简无嘴毛绒设定**、大红绒面小红鞋与怀中毛绒粉红爱心。界面统一采用奶油抹茶 × 雏菊粉配色体系。
- **人设与交互语气**：软萌元气、轻度害羞、不说教不嘲讽；日常闲聊与碎碎念默认控制在 20 字以内短促自然，严肃问答则清晰展开要点。内置多组经典睡梦与唤醒台词（如 _「呼呼……小红鞋先脱好，朵朵琪眯一会儿哒～」_）。
- **排布与字体系统**：内置「上首软糖体」（`candy`）等 **7 种字体预设**（见 `src/shared/fonts.ts`），支持 `4–200px` 字号微调与「跟随宠物缩放」，桌面与浏览器端共享同一套字号及气泡边距换算模型。

</td>
</tr>
</table>

---

## 核心功能矩阵

### 1. 物理交互引擎、多屏漫游与桌面适配

| 模块               | 核心能力与工程细节                                                                                                                                           |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **多子步抛掷物理** | 左键拎起触发 `悬空晃红鞋`，松手按初速抛出；采用多子步积分归约碰撞，避免高速甩出漏判屏边或砸地挤压失真，支持屏幕边缘弹跳与多宠相互碰撞                        |
| **飞行倾角与回正** | 飞行过程身体随水平/垂直速度向量动态倾斜，落地或静止后以 18 Hz 平滑回正；可通过 `physics.flightTilt`（默认开启）随时开关                                      |
| **撞击反应动画池** | 高速撞墙或与多宠相撞时触发 `animations.impacts` 反应（默认映射至 `被吓一跳蹦起`、`情绪-震惊石化`），睡姿下静默忽略；受 `physics.impactAnimEnabled` 控制      |
| **跨屏与跨 DPI**   | 默认开启全屏自主漫游（`confineToScreen: false`），支持 L 型/不等高多显示器接缝平滑规划；内置 `scaleSeamsOf()` 折叠跨缩放屏缝边距误差，消除抖动               |
| **漫游步态与节奏** | 单趟连续走路严格锁定当前步态避免中途跳帧，回合间按权重在 7 套无缝步态间均衡轮换，提供 `slow / normal / lively` 三档节奏与害羞躲鼠标开关                      |
| **桌面系统集成**   | Win32 / macOS 托盘一键勾选「开机自启」（读写系统 Login Items）、macOS Dock 显隐与浅/深色自适应模板托盘图标、全局「悬浮显示名字」开关（`nameTooltipEnabled`） |

### 2. 125 支透明动作体系、全动作演示与时节联动

所有内置动作均为 `640×360 @ 24fps` 透明通道 `VP9 + Alpha` 视频，直接悬浮叠加于桌面壁纸与任意窗口之上，无底色遮挡。

#### 动态效果精选预览

<table>
<tr>
<td align="center" width="25%">
  <img src="docs/previews/idle-breath.gif" alt="待机呼吸" width="100%" /><br />
  <b>待机呼吸</b><br />
  <sub>日常眨眼与轻柔呼吸待机</sub>
</td>
<td align="center" width="25%">
  <img src="docs/previews/click-hug-heart.gif" alt="点击-抱心贴贴" width="100%" /><br />
  <b>点击 · 抱心贴贴</b><br />
  <sub>抱紧粉红爱心温柔治愈</sub>
</td>
<td align="center" width="25%">
  <img src="docs/previews/talent-pipa.gif" alt="才艺-弹琵琶" width="100%" /><br />
  <b>才艺 · 弹琵琶</b><br />
  <sub>怀抱小琵琶优雅拨弦</sub>
</td>
<td align="center" width="25%">
  <img src="docs/previews/play-swing.gif" alt="游乐-荡花藤秋千" width="100%" /><br />
  <b>游乐 · 荡花藤秋千</b><br />
  <sub>迎着小花藤悠闲荡秋千</sub>
</td>
</tr>
<tr>
<td align="center" width="25%">
  <img src="docs/previews/play-switch.gif" alt="游乐-打游戏急眼" width="100%" /><br />
  <b>游乐 · 打游戏急眼</b><br />
  <sub>红蓝 Switch 激战小手狂按</sub>
</td>
<td align="center" width="25%">
  <img src="docs/previews/work-latte.gif" alt="打工-端抹茶拿铁续命" width="100%" /><br />
  <b>打工 · 抹茶拿铁续命</b><br />
  <sub>喝一口热拿铁继续搬砖</sub>
</td>
<td align="center" width="25%">
  <img src="docs/previews/work-coding.gif" alt="工作-狂敲键盘" width="100%" /><br />
  <b>工作 · 狂敲键盘</b><br />
  <sub>编程联动执行阶段同步赶工</sub>
</td>
<td align="center" width="25%">
  <img src="docs/previews/sleep-supine.gif" alt="仰睡-循环" width="100%" /><br />
  <b>睡姿 · 抱心仰睡循环</b><br />
  <sub>第二套睡姿，抱爱心安心充电</sub>
</td>
</tr>
</table>

<details>
<summary><b>展开查看全量 125 支内置透明 VP9 动作清单（与 <code>assets/config.jsonc</code> 及 <code>assets/webm/</code> 严格对齐）</b></summary>

| 分类                            | 数量 | 动作名称                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| ------------------------------- | :--: | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **待机 / 转向 / 拖拽**          |  3   | `待机呼吸`、`东张西望转向`、`悬空晃红鞋`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| **点击互动反应**                |  5   | `点击-热情招手`、`点击-抱心贴贴`、`点击-开心蹦跳`、`点击-害羞捂手`、`点击-捂耳护花`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **自主漫游步伐**                |  7   | `漫游-红鞋悠闲走`、`漫游-好奇张望走`、`漫游-得意蹦跶走`、`漫游-红鞋小碎步`、`漫游-哒哒开心跑`、`漫游-绒团慢挪步`、`漫游-红鞋冲刺跑`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| **碎碎念气泡演出**              |  3   | `碎碎念-晃小花嘀咕`、`碎碎念-捂手轻叹气`、`碎碎念-跺红鞋小声念`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| **日常小动作**                  |  11  | `歪头眨眼发呆`、`照镜整理小雏菊`、`伸懒腰揉眼睛`、`拍拍绒毛理小花`、`晃晃大耳摇小花`、`被吓一跳蹦起`、`原地红鞋踩节奏`、`擦擦宝贝小红鞋`、`缩成抹茶团打盹`、`摇扇纳凉`、`偷吃曲奇被抓包`                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| **日常玩耍**                    |  6   | `哒哒敲小键盘`、`拍拍粉绒球`、`纸袋探头张望`、`追飘落花瓣转圈`、`扑萤火虫光点`、`摇摇蒲公英`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| **茶点时光**                    |  5   | `啃雏菊小曲奇`、`挖抹茶花蜜布丁`、`捧草莓果冻条`、`喝奶绿沾奶泡`、`闻小雏菊发呆`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| **才艺演出**                    |  12  | `才艺-轻快摇摆舞`、`才艺-弹琵琶`、`才艺-小提琴演奏`、`才艺-吹小木笛`、`才艺-三球抛接`、`才艺-小花魔术`、`才艺-凭空生花`、`才艺-蝴蝶环绕开花`、`才艺-吹七彩泡泡`、`才艺-吹粉红气球`、`才艺-转圈展示`、`才艺-悠闲哼歌晃脚`                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| **童趣游乐**                    |  13  | `游乐-荡花藤秋千`、`游乐-骑小木马`、`游乐-放雏菊风筝`、`游乐-玩彩色魔方`、`游乐-拆蝴蝶结礼物`、`游乐-打游戏急眼`、`游乐-踢小花毽子`、`游乐-抽旋转陀螺`、`游乐-滋水枪玩耍`、`游乐-下五子棋`、`游乐-小动物环绕`、`游乐-敲屏打招呼`、`游乐-打羽毛球`                                                                                                                                                                                                                                                                                                                                                                                                         |
| **三段式睡觉（两套）**          |  6   | 趴睡（`睡觉-开始`、`睡觉-循环`、`睡觉-起来`）+ 抱心仰睡（`仰睡-开始`、`仰睡-循环`、`仰睡-起来`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| **专属工作状态**                |  6   | `工作-歪头思考`、`工作-狂敲键盘`、`工作-整理花瓣便签`、`工作-捂手等确认`、`工作-撒花庆祝`、`工作-抱心安抚`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| **扩展包 · 四季**               |  6   | `四季-春天追蝴蝶`、`四季-夏天吹风扇摊平`、`四季-秋天踩落叶`、`四季-冬天钻被窝`、`四季-春日晒太阳打滚`、`四季-冬日捧热茶暖手`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| **扩展包 · 元气打工**           |  6   | `打工-戴圆框镜看屏`、`打工-开会点脑袋`、`打工-下班伸懒腰`、`打工-摸鱼被抓慌张`、`打工-端抹茶拿铁续命`、`打工-红鞋冲刺打卡`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| **扩展包 · 情绪**               |  6   | `情绪-委屈捂脸`、`情绪-得意翘红鞋`、`情绪-抱臂背过身`、`情绪-抱心撒娇晃`、`情绪-星星眼崇拜`、`情绪-震惊石化`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| **扩展包 · 节日（含 24 节气）** |  30  | 节日（6）：`节日-过年讨红包`、`节日-中秋赏月`、`节日-圣诞红帽`、`节日-万圣南瓜灯`、`节日-堆雪人玩雪`、`节日-跨年放烟花`；二十四节气（24）：`节气-立春举迎春枝`、`节气-雨水撑油纸伞`、`节气-惊蛰探头听雷`、`节气-春分立彩蛋`、`节气-清明捧青团`、`节气-谷雨采新茶`、`节气-立夏挂彩蛋袋`、`节气-小满捧麦穗`、`节气-芒种戴小斗笠`、`节气-夏至抱冰西瓜`、`节气-小暑荷叶遮阳`、`节气-大暑抱酸梅汤`、`节气-立秋捧大秋桃`、`节气-处暑放荷花灯`、`节气-白露接晶莹露`、`节气-秋分摇桂花枝`、`节气-寒露捧小菊花`、`节气-霜降捧糖炒栗`、`节气-立冬端热饺子`、`节气-小雪伸手接雪`、`节气-大雪滚大雪球`、`节气-冬至端热汤圆`、`节气-小寒捧烤红薯`、`节气-大寒围炉煮茶` |

</details>

#### 动作包编排策略（`actionPacks`）与全动作演示（Showcase）

| 扩展包 / 机制             | 数量 | 默认策略 | 触发与调度机制                                                                                                                                                                  |
| ------------------------- | :--: | :------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **四季 (`seasons`)**      |  6   |  `true`  | 加入日常随机动作池，可在设置页独立开关，缺失素材时自动静默跳过                                                                                                                  |
| **元气打工 (`work`)**     |  6   |  `true`  | 办公与加班日常随机演出，支持独立开关                                                                                                                                            |
| **情绪 (`mood`)**         |  6   |  `true`  | 丰富日常情绪反馈与撞击/对话表达，支持独立开关                                                                                                                                   |
| **节日 (`festival`)**     |  30  |  `auto`  | 零外部依赖 1900–2100 年 Jean Meeus 视太阳黄经算法（`solar-terms.ts`）：春节/中秋/万圣/圣诞/跨年/元旦前后 3 天、二十四节气前后 1 天自动激活（节日优先）；支持手动切换 `on`/`off` |
| **全动作演示 (Showcase)** | 全部 | 手动触发 | 右键菜单 →「演示全部动作（N 支）」，按「待机→转向→拖拽→点击→漫游→分类与动作包→事件→睡姿」去重轮播，气泡实时展示分组/名称/进度并支持上/下一支、暂停、`Esc` 退出                  |

> 6 档专属工作状态动作与第 2 套抱心仰睡三段动画由 `src/host/action-packs.ts` 自动按磁盘资产存在性动态装配：素材就绪时自动解锁，缺失时无感降级至内置回落动作。

### 3. 20 张专属无嘴毛绒表情包图鉴

AI 对话与定时碎碎念可根据当前语境自动挑选贴合心情的配图展示于气泡和对话窗口中；用户亦可在右键「配图」子菜单中按单张开关或主动点播。

<table>
<tr>
<td align="center" width="25%">
  <img src="assets/memes/%E6%8B%9B%E6%89%8B%E5%85%83%E6%B0%94.png" width="112" alt="招手元气" /><br />
  <b>招手元气</b><br /><sub>打招呼 / 欢迎上线</sub>
</td>
<td align="center" width="25%">
  <img src="assets/memes/%E6%8D%82%E6%89%8B%E6%9C%9F%E5%BE%85.png" width="112" alt="捂手期待" /><br />
  <b>捂手期待</b><br /><sub>害羞被夸 / 乖巧期待</sub>
</td>
<td align="center" width="25%">
  <img src="assets/memes/%E5%BC%80%E5%BF%83%E8%B9%A6%E5%93%92.png" width="112" alt="开心蹦哒" /><br />
  <b>开心蹦哒</b><br /><sub>大功告成 / 庆祝收工</sub>
</td>
<td align="center" width="25%">
  <img src="assets/memes/%E6%8A%B1%E5%BF%83%E8%B4%B4%E8%B4%B4.png" width="112" alt="抱心贴贴" /><br />
  <b>抱心贴贴</b><br /><sub>温柔安慰 / 比心打气</sub>
</td>
</tr>
<tr>
<td align="center" width="25%">
  <img src="assets/memes/%E5%9B%B0%E6%88%90%E5%9B%A2%E5%AD%90.png" width="112" alt="困成团子" /><br />
  <b>困成团子</b><br /><sub>犯困熬夜 / 精力见底</sub>
</td>
<td align="center" width="25%">
  <img src="assets/memes/%E5%90%93%E5%88%B0%E8%B9%A6%E8%B5%B7.png" width="112" alt="吓到蹦起" /><br />
  <b>吓到蹦起</b><br /><sub>突发反转 / 出 Bug 慌张</sub>
</td>
<td align="center" width="25%">
  <img src="assets/memes/%E7%82%AB%E5%B0%8F%E8%8C%B6%E7%82%B9.png" width="112" alt="炫小茶点" /><br />
  <b>炫小茶点</b><br /><sub>下午茶 / 抹茶布丁治愈</sub>
</td>
<td align="center" width="25%">
  <img src="assets/memes/%E8%B1%86%E8%B1%86%E7%9C%BC%E6%94%BE%E7%A9%BA.png" width="112" alt="豆豆眼放空" /><br />
  <b>豆豆眼放空</b><br /><sub>无语 / 冷笑话轻微吐槽</sub>
</td>
</tr>
<tr>
<td align="center" width="25%">
  <img src="assets/memes/%E6%8D%82%E8%80%B3%E6%8A%A4%E8%8A%B1.png" width="112" alt="捂耳护花" /><br />
  <b>捂耳护花</b><br /><sub>无害小脾气 / 轻轻抗议</sub>
</td>
<td align="center" width="25%">
  <img src="assets/memes/%E8%BD%AF%E7%BB%B5%E7%BB%B5%E7%98%AB%E5%B9%B3.png" width="112" alt="软绵绵瘫平" /><br />
  <b>软绵绵瘫平</b><br /><sub>累瘫摸鱼 / 拒绝硬扛</sub>
</td>
<td align="center" width="25%">
  <img src="assets/memes/%E6%8A%B1%E5%BF%83%E5%85%85%E7%94%B5%E4%B8%AD.png" width="112" alt="抱心充电中" /><br />
  <b>抱心充电中</b><br /><sub>休眠回血 / 暂停营业</sub>
</td>
<td align="center" width="25%">
  <img src="assets/memes/%E6%AD%AA%E5%A4%B4%E8%AE%A4%E7%9C%9F%E7%9B%AF.png" width="112" alt="歪头认真盯" /><br />
  <b>歪头认真盯</b><br /><sub>围观进度 / 陪学写代码</sub>
</td>
</tr>
<tr>
<td align="center" width="25%">
  <img src="assets/memes/%E7%8B%82%E6%95%B2%E4%BB%A3%E7%A0%81.png" width="112" alt="狂敲代码" /><br />
  <b>狂敲代码</b><br /><sub>赶工肝进度 / 修 Bug</sub>
</td>
<td align="center" width="25%">
  <img src="assets/memes/%E7%86%AC%E5%A4%9C%E5%86%92%E6%98%9F.png" width="112" alt="熬夜冒星" /><br />
  <b>熬夜冒星</b><br /><sub>加班眼花 / 提醒早点睡</sub>
</td>
<td align="center" width="25%">
  <img src="assets/memes/%E5%A4%A7%E6%8B%87%E6%8C%87%E7%82%B9%E8%B5%9E.png" width="112" alt="大拇指点赞" /><br />
  <b>大拇指点赞</b><br /><sub>夸奖赞同 / 干得漂亮</sub>
</td>
<td align="center" width="25%">
  <img src="assets/memes/%E7%AB%AF%E8%8C%B6%E5%90%83%E7%93%9C.png" width="112" alt="端茶吃瓜" /><br />
  <b>端茶吃瓜</b><br /><sub>围观热闹 / 好奇打听</sub>
</td>
</tr>
<tr>
<td align="center" width="25%">
  <img src="assets/memes/%E6%92%92%E8%8A%B1%E6%94%B6%E5%B7%A5.png" width="112" alt="撒花收工" /><br />
  <b>撒花收工</b><br /><sub>下班收工 / 任务完成</sub>
</td>
<td align="center" width="25%">
  <img src="assets/memes/%E9%97%AE%E5%8F%B7%E6%AD%AA%E5%A4%B4.png" width="112" alt="问号歪头" /><br />
  <b>问号歪头</b><br /><sub>疑惑反问 / 求解释</sub>
</td>
<td align="center" width="25%">
  <img src="assets/memes/%E6%89%98%E8%84%B8%E5%8F%91%E5%91%86.png" width="112" alt="托脸发呆" /><br />
  <b>托脸发呆</b><br /><sub>走神放空 / 静静陪伴</sub>
</td>
<td align="center" width="25%">
  <img src="assets/memes/%E6%8A%B1%E7%B4%A7%E6%9A%96%E8%8C%B6.png" width="112" alt="抱紧暖茶" /><br />
  <b>抱紧暖茶</b><br /><sub>天冷暖身 / 喝口热水休息</sub>
</td>
</tr>
</table>

### 4. 听觉反馈、无指小球手光标与状态徽章

<table>
<tr>
<td align="center" width="18%">
  <img src="assets/pic/cursor-grab@2x.png" width="44" alt="悬停小球手光标" /><img src="assets/pic/cursor-grabbing@2x.png" width="44" alt="夹紧小球手光标" /><br />
  <sub>无指小球手抓握光标（@2x）</sub>
</td>
<td align="center" width="16%">
  <img src="assets/pic/notify-done.png" width="52" alt="完成通知徽章" /><br />
  <sub>任务完成</sub>
</td>
<td align="center" width="16%">
  <img src="assets/pic/notify-approval.png" width="52" alt="审批确认徽章" /><br />
  <sub>等待确认</sub>
</td>
<td align="center" width="16%">
  <img src="assets/pic/notify-question.png" width="52" alt="问号通知徽章" /><br />
  <sub>提问交互</sub>
</td>
<td align="center" width="16%">
  <img src="assets/pic/notify-error.png" width="52" alt="异常通知徽章" /><br />
  <sub>异常告警</sub>
</td>
<td align="center" width="18%">
  <img src="assets/pic/notify-truncated.png" width="52" alt="续写提示徽章" /><br />
  <sub>输出截断</sub>
</td>
</tr>
</table>

- **触感与声效一致性**：契合朵朵琪无指仙人掌毛绒设定，采用 `1x`/`@2x` 高分屏无指小球手抓握光标（悬停微张 → 按住合拢挤紧）；轻点触发柔和绒球轻啵木琴双音（`assets/sound/click-duck.wav`，可开关）。
- **轻量桌面工具集**：右键菜单一键直达实时天气查询（自动 IP 定位或指定城市）、桌面待办事项管理（支持定时语音提醒）、多宠独立配置与全动作点播；Web 端（DSH 浮层）同时保留兼容性互动玩法「投喂小茶点」（`src/client/baifan/*`）。

---

## 多模态 AI 与全链路语音交互

独立桌面模式下，右键朵朵琪 → **「打开朵朵琪设置」**（或 `Cmd + 左键`）即可进入本地回环提供的**二级可折叠设置中心**：

- **对话**：内置独立聊天面板，支持多轮上下文、历史消息滚动浏览、不截断长草稿输入与配图展示。
- **桌宠设置**：`宠物与外观` · `行为与物理` · `语音与快捷键` · `记忆与联动` · `更新与高级`。
- **AI 服务商**：`对话模型连接` · `语音识别（ASR）` · `语音合成（TTS）`。

### AI 与语音协议兼容矩阵

| 能力域                 | 内置预设与支持协议                                                                                                                                                                   | 核心特性与约束                                                                                                                                                                                              |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **大语言模型（LLM）**  | `DeepSeek 官方`、`opencode Go`、`commandcode`、自定义 OpenAI 兼容 (`/chat/completions`)、Anthropic 兼容 (`/v1/messages`)                                                             | 各服务商密钥与模型独立存储不互盖；支持远程拉取模型列表；DeepSeek 官方支持一键开启**对话联网搜索**与账户余额查询；支持本地 `chatMemoryRounds` 与可选 `PowerContext` 记忆后端                                 |
| **多模态识图与长对话** | OpenAI / Anthropic 多模态视觉消息透传                                                                                                                                                | 支持 PNG / JPEG / WebP / GIF，**单张上限 5 MiB**；支持直接拖拽图片到朵朵琪身上、悬停 `S` 截图或对话窗选图；纯文本模型自动给出中文切换提示；气泡长文本自适应折行不溢出                                       |
| **语音合成（TTS）**    | **微软 Edge TTS**（免费内置 7 组多语种音色）、**DeepSeek TTS**、**小米 MiMo TTS**（官方 / Token Plan）、标准 OpenAI `/v1/audio/speech`（兼容本机 Kokoro / GPT-SoVITS / Fish Speech） | Edge 默认 `zh-CN-XiaoyiNeural`（晓伊，含 `zh-TW-HsiaoChenNeural`、`en-US-AnaNeural` 等）；MiMo 支持 7 组预设音色、自定义风格指令及上传 **3–10 秒干声 WAV/MP3** 自动切换 `mimo-v2.5-tts-voiceclone` 音色克隆 |
| **语音识别（ASR）**    | **小米 MiMo**（`mimo-v2.5-asr`，Chat Audio）、**硅基流动**（`SenseVoiceSmall`）、**OpenAI**（`whisper-1`）、**Groq**（`whisper-large-v3-turbo`）、自定义 / 本机 Whisper              | 内置真实中文探针音频 `assets/sound/asr-probe.wav`（「你好朵朵琪」）一键验通；独立 ASR 地址严格隔离对话密钥防止跨站泄漏                                                                                      |

### 精细化五路语音播报与免弹窗语音输入

- **五路独立播报开关**：
  1. `voiceEnabled` — 对话回复自动朗读
  2. `voiceManualWhisperEnabled` — 右键/命令触发的手动碎碎念朗读
  3. `voiceWhisperEnabled` — 定时主动碎碎念朗读
  4. `voiceTodoEnabled` — 待办事项到点提醒朗读
  5. `voiceNotifyEnabled` — 编程工作状态关键节点播报
- **双模式全局快捷键语音输入（默认 `Alt+Space`，可改绑）**：
  - **模式 A（端侧能量 VAD 自动直发，默认）**：任意工作窗口按下即说话，静音停顿 `voiceSilenceMs`（默认 `1200ms`）后自动停录并发送，全程不弹窗不抢当前窗口焦点。
  - **模式 B（手动起止）**：再按一次快捷键结束发送；两种模式在录音中按 `Esc` 均可随时取消。另支持悬停桌宠按住 `M` 键说话。

---

## AI 编程陪伴联动

朵朵琪默认开启「工作状态联动」（可在单宠卡片中开关），通过**零侵入只读日志尾随**与**标准化本地 Hook** 将 AI 编程工具的实时执行节奏具象化到桌面。

### 1. 免配置双源只读监听

| 监听源          | 追踪目录 / 环境变量                                                                  | 安全约束                                          |
| --------------- | ------------------------------------------------------------------------------------ | ------------------------------------------------- |
| **Codex**       | `CODEX_HOME/sessions`、`~/.codex/sessions/`、`DSH_PET_CODEX_SESSIONS_DIRS`           | 纯只读追踪，不改动 `~/.codex/config.toml`         |
| **Antigravity** | `~/.gemini/antigravity/brain/**/transcript.jsonl`（`antigravityWatchEnabled: true`） | 与 Codex 监听并行互不冲突，绝不读取密钥或回写日志 |

### 2. 六态工作动画与交互映射

| 状态码     | 语义阶段            | 专属工作动画（素材就绪自动启用） | 内置回落动作     | 终态 / 反馈说明                |
| ---------- | ------------------- | -------------------------------- | ---------------- | ------------------------------ |
| `thinking` | 推理分析 / 规划方案 | `工作-歪头思考`                  | `歪头眨眼发呆`   | 联动期间自动暂停自主漫游       |
| `working`  | 编辑代码 / 执行命令 | `工作-狂敲键盘`                  | `哒哒敲小键盘`   | 同步展示当前任务简报气泡       |
| `result`   | 工具返回 / 汇总核对 | `工作-整理花瓣便签`              | `照镜整理小雏菊` | 呈现阶段性成果整理状态         |
| `waiting`  | 等待审批 / 用户决策 | `工作-捂手等确认`                | `点击-热情招手`  | 可选触发语音提醒，避免漏审批   |
| `success`  | 任务完成 / 验收通过 | `工作-撒花庆祝`                  | `点击-开心蹦跳`  | 终态演出完毕自动恢复待机与漫游 |
| `error`    | 命令报错 / 异常中断 | `工作-抱心安抚`                  | `点击-抱心贴贴`  | 温和安抚情绪并提示异常节点     |

### 3. 通用外部 Hook 接入

独立应用启动后会自动将本机回环端口与进程能力令牌写入 `~/.dokie-pet/dokie-pet/standalone-runtime.json`。任意自定义 Agent 或 CI 脚本均可直接调用 [`scripts/agent-hook.mjs`](./scripts/agent-hook.mjs)，或使用一键安装脚本 `node scripts/install-codex-hook.mjs` / `node scripts/install-antigravity-hook.mjs`：

```bash
node scripts/agent-hook.mjs thinking "大耳朵竖起来，正在认真想办法…"
node scripts/agent-hook.mjs working "穿好小红鞋哒哒赶工中～"
node scripts/agent-hook.mjs waiting "停下来捂手等你确认呀～"
node scripts/agent-hook.mjs success "全部搞定！原地蹦个高庆祝！"
node scripts/agent-hook.mjs clear
```

---

## 系统架构、增量热更新与安全边界

### 总体运行架构

```mermaid
flowchart LR
  subgraph Bootstrap["不可变引导层"]
    Boot["lib/app.js｜启动校验与自动回滚"]
  end

  subgraph Core["可热更核心层（支持 .mpack 覆写）"]
    Host["lib/app-core.js｜本地回环 HTTP / OpenAPI 3.1"]
    Config["配置与资产引擎｜config.jsonc + 125 WebM + 24 节气历法"]
    Watch["编程只读监听与 Hook｜Codex / Antigravity / agent-hook"]
  end

  subgraph UI["展示与交互终端"]
    Electron["Electron 43.3.0 透明桌面助手｜物理子步 / 跨DPI漫游 / 托盘自启"]
    Settings["本地二级设置中心｜严格 CSP（无内联脚本）"]
    Web["DSH Cordis 浏览器插件端｜可选跨端同步"]
  end

  subgraph LocalData["本机持久化目录 ~/.dokie-pet/dokie-pet/"]
    Store["配置、分槽密钥、对话记忆与附件缓存"]
    Overlay["hot-update/versions/{version}｜Ed25519 验签覆写层"]
  end

  Boot --> Host
  Overlay -.优先加载.-> Boot
  Host --> Config
  Watch --> Host
  Host <--> Electron
  Host <--> Settings
  Host <--> Web
  Host <--> Store
```

### 应用内增量热更新机制

- **双段启动与覆写优先**：不可变单文件引导层 `lib/app.js` 与核心包 `lib/app-core.js` 解耦；资源读取优先命中热更覆写层并透明回落安装包内置文件。
- **按组增量与离线验签**：发版产物拆分为代码包与资源分组包（`dokie-code-*.mpack` / `dokie-pack-*.mpack`，纯代码与 UI 升级仅约 **2 MB**）；客户端使用内置 `Ed25519` 公钥校验 `hot-manifest.json.sig`，校验不通过直接中止安装。
- **高可用自动回滚**：新热更版本若连续启动异常或未能健康就绪，引导层自动回滚至上一可用版本；手动覆盖安装新版安装包后自动清理过时覆写层；若涉及 Electron 主版本等底座变更，则引导前往全量包更新。
- **周期与镜像策略**：支持 `1 / 3 / 6 / 12 / 24` 小时检查周期及自定义 HTTPS 镜像前缀，镜像校验失败或不可达时自动回退 GitHub 直连。

### 隐私与数据安全设计

- **100% 本地落盘**：所有配置、对话上下文、附件图片与 API 密钥均仅保存在当前机器 `~/.dokie-pet/dokie-pet/`，不经过任何第三方中转服务器。
- **凭据最小权限隔离**：对话、DeepSeek 语音、独立 ASR 与独立 TTS 密钥按服务商分槽保存；一旦填写独立 ASR/TTS 地址，系统强制禁止跨站借用对话 API Key，防止密钥意外外泄。
- **本地控制面防护**：设置页启用严格 CSP（`style-src 'self'`，无内联脚本与内联样式）；外部 Hook 请求须凭进程运行时能力令牌访问本地回环端口。

---

## 安装指南与交互速查

> 完整版本演进见 [CHANGELOG.md](./CHANGELOG.md)。请前往 [**GitHub Releases**](https://github.com/tzwdj01/dokie-desktop-pet/releases/latest) 获取对应平台的最新版安装包。

### macOS（Apple Silicon `arm64` / Intel `x64`）

1. 按芯片架构下载 `DokiePet-mac-arm64.dmg`（M1–M4）或 `DokiePet-mac-x64.dmg`（Intel），亦提供免挂载 `.zip` 包。
2. 双击 `.dmg` 并将 **DokiePet** 拖入 **Applications（应用程序）** 目录。
3. 本项目为个人开源软件，未购置 Apple 商业公证证书；首次打开若提示「无法验证开发者」或「已损坏」：
   - **推荐（终端一条命令解除隔离属性）**：
     ```bash
     xattr -cr /Applications/DokiePet.app
     ```
   - **图形界面方式**：在「应用程序」中对 **DokiePet** 按住 `Control` + 单击 → **打开** → **仍要打开**。
4. 启动后朵朵琪默认落位于桌面右下角，顶部菜单栏同步常驻自适应托盘图标。

### Windows（`x64` 安装向导 / 绿色免安装）

1. 下载 `DokiePet-win-x64.exe` 安装向导（自动创建桌面与开始菜单快捷方式「朵朵琪桌宠」，支持控制面板标准卸载），或下载 `DokiePet-win-x64.zip` 解压即运行。
2. 因未购置商业 EV 代码签名证书，首次运行若弹出 Windows Defender SmartScreen 提示，点击 **「更多信息」→「仍要运行」** 即可。

### 交互与快捷键速查表

| 作用域       | 操作 / 快捷键               | 功能说明                                                                      |
| ------------ | --------------------------- | ----------------------------------------------------------------------------- |
| **全局**     | `Alt + Space`（可改绑）     | 任意窗口呼出全局语音输入（模式 A 端侧 VAD 自动发送 / 模式 B 再按发送）        |
| **悬停桌宠** | 按住 `M` 键                 | 按住说话，松手结束录音并转写（开启 `voiceAutoSend` 时自动发送）               |
| **悬停桌宠** | `L` 键                      | 打开与朵朵琪的对话窗口（支持多模态发图、语音输入与长消息滚动浏览）            |
| **悬停桌宠** | `S` 键                      | 快捷截屏并直接附加到对话窗供视觉模型分析                                      |
| **悬停桌宠** | `D` 键                      | 打开/收起桌面待办事项清单                                                     |
| **悬停桌宠** | `Z` 键                      | 切换三段式睡觉（趴睡 / 抱心仰睡）与唤醒                                       |
| **悬停桌宠** | `1` / `2` / `3` / `4`       | 快速切换宠物显示位置：`1` 仅网页 · `2` 仅桌面 · `3` 两者 · `4` 隐藏           |
| **状态退出** | `Esc` 键                    | 停止全动作演示模式（Showcase）并恢复常态，或取消当前全局语音录音              |
| **鼠标交互** | 左键轻点 / 拖拽抛掷         | 轻点触发随机互动与轻啵音效；拎起触发 `悬空晃红鞋`，甩出带飞行倾角与撞墙反应   |
| **鼠标交互** | 拖放图片至桌宠身上          | 直接打开对话窗并将该图片（≤ 5 MiB）挂载为待发视觉附件                         |
| **菜单入口** | `Cmd + 左键` 或 右键 / 托盘 | 打开本地设置中心、一键「演示全部动作」、点播 125 支动作、查天气、勾选开机自启 |

---

## 本地开发与资产管线

### 环境要求与目录结构

- **Node.js**：`>= 22.12.0`（推荐使用 Node.js `24`）
- **Electron 桌面底座**：由 `scripts/ensure-electron.mjs` 自动拉取并缓存至 `~/.dokie-pet/electron`（当前锁定 `43.3.0`，支持通过 `DSH_PET_ELECTRON_MIRROR` / `DOKIE_HOME` 覆写）。

```text
dokie-desktop-pet/
├── assets/                   # 125 支 VP9 透明动画、20 张表情包、字体、光标、音效与 config.jsonc
├── runtime/electron-helper/  # Electron 桌面渲染进程、跨 DPI 几何适配、托盘与物理交互驱动
├── src/
│   ├── app/                  # 不可变引导层 (bootstrap.ts) 与核心入口 (main.ts)
│   ├── host/                 # 宿主路由、配置校验、动作包/天文节气、热更新、语音与编程监听
│   ├── client/               # DSH 浏览器端浮层、设置卡片与多语种文案
│   ├── shared/               # 跨端共享物理引擎、漫游规划、全动作演示状态机与对话组件
│   └── standalone/           # 独立模式本地回环服务、多模态附件与二级设置中心
├── scripts/                  # 构建、全量门禁、本地热更新覆写、Hook 安装与动画抠像管线
└── openapi.yaml              # 宿主 HTTP API 契约定义（OpenAPI 3.1.0）
```

### 常用开发与验证命令

```bash
git clone https://github.com/tzwdj01/dokie-desktop-pet.git
cd dokie-desktop-pet
npm ci

# 构建与启动
npm run build                 # 构建宿主/客户端/独立应用、shared-core 与类型声明
npm run start:app             # 启动本地独立桌面应用预览

# 质量门禁（发版前均须 0 错误通过）
npm run typecheck             # 主源码与测试严格 TypeScript 校验
npm run lint                  # 全仓 ESLint 规范检查（要求 0 warning）
npm run check:runtime         # runtime/electron-helper 独立运行环境规范检查
npm run check:cycles          # 模块运行时循环依赖扫描
npm run check:openapi         # OpenAPI 3.1 路由与 Schema 契约一致性校验
npm test                      # 全量单元测试（含 125 支素材与展示模式对齐校验）
npm run test:ui               # 脚本与桌面核心集成测试（热更新 / Hook / 物理广播）
npm run prepack               # 一键执行构建、静态检查、素材健康检查与契约门禁

# 本地免重装热更新预览 & 安装包构建
npm run hot-update:apply      # 将当前构建与素材写入本机热更覆写层（重启应用即生效）
npm run hot-update:status     # 查看本机热更新覆写状态与活跃版本
npm run hot-update:clear      # 清理本机热更覆写层并回退安装包内置版本
npm run dist:mac              # macOS 本地打包 arm64 DMG / ZIP
npm run dist:win              # Windows 本地打包 x64 NSIS EXE / ZIP
```

### 透明 VP9 动画资产生产管线

如需扩充新动作，可将 `#1A6BFF` 宝蓝幕原始生成视频放入 `dokie-flow-kit/` 并运行 [`scripts/dokie-webm-pipeline.py`](./scripts/dokie-webm-pipeline.py)，自动完成蓝幕抠像、边缘去溢色（Despill）、鞋底基准锚点对齐（`FEET_Y=330`）及 `640×360 @ 24fps VP9 + Alpha` 透明通道质检入库，再同步登记至 `assets/config.jsonc`。

---

## 开源协议与版权说明

- **软件开源协议**：本项目源代码采用 [MIT License](./LICENSE) 开源；核心桌面运行时、跨端同步与编程联动基础设施致谢上游项目 [`tzwdj01/mifan-desktop-pet`](https://github.com/tzwdj01/mifan-desktop-pet) 与 [`PC2005-cloud/dsh-pet`](https://github.com/PC2005-cloud/dsh-pet)。
- **原型 IP 版权声明**：角色「朵朵琪（Dokie）」原型归属 **SUNNYMORE** 品牌所有。本项目仅作为个人爱好者致敬实体公仔的非商用开源软件，严禁任何形式的商业售卖与盈利行为；正版实体周边请认准官方渠道购买（[京东正版链接](https://item.jd.com/10218341260624.html)）。如版权方认为存在任何侵权事宜，请联系仓库维护者，我们将在第一时间配合下架处理。
