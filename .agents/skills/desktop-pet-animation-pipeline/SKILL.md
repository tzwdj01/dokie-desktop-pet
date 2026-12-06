---
name: desktop-pet-animation-pipeline
description: >-
  End-to-end production workflow and battle-tested pitfall checklist for creating,
  animating, chroma-keying, QA-verifying, integrating, and releasing desktop pet
  VP9+Alpha animations, custom HiDPI cursors, calendar action packs, and local/CI
  hot-updates (Google Flow Veo + Python chroma-key pipeline + Electron/Web pet runtime).
  Use when generating new desktop pet animation batches, fixing chroma-key or Veo
  generation artifacts, redrawing HiDPI pet cursors, or cutting a desktop pet release.
---

# Desktop Pet Animation & Release Pipeline

面向桌面宠物（如 `dokie-desktop-pet`）从「关键帧绘制 → Google Flow 首尾帧视频生成 → 宝蓝抠像与 VP9+Alpha 转码 → 视觉质检 → 代码/动作包/光标集成 → 本地热更新试玩 → GitHub Release 发版」的端到端实战手册。

> 完整踩坑清单与精确排障参数见：[pitfalls-and-fixes.md](./references/pitfalls-and-fixes.md)。开始批量生产、抠像调参或发版前**务必先对照阅读**，避免重踩同类坑。

---

## 六阶段标准流水线

### 阶段一：角色设定锁定 & 关键帧标准化

1. **三零铁律（Zero-Mouth / Identity / Background）**：
   - 保持角色核心特征严格一致（如无嘴毛绒脸、左大右小圆耳+左耳粉雏菊、大红绒鞋、**无指小球手**），严禁误长手指或多余嘴巴。
   - **背景锁定**：纯平、均匀、无阴影、无渐变的 `#1A6BFF` 宝蓝色；静态三脚架正面/微三四视角；画幅 `1280×720` PNG。
   - **特效实体化**：雪花、热气、水滴、云朵、烟花必须实色不透明，远离鼻下与脸部。
2. **先拼图再进 Flow**：将每批规范化的 `01_...png`~`NN_...png` 输出 `N×M` 审查拼图，确认比例、道具朝向（电脑看背壳、本子看背面、手机贴身侧）、无多余手指后再上传 Flow。

### 阶段二：Google Flow（Veo First-Last Frame）批量生成

1. **浏览器协作分工（避开受保护域上传限制）**：
   - `*.google.com` 会拦截自动化 `setInputFiles`（`NAVIGATION_NEEDS_PERMISSION`）。
   - 由浏览器子代理建项目并锁定参数 **`视频 · 帧（首尾帧） · 16:9 · Veo 3.1 - Fast · 720p · 8 秒 · x1`** 后打开「向项目添加资源」弹窗；由用户按 **每批 6–8 张** 手动拖入上传（排除 `00_*` 参考图）。
2. **核对 & 防错配规程**：
   - 入库后先逐编号核对齐全，缺图立刻补传再排队。
   - 每波仅发送 **6–12 支** 逐字完整提示词，并排 **4 支**并发；**每次排队前显式清空并确认 `开始` 与 `结束` 两格缩略图均为同一张图**，防止残留上一支首帧造成变形事故。
   - 提示词严禁情绪词（`happy`、`smiling` 等）与进食动词；遇登录墙 / CAPTCHA / 额度耗尽立即停机上报。

### 阶段三：宝蓝抠像 & VP9+Alpha 并行转码

1. 使用仓库转码核心 `scripts/dokie-webm-pipeline.py` 并结合批处理并发脚本（`ProcessPoolExecutor`）：
   - 含白雪、奶油、瓷碗、热气、玻璃、银色机身等浅亮道具的批次统一启用 **边界连通严格宝蓝抠像 + 封闭宝蓝 pocket 联合清理**（`strict_royal` + 严格高饱和 `enclosed_blue`）。
   - **对齐开关策略**：站立移动动作 `realign=True`（脚底锚定 `FEET_Y=330`）；趴卧/坐姿动作（钻被窝、吹风扇摊平、打滚、围炉煮茶、仰睡）及粒子外扩会拉小本体的动作设为 `realign=False`。
   - 超大文件（> 1.2 MB）按 CRF `(30, 34, 36)` 阶梯降码；透明边 `alpha <= 8` 硬归零并清零全透像素 RGB。
2. 大批量（如 24 支）拆两波：`p5-ss` 在后台转码时，浏览器子代理并行生成 `p5-aw`。

### 阶段四：三帧棋盘格质检 & 定向重刷闭环

1. **必须看首 / 中 / 末三帧**：每支动画必须渲染 `(start, mid, end)` 3 列透明棋盘格质检图并目检，单靠静态首帧看不出中段长嘴和首帧错配。
2. **分级修复**：
   - 仅出现封闭宝蓝残留 / 比例偏小 → 调 `enclosed_blue` 或 `realign=False` 本地重编 `--force --only <关键词>`（无需重刷 Flow）。
   - 出现中段长嘴、侧转走形、粒子飞边或首尾帧错配 → 在原 Flow 项目仅重刷故障条目（追加 `facing strictly straight forward` / `ZERO curved line under nose` / `compact particles strictly inside middle frame`），下载覆盖原 `.mp4` 后单独重编并复检。

### 阶段五：代码 / 历法动作包 / HiDPI 光标集成

1. **TS 源码红线**：零 `class` 字段初始化器（防触发 `@oxc-project/runtime` helper 导致打包预检报错）。
2. **动作包与全动作演示一致性**：新增动作写入 `assets/config.jsonc` 后，依托 `showcase.test.ts` 等全量盘点测试断言「开启全部动作包 = 磁盘 `assets/webm/*.webm` 100% 对齐，零孤儿、零拼写错误」。
3. **日历联动不破旧契约**：新增二十四节气等时间窗时，将新规则合入动作包判定 `isActionPackActive`，保持既有 `matchFestivalWindow` / `timeContextOf` 单测断言不变。
4. **高分屏主题光标**：禁用与角色矛盾的五指人手；采用 16× 超采样（`512×512 → 64×64 @2x + 32×32 1x`）+ 暖奶油白防融色贴纸外描边；桌面端与 Web 端同步用 `cursor: url(...) 16 16, grab; cursor: image-set(... 1x, ...@2x 2x) 16 16, grab;`。

### 阶段六：全量验收、本地热更新 & 发版清单

按顺序在 PowerShell 执行（命令间用 `;`，Node 脚本用 `npm.cmd` / `npx.cmd`）：

```powershell
python scripts/dokie-webm-pipeline.py --verify-only
npx.cmd prettier --check .
npm.cmd run build; if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
npm.cmd run typecheck; if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
npm.cmd run lint; if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
npm.cmd run check:runtime; npm.cmd run check:cycles; node scripts/prepack-check.js; npm.cmd run check:openapi
npm.cmd test
node --test scripts/tests/apply-local-hot-update.test.mjs scripts/tests/agent-hook.test.mjs
```

试玩验收：

```powershell
npm.cmd run hot-update:apply -- --no-build; npm.cmd run hot-update:status
```

正式发版（同步 `package.json`、`package-lock.json`、`CHANGELOG.md`、`README.md` 后）：

```powershell
node scripts/extract-release-notes.mjs --tag vX.Y.Z
git status -s
git add -A; git commit -m "release: vX.Y.Z (...)"
git tag -a vX.Y.Z -m "Release vX.Y.Z"
git push origin main; git push origin vX.Y.Z
```

- 绝不读取或打印 Ed25519 私钥，绝不直接手动修改已安装客户端目录。
