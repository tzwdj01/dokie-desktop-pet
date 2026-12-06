<div align="center">

<img src="assets/logo.png" width="112" height="112" alt="朵朵琪桌宠图标" />

# 朵朵琪桌宠 · Dokie Desktop Pet

**原型致敬 SUNNYMORE 旗下毛绒玩具 IP「朵朵琪（Dokie）」的非商用开源桌面宠物 —— 抹茶绿绒团子别着粉红小雏菊、穿着大红绒鞋、怀抱粉红爱心，陪你写代码与放松摸鱼。**

[![Release](https://img.shields.io/github/v/release/tzwdj01/dokie-desktop-pet?color=5e7a26&label=Release)](https://github.com/tzwdj01/dokie-desktop-pet/releases/latest)
![macOS](https://img.shields.io/badge/macOS-arm64%20%7C%20x64-111111?logo=apple&logoColor=white)
![Windows](https://img.shields.io/badge/Windows-x64%20NSIS%20%7C%20ZIP-0078D4?logo=windows&logoColor=white)
[![License: MIT](https://img.shields.io/badge/License-MIT-798021.svg)](./LICENSE)
[![Based on dsh-pet](https://img.shields.io/badge/Based%20on-dsh--pet-6e7781)](https://github.com/PC2005-cloud/dsh-pet)
[![Support Original](https://img.shields.io/badge/支持正版-SUNNYMORE%20朵朵琪-e86f7c)](https://item.jd.com/10218341260624.html)

[⬇️ 下载最新版安装包（macOS / Windows）](https://github.com/tzwdj01/dokie-desktop-pet/releases/latest) · [💝 创作初衷与支持正版](#-创作初衷与支持正版) · [🎭 125 支动作精选预览](#-动态效果精选预览) · [🖼️ 20 张表情包图鉴](#-20-张朵朵琪专属表情包图鉴) · [🎙️ AI 与语音克隆](#-能听能说的独立-ai发图与语音克隆) · [💻 AI 编程陪伴联动](#-ai-编程陪伴联动codex--antigravity--通用-hook) · [🛠️ 本地开发](#️-本地开发与构建)

</div>

> **💝 原型 IP 引用、非商用与版权声明**：本项目的桌宠角色形象引用自治愈系潮流毛绒玩具品牌 **SUNNYMORE** 旗下的原创玩具 IP **「朵朵琪（Dokie）」**。作者本人因为购买了正版实体玩具后特别喜欢，才出于热爱制作了这款桌面宠物供日常陪伴；**本项目完全开源且不用于任何商业用途，原始角色与品牌知识产权均归原版权方 SUNNYMORE 所有。如有任何侵权或不妥之处，请通过 GitHub Issues 或仓库联系信息告知，本人将在收到通知后第一时间配合下架或删除相关内容。** 如果你也喜欢这只软萌治愈的小精灵，欢迎支持官方正版实体公仔 👉 [**前往京东正版购买页面**](https://item.jd.com/10218341260624.html)。
>
> **开源致谢与代码声明**：本项目的核心桌面运行时、跨端同步、配置体系、增量热更新与独立 AI/语音框架致谢上游开源项目 [`tzwdj01/mifan-desktop-pet`](https://github.com/tzwdj01/mifan-desktop-pet) 与 [`PC2005-cloud/dsh-pet`](https://github.com/PC2005-cloud/dsh-pet)（MIT）。仓库内代码基于 MIT 协议开源；围绕「朵朵琪（Dokie）」绘制与制作的 **125 支透明 VP9 动画、20 张无嘴毛绒表情包、奶油抹茶 × 雏菊粉主题 UI、无指毛绒小球手光标、通知徽章、多语种音色清单、轻啵点击音效、中文语音探针与 `dokie-flow-kit/` 动画工作流** 均为致敬实体公仔而制作的非商用二创陪伴素材。

---

## 💝 创作初衷与支持正版

这款桌宠诞生的原因很简单：**自己买了 SUNNYMORE 家的正版「朵朵琪（Dokie）」实体毛绒公仔之后实在太喜欢了！** 抱着它软乎乎的手感和那股安安静静的治愈气场，总觉得桌面角落也该住着一只会眨眼、会抱爱心、会陪人熬夜赶代码的它——于是便基于自己之前的开源桌宠架构，花时间逐帧打磨出这版电子桌宠。

- **关于角色与原版玩具**：**朵朵琪（Dokie）** 是治愈系潮流毛绒品牌 **SUNNYMORE** 旗下的原创 IP 角色（品牌代表性的仙人掌 / 植物精灵治愈系列，常推出经典绿、翡翠绿与碎花裙等款式）。不同于大众印象里“带刺又高冷”的仙人掌，官方把它塑造成一位软萌治愈的“植物小甜妹”——外表独立坚强，触感却极其细腻柔软，主打给予日常“安全拥抱”与好心情的温柔陪伴。
- **非商用承诺**：本项目仅作为个人爱好者向的开源同人/致敬桌面软件使用，**绝不用于任何商业售卖或盈利行为**；如官方或权利方认为本项目或素材存在侵权，随时联系我即可立即删除。
- **喜欢这只小精灵，欢迎把实体朵朵琪抱回家**：
  - 🛒 **京东官方/正版购买链接**：https://item.jd.com/10218341260624.html

---

## 🌼 认识桌面上的「朵朵琪（Dokie）」

<table>
<tr>
<td width="280" align="center">
  <img src="assets/main-character.png" width="240" alt="朵朵琪标准立绘" />
  <br />
  <sub><b>朵朵琪（Dokie）</b> · SUNNYMORE 旗下玩具 IP 致敬重绘</sub>
</td>
<td>

- **原型与外观特征**：致敬 **SUNNYMORE 朵朵琪（Dokie）** 仙人掌小精灵设定，重绘为住在电脑桌面上的抹茶苔藓绿毛绒小团子——左大右小不对称圆耳，左侧大耳别着一朵粉瓣黄心五瓣小雏菊；黑豆高光圆眼、亮黄小圆鼻、**极简无嘴毛绒设计**，穿着大红绒面小红鞋，怀里常抱着一颗毛绒粉红爱心。
- **核心性格与陪伴语气**：软萌元气（热情招手、蹦跳欢呼、红鞋哒哒跑、才艺演出）+ 轻度害羞与小认真（被夸或被戳小黄鼻会捂手害羞）+ 治愈陪伴（疲惫、卡壳或熬夜时抱粉红爱心温柔打气，闲聊与碎碎念控制在 20 字以内短促自然，不说教不嘲讽）。
- **声音与音色克隆**：内置微软 Edge 免费多语种音色 7 组（默认 `edge/zh-CN-XiaoyiNeural` 晓伊 · 活泼，含台湾女声与英文软萌音色），并支持接入 **小米 MiMo TTS**（风格指令 + 3–10 秒 WAV/MP3 本地参考音频音色克隆），设置页可一键试听。
- **自由字体与主题界面**：桌面设置页采用奶油抹茶 × 雏菊粉主题，内置「软糖体」等 **7 种字体预设**（见 `src/shared/fonts.ts`），支持切换字号与「跟随宠物缩放」。
- **物理手感与跨屏漫游**：支持拖拽拎起（`悬空晃红鞋`）、多子步 Q 弹抛掷回弹、**飞行速度倾斜与撞击反应动画**（`被吓一跳蹦起` / `情绪-震惊石化`），支持全局开关 **「悬浮显示名字」**；默认开启 **多显示器跨屏自主漫游**（支持 L 型不等高多屏顺滑规划、跨 DPI 屏缝防抖、单趟步态锁定与 3 档步伐节奏，工作状态联动时自动暂停并在任务完成后继续漫游）。
- **经典睡梦台词**：
  - _「呼呼……小红鞋先脱好，朵朵琪眯一会儿哒～」_
  - _「唔……别戳小黄鼻头嘛，再让我睡五秒钟……」_
  - _「揉揉眼睛整理好小花，朵朵琪满电复活啦！」_

</td>
</tr>
</table>

---

## 🎬 动态效果精选预览

> 以下为 `assets/webm/` 内置 **125 支**透明 `24fps` `VP9 + Alpha` 动画的实录精选（实际运行时无底色，完全透明悬浮贴合你的桌面壁纸与窗口）：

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
<summary><b>展开查看内置全量 125 支透明 VP9 动作清单（与 <code>assets/config.jsonc</code> 与 <code>assets/webm/</code> 完全同步）</b></summary>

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
| **扩展包 · 元气打工**           |  6   | `打工-戴圆框镜看屏`、`打工-开会点脑袋`、`打工-下班伸懒腰`、`打工-摸鱼被抓慌张`、`打工-端抹茶拿铁续命`、`打工-红鞋冲刺打卡`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| **扩展包 · 情绪**               |  6   | `情绪-委屈捂脸`、`情绪-得意翘红鞋`、`情绪-抱臂背过身`、`情绪-抱心撒娇晃`、`情绪-星星眼崇拜`、`情绪-震惊石化`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| **扩展包 · 四季**               |  6   | `四季-春天追蝴蝶`、`四季-夏天吹风扇摊平`、`四季-秋天踩落叶`、`四季-冬天钻被窝`、`四季-春日晒太阳打滚`、`四季-冬日捧热茶暖手`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| **扩展包 · 节日（含 24 节气）** |  30  | 节日（6）：`节日-过年讨红包`、`节日-中秋赏月`、`节日-圣诞红帽`、`节日-万圣南瓜灯`、`节日-堆雪人玩雪`、`节日-跨年放烟花`；二十四节气（24）：`节气-立春举迎春枝`、`节气-雨水撑油纸伞`、`节气-惊蛰探头听雷`、`节气-春分立彩蛋`、`节气-清明捧青团`、`节气-谷雨采新茶`、`节气-立夏挂彩蛋袋`、`节气-小满捧麦穗`、`节气-芒种戴小斗笠`、`节气-夏至抱冰西瓜`、`节气-小暑荷叶遮阳`、`节气-大暑抱酸梅汤`、`节气-立秋捧大秋桃`、`节气-处暑放荷花灯`、`节气-白露接晶莹露`、`节气-秋分摇桂花枝`、`节气-寒露捧小菊花`、`节气-霜降捧糖炒栗`、`节气-立冬端热饺子`、`节气-小雪伸手接雪`、`节气-大雪滚大雪球`、`节气-冬至端热汤圆`、`节气-小寒捧烤红薯`、`节气-大寒围炉煮茶` |

</details>

### 🎭 全动作演示模式（Showcase）与可开关动作包

- **右键一键「演示全部动作」（v1.3.6）**：右键朵朵琪即可在 **`动作 ▸`** 正下方点击 **`演示全部动作（N 支）`**，按逻辑分组自动去重依次轮播全部可用动作；演示期间顶部气泡实时显示当前分组、动作名与总进度，并可随时点击 **上一支 / 暂停继续 / 下一支 / 停止**，播完自动收尾回到待机或工作状态联动。
- **配置式 `actionPacks`（v1.3.7 全量就绪）**：`assets/config.jsonc` 内置 **四季（6）**、**元气打工（6）**、**情绪（6）** 与 **节日（30 = 6 个节日 + 24 个农历节气）** 4 大扩展动作包（可在设置页「扩展动作包与时节联动」卡片中自由切换开启 / 关闭，缺素材时静默跳过）；其中 **节日** 动作包在 `auto` 模式下依托内置 1900–2100 年二十四节气天文历法计算，自动在五大主要节日前后 3 天与农历二十四节气前后 1 天激活。
- **动画抠像管线（Google Flow + `scripts/dokie-webm-pipeline.py`）**：将宝蓝幕 `#1A6BFF` 原始视频放入 `dokie-flow-kit/`，运行 `python scripts/dokie-webm-pipeline.py` 即可自动完成蓝幕抠像、边缘去溢色（Despill）、鞋底锚点对齐（`FEET_Y=330`）与 `640×360 24fps VP9 + Alpha` 质检入库。

---

## 🖼️ 20 张朵朵琪专属表情包图鉴

开启 AI 对话配图或碎碎念配图后，朵朵琪会根据聊天语境自动挑选贴合心情的表情包发在气泡与对话窗中（严格遵循极简**无嘴毛绒**设定，可在右键菜单「配图」中自由开关单张表情或点选发送）：

<table>
<tr>
<td align="center" width="25%">
  <img src="assets/memes/%E6%8B%9B%E6%89%8B%E5%85%83%E6%B0%94.png" width="120" alt="招手元气" /><br />
  <b>招手元气</b><br /><sub>打招呼 / 欢迎上线</sub>
</td>
<td align="center" width="25%">
  <img src="assets/memes/%E6%8D%82%E6%89%8B%E6%9C%9F%E5%BE%85.png" width="120" alt="捂手期待" /><br />
  <b>捂手期待</b><br /><sub>害羞被夸 / 乖巧期待</sub>
</td>
<td align="center" width="25%">
  <img src="assets/memes/%E5%BC%80%E5%BF%83%E8%B9%A6%E5%93%92.png" width="120" alt="开心蹦哒" /><br />
  <b>开心蹦哒</b><br /><sub>大功告成 / 庆祝收工</sub>
</td>
<td align="center" width="25%">
  <img src="assets/memes/%E6%8A%B1%E5%BF%83%E8%B4%B4%E8%B4%B4.png" width="120" alt="抱心贴贴" /><br />
  <b>抱心贴贴</b><br /><sub>温柔安慰 / 比心打气</sub>
</td>
</tr>
<tr>
<td align="center" width="25%">
  <img src="assets/memes/%E5%9B%B0%E6%88%90%E5%9B%A2%E5%AD%90.png" width="120" alt="困成团子" /><br />
  <b>困成团子</b><br /><sub>犯困熬夜 / 精力见底</sub>
</td>
<td align="center" width="25%">
  <img src="assets/memes/%E5%90%93%E5%88%B0%E8%B9%A6%E8%B5%B7.png" width="120" alt="吓到蹦起" /><br />
  <b>吓到蹦起</b><br /><sub>突发反转 / 出 Bug 慌张</sub>
</td>
<td align="center" width="25%">
  <img src="assets/memes/%E7%82%AB%E5%B0%8F%E8%8C%B6%E7%82%B9.png" width="120" alt="炫小茶点" /><br />
  <b>炫小茶点</b><br /><sub>下午茶 / 抹茶布丁治愈</sub>
</td>
<td align="center" width="25%">
  <img src="assets/memes/%E8%B1%86%E8%B1%86%E7%9C%BC%E6%94%BE%E7%A9%BA.png" width="120" alt="豆豆眼放空" /><br />
  <b>豆豆眼放空</b><br /><sub>无语 / 冷笑话轻微吐槽</sub>
</td>
</tr>
<tr>
<td align="center" width="25%">
  <img src="assets/memes/%E6%8D%82%E8%80%B3%E6%8A%A4%E8%8A%B1.png" width="120" alt="捂耳护花" /><br />
  <b>捂耳护花</b><br /><sub>无害小脾气 / 轻轻抗议</sub>
</td>
<td align="center" width="25%">
  <img src="assets/memes/%E8%BD%AF%E7%BB%B5%E7%BB%B5%E7%98%AB%E5%B9%B3.png" width="120" alt="软绵绵瘫平" /><br />
  <b>软绵绵瘫平</b><br /><sub>累瘫摸鱼 / 拒绝硬扛</sub>
</td>
<td align="center" width="25%">
  <img src="assets/memes/%E6%8A%B1%E5%BF%83%E5%85%85%E7%94%B5%E4%B8%AD.png" width="120" alt="抱心充电中" /><br />
  <b>抱心充电中</b><br /><sub>休眠回血 / 暂停营业</sub>
</td>
<td align="center" width="25%">
  <img src="assets/memes/%E6%AD%AA%E5%A4%B4%E8%AE%A4%E7%9C%9F%E7%9B%AF.png" width="120" alt="歪头认真盯" /><br />
  <b>歪头认真盯</b><br /><sub>围观进度 / 陪学写代码</sub>
</td>
</tr>
<tr>
<td align="center" width="25%">
  <img src="assets/memes/%E7%8B%82%E6%95%B2%E4%BB%A3%E7%A0%81.png" width="120" alt="狂敲代码" /><br />
  <b>狂敲代码</b><br /><sub>赶工肝进度 / 修 Bug</sub>
</td>
<td align="center" width="25%">
  <img src="assets/memes/%E7%86%AC%E5%A4%9C%E5%86%92%E6%98%9F.png" width="120" alt="熬夜冒星" /><br />
  <b>熬夜冒星</b><br /><sub>加班眼花 / 提醒早点睡</sub>
</td>
<td align="center" width="25%">
  <img src="assets/memes/%E5%A4%A7%E6%8B%87%E6%8C%87%E7%82%B9%E8%B5%9E.png" width="120" alt="大拇指点赞" /><br />
  <b>大拇指点赞</b><br /><sub>夸奖赞同 / 干得漂亮</sub>
</td>
<td align="center" width="25%">
  <img src="assets/memes/%E7%AB%AF%E8%8C%B6%E5%90%83%E7%93%9C.png" width="120" alt="端茶吃瓜" /><br />
  <b>端茶吃瓜</b><br /><sub>围观热闹 / 好奇打听</sub>
</td>
</tr>
<tr>
<td align="center" width="25%">
  <img src="assets/memes/%E6%92%92%E8%8A%B1%E6%94%B6%E5%B7%A5.png" width="120" alt="撒花收工" /><br />
  <b>撒花收工</b><br /><sub>下班收工 / 任务完成</sub>
</td>
<td align="center" width="25%">
  <img src="assets/memes/%E9%97%AE%E5%8F%B7%E6%AD%AA%E5%A4%B4.png" width="120" alt="问号歪头" /><br />
  <b>问号歪头</b><br /><sub>疑惑反问 / 求解释</sub>
</td>
<td align="center" width="25%">
  <img src="assets/memes/%E6%89%98%E8%84%B8%E5%8F%91%E5%91%86.png" width="120" alt="托脸发呆" /><br />
  <b>托脸发呆</b><br /><sub>走神放空 / 静静陪伴</sub>
</td>
<td align="center" width="25%">
  <img src="assets/memes/%E6%8A%B1%E7%B4%A7%E6%9A%96%E8%8C%B6.png" width="120" alt="抱紧暖茶" /><br />
  <b>抱紧暖茶</b><br /><sub>天冷暖身 / 喝口热水休息</sub>
</td>
</tr>
</table>

---

## 🧸 交互细节与专属视觉图标

<table>
<tr>
<td align="center" width="16%">
  <img src="assets/pic/cursor-grab@2x.png" width="44" alt="悬停小球手光标" /><img src="assets/pic/cursor-grabbing@2x.png" width="44" alt="夹紧小球手光标" /><br />
  <sub>无指小球手抓握光标</sub>
</td>
<td align="center" width="16%">
  <img src="assets/pic/notify-done.png" width="56" alt="完成通知徽章" /><br />
  <sub>任务完成通知</sub>
</td>
<td align="center" width="16%">
  <img src="assets/pic/notify-approval.png" width="56" alt="审批确认徽章" /><br />
  <sub>等待确认提醒</sub>
</td>
<td align="center" width="16%">
  <img src="assets/pic/notify-question.png" width="56" alt="问号通知徽章" /><br />
  <sub>提问交互提醒</sub>
</td>
<td align="center" width="16%">
  <img src="assets/pic/notify-error.png" width="56" alt="异常通知徽章" /><br />
  <sub>异常报错提醒</sub>
</td>
<td align="center" width="20%">
  <img src="assets/pic/notify-truncated.png" width="56" alt="续写提示徽章" /><br />
  <sub>输出截断提示</sub>
</td>
</tr>
</table>

- **专属听觉与抓握手感**：轻点朵朵琪伴随柔和绒球轻啵木琴双音（`assets/sound/click-duck.wav`）；鼠标移入即切换为无指毛绒小球手抓握光标（悬停微张、按住合拢挤紧，支持 `1x` / `@2x` 高分屏清晰显示）；支持左键拎起并按松手速度抛出弹跳。
- **右键直达日常工具**：随时 **点播 125 支动作** / **一键演示全部动作**、**查询实时天气**（自动 IP 定位或指定城市）、**管理桌面待办事项**（带到点语音播报）、**发送表情配图或碎碎念**、**哄睡两套三段式睡姿**，以及独立应用下退出与多宠管理。

> Web 端（DSH 浮层）同时保留兼容性互动玩法 **「投喂小茶点」**（`src/client/baifan/*`，配置 `animations.baifan` 后生效，使用花蜜布丁杯与雏菊小曲奇及 7 组朵朵琪暖萌台词；独立 Electron 桌面端默认不挂载该 Web 浮层）。

---

## 🎙️ 能听能说的独立 AI、发图与语音克隆

在桌面右键朵朵琪（或 `Cmd + 左键` / 右键 → **「打开朵朵琪设置」**）即可打开全新 **二级可折叠侧边栏** 奶油抹茶本地设置页（所有配置与 API 密钥仅保存在本机 `~/.dokie-pet/dokie-pet/`，不经过任何第三方中转）：

- **对话模型与多模态发图**：原生支持 **OpenAI 兼容**、**Anthropic 兼容**、**DeepSeek 官方**（支持勾选「开启对话联网搜索」实时查天气与资料）、**opencode Go** 与 **commandcode**。内置 `src/standalone/attachments.ts` 本地图片附件支持（PNG / JPEG / WebP / GIF，单张上限 **5 MiB**）与可滚动不截断长文本对话窗，可直接在对话中发图给视觉模型识别。
- **语音合成（TTS）与小米 MiMo 音色克隆**：
  - 内置免费微软 **Edge 多语种音色**（`zh-CN-XiaoyiNeural` 晓伊、`zh-CN-XiaoxiaoNeural`、`zh-TW-HsiaoChenNeural`、`en-US-AnaNeural`、`en-US-JennyNeural` 等 7 组），也支持接入 **DeepSeek TTS**、标准 OpenAI `/v1/audio/speech` 及 **小米 MiMo TTS**（`mimo-v2.5-tts` 预置音色、风格指令及上传 3–10 秒干净干声自动切换 **`mimo-v2.5-tts-voiceclone`** 克隆声线）。
  - **独立五路播报开关**：对话回复朗读（`voiceEnabled`）、手动碎碎念朗读（`voiceManualWhisperEnabled`）、定时碎碎念朗读（`voiceWhisperEnabled`）、待办提醒朗读（`voiceTodoEnabled`）与工作状态通知播报（`voiceNotifyEnabled`）各自独立控制。
- **语音识别（ASR）与全局快捷键直发**：
  - 同时支持标准 `/v1/audio/transcriptions`（OpenAI / 硅基流动 / Groq / 本地 Whisper）与 `chat-audio`（小米 MiMo `mimo-v2.5-asr`），内置真实中文语音探针 `assets/sound/asr-probe.wav`（「你好朵朵琪」）一键连通测试。
  - **全局语音输入快捷键（默认 `Alt+Space`）**：无需打开或切出当前工作窗口，按下直接说话——支持 **模式 A（端侧能量 VAD 检测停顿自动发送）** 与 **模式 B（再按一次结束发送）**，录音期间按 `Esc` 可取消。

---

## 💻 AI 编程陪伴联动（Codex + Antigravity / 通用 Hook）

朵朵琪默认开启 **「工作状态联动」**（可在设置页单只宠物卡片中随时开关），内置免配置只读监听与通用 Hook 接入：

### 1. Codex & Antigravity 双监听（免配置开箱即用）

- **Codex 只读监听**：自动追踪 `CODEX_HOME/sessions`、`~/.codex/sessions/` 与 `DSH_PET_CODEX_SESSIONS_DIRS` 下的实时会话日志，完全不改动 `~/.codex/config.toml`，不受模型中转站切换影响。
- **Antigravity 只读监听（`antigravityWatchEnabled`，默认开启）**：自动只读尾随本机 `~/.gemini/antigravity/brain` 近期会话 `transcript.jsonl`，与 Codex 监听共存、互不冲突，绝不读取密钥或改写原始日志。
- 实时状态映射到朵朵琪 **6 档专属工作动画** 与气泡文案：
  - `thinking`（开始思考 / 推理）→ `工作-歪头思考`
  - `working`（执行命令 / 编辑文件 / 调用工具）→ `工作-狂敲键盘`
  - `result`（工具返回整理结果）→ `工作-整理花瓣便签`
  - `waiting`（等待审批 / 用户输入）→ `工作-捂手等确认`
  - `success`（任务顺利完成）→ `工作-撒花庆祝`（终态自动回空闲）
  - `error`（异常报错）→ `工作-抱心安抚`

### 2. 通用外部 Hook 脚本

应用启动后会自动导出本机端口与进程能力令牌到 `~/.dokie-pet/dokie-pet/standalone-runtime.json`，可通过 [`scripts/agent-hook.mjs`](./scripts/agent-hook.mjs) 或 `node scripts/install-codex-hook.mjs` / `node scripts/install-antigravity-hook.mjs` 接入任意自定义 Agent 工作流：

```bash
node scripts/agent-hook.mjs thinking "大耳朵竖起来，正在认真想办法…"
node scripts/agent-hook.mjs working "穿好小红鞋哒哒赶工中～"
node scripts/agent-hook.mjs success "全部搞定！原地蹦个高庆祝！"
node scripts/agent-hook.mjs clear
```

---

## 🔄 应用内增量热更新 & 桌面体验

- **Ed25519 离线验签增量热更新（v1.3.2 起支持）**：双段启动架构将不可变底座 `lib/app.js` 与核心包 `lib/app-core.js` 分离；发现新版后，桌面气泡或设置页「更新与高级」卡片可点击 **「一键热更新」**，按变动分组下载 `.mpack`（纯代码/UI 更新仅约 2 MB）并用客户端内置公钥校验 `hot-manifest.json.sig`，新版本连续启动失败时自动回滚上一可用版本。
- **下载加速镜像 & 检查周期**：支持在设置页配置更新检查周期（`1 / 3 / 6 / 12 / 24` 小时）及自定义 HTTPS 镜像前缀，镜像校验失败或不可达时自动回退 GitHub 直连。
- **macOS Dock、单色托盘与开机自启**：支持 `showDockIcon` 开关程序坞图标与顶部菜单栏应用菜单（含 `⌘Q` 退出），内置浅/深色自适应模板托盘图标（`trayTemplate.png` / `@2x`）；Windows 与 macOS 独立应用托盘均支持一键勾选 **「开机自启」**，并针对跨 DPI 缩放显示器接缝做了防抖适配。

---

## 📦 下载安装与使用指南

> 完整更新记录见 [CHANGELOG.md](./CHANGELOG.md)。前往 [**GitHub Releases 页面**](https://github.com/tzwdj01/dokie-desktop-pet/releases/latest) 下载对应系统的最新版安装包：

### macOS（Apple Silicon `arm64` / Intel `x64`）

1. M1 / M2 / M3 / M4 芯片下载 `DokiePet-mac-arm64.dmg`，Intel 芯片下载 `DokiePet-mac-x64.dmg`（亦提供 `.zip`）。
2. 双击 `.dmg`，将 **DokiePet** 拖入 **Applications（应用程序）** 文件夹。
3. 由于个人开源版未购买 Apple 商业公证证书，**首次打开**若系统提示「无法验证开发者」或「已损坏」：
   - **方法 A（终端一条命令永久解锁，推荐）**：
     ```bash
     xattr -cr /Applications/DokiePet.app
     ```
   - **方法 B**：在「应用程序」中对 **DokiePet** **按住 Control + 点击（右键）→ 打开 → 仍要打开**。
4. 启动后朵朵琪会出现在桌面右下角，**顶部菜单栏**会出现小精灵托盘图标，对朵朵琪**右键**或按 `Cmd + 左键` 即可打开「朵朵琪设置」。

### Windows（`x64` 安装向导 / 绿色免安装版）

1. 下载 `DokiePet-win-x64.exe` 安装向导（支持桌面与开始菜单快捷方式 **「朵朵琪桌宠」** 以及控制面板规范卸载），或下载 `DokiePet-win-x64.zip` 解压即用。
2. 因个人开源版本未购买商业代码签名证书，首次运行若弹出 Windows Defender SmartScreen「Windows 已保护你的电脑」，点击 **「更多信息」→「仍要运行」** 即可。

### 常用快捷键

| 操作 / 按键             | 说明                                                                          |
| ----------------------- | ----------------------------------------------------------------------------- |
| `Alt + Space`（可改绑） | 全局语音输入快捷键（任意界面按下直接对朵朵琪说话，停顿 VAD 自动发送）         |
| `Cmd + 左键` / 右键菜单 | 打开「朵朵琪设置」或触发 **「演示全部动作」** / 点播 125 支动作 / 表情 / 工具 |
| `L` 键                  | 打开与朵朵琪对话窗口（支持多模态发图、语音识别、文字、表情配图与动作联动）    |
| `D` 键                  | 打开桌面待办事项与定时语音提醒                                                |
| `Z` 键                  | 哄朵朵琪进入三段式睡觉（趴睡 / 抱心仰睡）或唤醒                               |
| 左键拖拽                | 拎起朵朵琪（触发 `悬空晃红鞋`），松手按速度产生 Q 弹抛掷与边缘回弹            |

---

## 🛠️ 本地开发与构建

> 环境要求：Node.js `>= 22.12.0`（推荐 Node 24）。

```bash
git clone https://github.com/tzwdj01/dokie-desktop-pet.git
cd dokie-desktop-pet
npm ci

npm run build               # 构建宿主/客户端/独立应用产物、shared-core 与类型声明
npm run typecheck           # 严格 TypeScript 类型检查（主源码 + 测试）
npm run lint                # ESLint 代码规范检查
npm test                    # 运行全量单元测试
npm run prepack             # 完整预检（含 OpenAPI 契约、循环依赖、打包资产对齐检查）

npm run hot-update:apply    # 将当前本地构建与素材写入热更覆写层（免重装预览）
npm run dist:mac            # 在 macOS 上本地打包 arm64 DMG 与 ZIP
npm run dist:win            # 打包 Windows NSIS EXE 与 ZIP
```

---

## 📄 开源协议与版权说明

- **软件代码开源协议**：本项目源代码基于 [MIT License](./LICENSE) 开源；核心架构、跨端同步与编程联动运行时致谢上游开源项目 [`tzwdj01/mifan-desktop-pet`](https://github.com/tzwdj01/mifan-desktop-pet) 与 [`PC2005-cloud/dsh-pet`](https://github.com/PC2005-cloud/dsh-pet)。
- **角色原型版权声明**：桌面宠物角色「朵朵琪（Dokie）」原型引用自 **SUNNYMORE** 品牌旗下毛绒玩具 IP。本项目系作者购买实体正版玩具后出于个人喜爱打造的**非商用**开源桌面伴侣，无任何商业用途；正版实体周边请通过官方渠道购买（[京东正版购买链接](https://item.jd.com/10218341260624.html)）。如版权方认为本项目存在侵权，请随时联系，我们将第一时间配合删除。
