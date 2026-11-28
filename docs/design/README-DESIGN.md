# README Design System · 视觉档案馆

> 不是 SaaS 落地页，是一本可以翻的档案馆目录。  
> 设计路径：`ui-design` 的 **Path C（自有品牌资产）** + **Editorial** 原型的结构语言。品牌色不借用外部系统。

## 1. 设计意图

- **一个主张**：把「像什么」变成「凭什么」。
- **一个主角**：`plate-01-what-is.png`，一张图讲清 203 → 80 → 172 的证据链。
- **一种语气**：纸、墨、金、朱印；细线、宽留白、衬线标题、等宽标签。
- **一条纪律**：不发明渐变、发光、玻璃拟态；不用 emoji 当图标；一屏只有一个焦点。

## 2. Tokens

| Token | Value | 用途 |
|---|---|---|
| `--paper` | `#EFE6D4` | 主画布、图版纸底 |
| `--paper-2` | `#F5EEDF` | 卡片、提示词纸片 |
| `--ink` | `#17120D` | 正文、标题、边界 |
| `--ink-soft` | `#3C3022` | 次级正文 |
| `--gold` | `#A98551` | 细线、边框、大号装饰 |
| `--gold-ink` | `#7A5A2E` | 小号图注、编号（对比度 ≥ 4.5:1） |
| `--cinnabar` | `#9C3325` | 印章、风险状态、唯一强调色 |
| `--muted` | `#6E604D` | 元信息 |

字体：

- 中文标题：**Songti SC Light**（书卷气、不现代过度）
- 英文标题 / 数字：**Didot / Bodoni 72**（高对比衬线，数字用 Bodoni Bold）
- 标签 / 数据：**Menlo**（等宽，小号，宽字距）
- 正文由 GitHub 渲染，使用系统无衬线；不在正文里伪造字体

间距：8pt 基线。图版外边距 40–80px；图版之间 48–96px。

## 3. 图版规格（Plate）

每张信息图统一为 **1600px 宽**，GitHub 以 100% 显示：

- 纸底 + 1px 金色内框（距边 42px）
- 左上：`AN EVIDENCE-FIRST ART ARCHIVE` + 编号
- 右上：`R8 / 2026`
- 主标题：Songti 90 / 行高 1.0
- 图注：Menlo 10–12，`--gold-ink` 或 muted
- 作品图：24px 米色卡纸 + 1px 深色内框 + 柔和投影（不加圆角）
- 印章：朱砂方块 + 反白「証」，旋转 -3°
- 不用卡片阴影堆叠；不用彩色渐变

现有图版：

| 文件 | 说明 |
|---|---|
| `docs/media/films/plate-01-what-is.png` | 一张图讲清：203 refs → 80 L3 → 172 prompts |
| `docs/media/films/evidence-bar.png` | 80 / 203 证据条 |
| `docs/media/films/stats.png` | 203 / 196 / 80 / 10 数字条 |
| `docs/media/styles/*.jpg` | 10 张 640×800 风格卡（图 + 链接在下方） |

## 4. README 版式

- 首屏：一张 `plate-01-what-is.png`，不加三列卡片。
- 每个章节：`<sub>0X / ENGLISH · 中文</sub>` + 一个中文标题 + 一段主张。
- 三条片不作为「入口」并列；分别插在 `它是什么`、`证据`、`十种语言` 三节，作为图 01/02/03。
- GIF 宽 78%，接近原生 600–640px，不放大；图注用 Menlo，链接完整片。
- 数据用图版，不堆表格；长表放 `<details>`。
- 十种语言用 2 列图卡：图在上，标题/链接/一句话在下；不做“图一张、链接另起一表”。
- 结尾恢复 `视觉生态矩阵`，再落 Star。

## 5. GitHub 限制

GitHub README 会清洗：

- 自定义 CSS / `style` / 字体；
- `<video>` 标签；
- `<a name>` 会被重写为 `user-content-*`。

因此（README 无按钮、无输入框、无异步列表，UI 状态门不适用）：

- 字体与版式由 **PNG 图版**承载；
- 影片用 **GIF 自动播放** + MP4 链接；
- 锚点链接使用 `#user-content-*`。

## 6. 验收

- [x] 首屏是一张「讲清楚是什么」的图，不是三列入口
- [x] 三条片分别穿插在对应章节，图文相邻
- [x] 旧 60 秒静态片与旧 preview GIF 全部移出 README
- [x] 结尾恢复视觉生态矩阵 8 个链接
- [x] DeepSeek Harness 在标题、正文、章节、topics 中出现
- [x] 图版颜色全部来自 tokens；无渐变 / 发光 / 圆角卡片
- [x] 中文标题 Songti、数字 Bodoni、标签 Menlo
- [x] 375px 由 GitHub 原生响应式承担；两列表格在窄屏可横向滚动（GitHub 原生行为）
- [x] README 没有按钮/输入框，故 5 态与 error 态不适用；没有用占位文案

## 7. 预览

![README preview](readme-preview.jpg)

## 8. 复现

图版生成脚本在仓库外的工作区 `films/design/hero_what.py`；  
GIF 由三条成片以 640px / 10fps / 48 色生成；  
所有成片源文件在 `docs/media/films/`。
