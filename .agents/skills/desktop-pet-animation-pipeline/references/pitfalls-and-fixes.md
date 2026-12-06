# 桌面宠物动画制作与发版避坑指南（实战复盘）

本文档汇总多个批次（Batch 0–5、全动作演示、二十四节气、无指光标与多次发布）踩过的真实坑与根治方案，按「症状 → 根因 → 解决铁律」整理，供后续新增角色、动作包或重构管线直接复用。

---

## 一、角色一致性 & 关键帧绘制坑

### 1. Veo 视频中段突然“长出一张笑嘴”

- **症状**：静态关键帧原本完全无嘴，但 Veo 生成到第 3–6 秒时，黄圆鼻下方突然出现弧形黑线/微笑嘴/张嘴。
- **根因**：视频提示词中使用了 `happy`、`joyful`、`delighted`、`cheerful`、`excited`、`smiling`、`proudly` 等情绪词或 `eating`、`drinking`、`chewing` 等进食动词；或者杯口/食物/吸管贴近脸部下半区，诱发模型补全“嘴部表情”。
- **解决铁律**：
  1. 提示词**严禁出现任何情绪形容词与吃喝动词**，全篇只描述纯物理肢体运动（如 `swaying torso side to side`、`blinking glossy black bean eyes`）。
  2. 每条提示词强制附带固定无嘴约束：
     `Strictly keep smooth uninterrupted mossy-green wool fur under the yellow round button nose with ZERO mouth, ZERO smile line, ZERO lips, ZERO open mouth, ZERO teeth.`
  3. 道具（抹茶拿铁、酸梅汤吸管、月饼、汤圆、曲奇）放在**胸前位置（`at chest height`）**，明确写 `well below face` / `without covering the face`。
  4. 首轮出片后若偶发长嘴（如 `08_节日-中秋赏月` 初版），重刷时额外加 `ZERO curved line under nose, flat uninterrupted fur from nose to chin, facing strictly straight forward`。

### 2. 道具透视错位、乱长手指或配件穿帮

- **症状**：
  - 看笔记本屏幕时屏幕背对着角色或朝向错乱（实测 `04_打工-戴圆框镜看屏` 初版过抽象）。
  - 做笔记本子看到封面页而非背面；刷手机摸鱼手机比例像大平板且握姿怪；伸懒腰或捂脸误长五指；咖啡冒出过浓黑烟/白烟且杯子不像星巴克白杯绿标；莫名多出双大耳。
- **解决铁律**：
  1. 关键帧描述必须写死**相对镜头视角与遮挡关系**：
     - 面对面用电脑：`facing the screen away from camera, only silver MacBook back lid with apple-style emblem visible to viewer`。
     - 记笔记：`holding a small pocket notebook angled so viewer sees its back cover while nodding`。
     - 单手玩手机：`tiny phone held sideways beside hip, screen tilted showing faint colorful video glow`。
  2. 明确写死 **无指圆绒手**（`short stubby rounded fingerless wool-felt paws, no fingers`）与固定双耳比例，绝不省略角色头身特征。
  3. 每批生成 `1280×720` 关键帧后先生成 **3×4 或 4×3 拼图网格** 逐格视觉审核，确认无误再上传 Flow，不在 Flow 里带病出片。

### 3. 半透明浅色特效被当成背景扣穿或带蓝边

- **症状**：白色水蒸气、雨滴、雪花、发光灯笼、奶油泡芙与宝蓝 `#1A6BFF` 混合后变成灰紫噪点，或抠图后道具内部穿洞。
- **解决铁律**：关键帧与 Veo 提示词要求所有氛围粒子均为 **实色不透明（`solid opaque warm-cream / ivory / golden felt`）**，避免半透明羽化羽边；同时保证背景纯平 `#1A6BFF` 无阴影、无渐变、Locked static tripod camera。

---

## 二、Google Flow（Veo）浏览器自动化坑

### 4. `flow.google.com` 拦截自动上传（`NAVIGATION_NEEDS_PERMISSION`）

- **症状**：浏览器子代理调用 `setInputFiles` / `fileChooser.setFiles` 被宿主直接拦截：`File upload is blocked on protected authentication pages`。
- **根因**：浏览器安全沙盒将 `*.google.com` 归为受保护认证域，禁止脚本注入本地文件。
- **解决铁律**：
  - 不做任何绕过尝试。
  - 由子代理完成建项目、改名、锁定设置（**视频 · 帧 · 16:9 · Veo 3.1 - Fast · 720p · 8 秒 · x1**）并点开「向项目添加资源」上传弹窗；请用户直接在浏览器面板拖入文件，完成后回复「传完」再继续排队。

### 5. 一次多选上传静默丢图

- **症状**：用户一次性拖入或选择 `12` 张甚至 `24` 张关键帧时，Flow 界面不报错但媒体库实际仅入库 8 张（实测漏掉 `05`–`08`）。
- **解决铁律**：
  1. 告知用户按 **每批 6–8 张** 分批上传（如 24 张分 3 批：`01–08`、`09–16`、`17–24`），并明确排除 `00_*` 参考图。
  2. 子代理在排队生成第一支之前，**必须先滚动并搜索核对媒体库里 `01`~`NN` 数量与编号 100% 齐全**；缺号立刻停下补传。

### 6. 浏览器子代理上下文压缩导致“丢失后半段提示词”

- **症状**：一次性发给浏览器子代理 12+ 条长英文提示词后，子代理跑了 30–40 步浏览器操作触发自身上下文压缩，把之前消息的后几条截断，只能暂停询问。
- **解决铁律**：
  - 单轮只委托 **6–12 支** 提示词，大批量拆成波次发送（如 Wave 1 春夏 12 支、Wave 2 秋冬 12 支）。
  - 明令子代理：**遇到压缩截断立刻暂停索取逐字原文，严禁凭印象改写提示词**。

### 7. 上一支 `开始` 帧残留导致首尾帧错配变形（`14 -> 15` 事故）

- **症状**：三列质检图中发现第 `15_节气-白露接晶莹露` 的 `start` 帧是第 14 支的荷花灯、`mid`/`end` 却是绿叶露珠，整支变成奇怪变形动画。
- **根因**：Flow 在连续提交首尾帧任务时，若只点换了结束帧槽位或切换未清空旧槽位，`开始` 槽位可能残留上一支图片。
- **解决铁律**：子代理每次配置新一支前，**必须显式清空 `开始` 与 `结束` 两格缩略图，分别重新绑定目标图并二次核对两格预览一致**后再点生成；同时绝不能只看首帧或尾帧单图质检，必须看 `start + mid + end`。

### 8. Flow 并发队列与瞬时报错

- **症状**：同时连点超过 5–6 个生成会排队失败或触发报错。
- **解决铁律**：固定 **4 支一波** 排队，等空出槽位再排下一波；单支瞬时失败可原地重试 1 次（如 Clip 21 重试后正常）；遇登录失效、人机验证或点数耗尽立刻停止上报。

---

## 三、抠像、对齐与 WebM 转码坑

### 9. 边界连通抠像漏掉封闭宝蓝三角区域

- **症状**：使用边界 BFS（`chroma_key_strict_royal`）虽然保住了白色雪人/茶碗/蒸汽不穿洞，但脚与落叶之间（`03_四季-秋天踩落叶`）、手臂与拐杖糖弯内（`09_节日-圣诞红帽`）的**封闭 `#1A6BFF` 区域**不会被边界洪水填充扫到，留下刺眼纯蓝块。
- **解决铁律**：在 `chroma_key_strict_royal` 中并入高饱和严格封闭判定：
  ```python
  enclosed_blue = (blue_excess > 48.0) & (dist_key < 85.0) & (R < 80.0) & (B > G * 1.40)
  exterior = (bg_cand & ext_full) | enclosed_blue
  ```
  该阈值仅命中高纯度 `#1A6BFF` 宝蓝死角，完全不误伤白雪、陶瓷、奶油蒸汽或灰银金属。

### 10. `realign=True` 导致趴睡/坐姿跳位或大特效缩小身体

- **症状**：
  - 趴着或坐着的动作（吹风扇摊平、钻被窝、打滚、围炉煮茶、仰睡）被按脚底 `FEET_Y=330` 强行缩放对齐后，人物忽大忽小或浮空跳变。
  - 外围特效飞到四角（如 `12_节日-跨年放烟花` 初版）导致全片包围盒拉大，本体被缩成小豆丁。
- **解决铁律**：
  - 趴卧/坐姿与广域粒子动作改为 `realign=False`（直接按 `1280×720 → 640×360` 等比保持原构图与体量）。
  - Flow 提示词约束特效范围：`compact felt starbursts stay strictly inside middle frame beside creature (never expanding to frame edges)`。

### 11. Windows 多进程转码耗时误判卡死 & 体积超限

- **症状**：12 支 190 帧 `1280×720` 视频用 4 进程逐帧 Python 抠像 + VP9 双遍编码约需 **15–20 分钟**，前 3 分钟磁盘上看不到 `.webm` 容易误以为卡死。
- **解决铁律**：
  - 大批量拆成 `12 支/批`（`p5-ss`、`p5-aw`），命令 `NotificationTimeoutSeconds` 设为 `900`–`1200` 秒，与 Flow 下一波并行跑。
  - 需要确认进度时看 `CPU` 与进程日志，不要误杀工作进程。
  - 超 `1.2 MB` 自动降档 `crf in (30, 34, 36)`，并用 `python scripts/dokie-webm-pipeline.py --verify-only` 强制校验全部 `.webm` 的 `corner_alpha=0` 与流格式。

---

## 四、代码集成、历法、光标与工具链坑

### 12. TypeScript `class` 字段初始化器触发打包预检报错

- **症状**：`scripts/prepack-check.js` 报错发现未声明的 `@oxc-project/runtime` helper。
- **根因**：Rolldown/tsdown 在编译含类字段初始化器的 `class` 时会注入 runtime helper。
- **解决铁律**：宿主与共享模块尽量写纯函数 / 接口字面量，**严禁在 `.ts` 中使用 `class` 字段初始化器**，每次改动必跑 `node scripts/prepack-check.js`。

### 13. 二十四节气历法偏移 & 不得破坏既有日期测试

- **症状**：
  - 常见简易 `sTermInfo` 常数表在跨零点边缘年份会差 1 天（例如 2026 雨水实际交节在 2 月 18 日 23:51 北京时间）。
  - 既有 `src/host/time-context.test.ts` 将 `2026-06-05`（恰逢芒种）钉死为“无节日从句”，`src/host/action-packs.test.ts` 将 `2026-12-21`、`2027-01-05` 钉死为 `matchFestivalWindow(...) === null`。
- **解决铁律**：
  1. 使用 Jean Meeus《Astronomical Algorithms》Ch. 25 太阳视黄经 + ΔT（北京时间 UTC+8）牛顿迭代求解，1900–2100 年精确到日且零外部依赖。
  2. 将节气窗口探测放在独立的 `solarTermAt` / `matchSolarTermWindow` 中，并在 `isActionPackActive`（仅当 `packId === 'festival' && enabled === 'auto'`）串联 `matchFestivalWindow(now) ?? matchSolarTermWindow(now, 1)`，**不改动 `matchFestivalWindow` 与 `timeContextOf` 原有输出**，既有单测零回归。

### 14. 配置、磁盘 `.webm` 与设置页测试回归陷阱

- **症状**：
  - 新增 `.webm` 未同步进 `assets/config.jsonc` 或名字差一字，会在演示模式漏播或引起孤儿文件。
  - `src/client/pet/card/entry.ts` 中 `useEffect` 直接读取 getter 属性易触发 `react-hooks/exhaustive-deps` lint 警告（CI/预检 0 警告要求下必挂）。
- **解决铁律**：
  1. 用全量盘点单测（如 `src/shared/showcase.test.ts`）强制断言开启全部 `actionPacks` 后 `collectShowcaseAnimations(...) === readdirSync('assets/webm')`。
  2. `useEffect` 外先收束稳定 `ref` 再进入副作用。
  3. 跑单测时以 `npm.cmd test` + 针对性 `node --test scripts/tests/apply-local-hot-update.test.mjs scripts/tests/agent-hook.test.mjs` 为准（上游 `test:ui` 中 `settings.test.mjs` 若缺导出属既有问题，勿误混报）。

### 15. 自定义抓握光标与人设矛盾 / 在同色身上隐身 / 糊成马赛克

- **症状**：
  - 原 `cursor-grab.png` 是五指绿手，但朵朵琪是没有手指的仙人掌小球手。
  - 普通绿底小图标直接悬停在朵朵琪绿绒毛身上会完全融色；只有 `32×32` 1x 图在高分屏发糊；只画细黄受力线在浅白桌面上看不清。
- **解决铁律**：
  1. **16× 超采样渲染**（`512×512 → 64×64 @2x` 与 `32×32 1x`），严格保持两只圆润无指毛绒小球手（`grab` 微张 ↔ `grabbing` 合拢挤紧 + 中心压痕）。
  2. **暖奶油白贴纸描边 + 柔阴影**防止在宠物本体或深浅桌面上融色；受力弧线采用「白色外衬 + 深琥珀勾边 + 金黄内核」，确保黑白底都清晰。
  3. 制作阶段先输出「1x/2x × 浅底/深底/真实毛绒底」实景对比预览图给用户拍板后再替换，并用渐进 `image-set(1x, 2x)` 同步更新桌面端（`runtime/electron-helper/renderer.js`）与 Web 端（`src/client/pet/css.ts`）。

### 16. Windows PowerShell 与安全发版边界

- **PowerShell 坑**：调 npm/npx 务必写 **`npm.cmd` / `npx.cmd`**；命令分隔用 **`;`**（不可用 bash `&&`）；`Select-String` 正则用单引号包裹避免双引号转义丢失。
- **热更新与密钥铁律**：
  - 预览新版绝不直接改 `C:\Program Files\DokiePet\`，统一走 `npm.cmd run hot-update:apply -- --no-build` 写覆写层。
  - 绝不读取、打印或提交 Ed25519 私钥（`~/.dokie-pet/.../ed25519-private.pem`）。
  - 发版前同步更新 `package.json`、`package-lock.json`、`CHANGELOG.md`、`README.md`，并用 `node scripts/extract-release-notes.mjs --tag vX.Y.Z` 校验 Release 正文提取正确后，再推送分支与 tag 触发 `.github/workflows/release.yml`。
