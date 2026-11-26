---
type: 风格深度卡
id: desc.medieval-ink
name_zh: 中世纪墨线与版画（原“中世纪暗黑墨线”）
name_en: Medieval Ink and Print
style_type: composite_historical_entry
definition: "中世纪、晚期哥特及早期文艺复兴的线刻与墨线视觉入口：线条（木刻/铜版/手绘）承担结构、排线与灰度；暗黑只是部分样本效果，宗教怪诞是题材而非风格。基于 8 张核心 L3。"
evidence_level: E3
knowledge_status: image-verified
quality_grade: B
research_depth: L4_PARTIAL
s6_status: S6_SELF_REVIEW
generation_status: NOT_RUN
core_refs: ["ref.medieval.113302","ref.medieval.105001","ref.medieval.136129","ref.medieval.130334","ref.medieval.149086","ref.medieval.163801","ref.medieval.108386","ref.medieval.104613"]
updated: 2026-11-26
---

# 中世纪墨线与版画

> [!important] 名称修正
> 原“中世纪暗黑墨线”把**时期、媒介、黑白、宗教怪诞、暗黑效果**混成一个风格。
> 8 张核心中：7 张版画偏黑白，1 张手抄本明亮彩色；**“暗黑”不是必要条件**。
> 保留 ID，显示名改为“中世纪墨线与版画”。
> 8 张是**上位视觉知识入口**的研究样本，不代表单一同质风格已有 8 张代表图。
> 木刻线/铜版排线各 3 张，属初步多样本；手绘色木刻/手抄本墨线各 1 张，标 `SINGLE_SAMPLE_VARIANT`。
> 排线产生稳定或不稳定感是条件性观察；现代暗黑幻想保持 `COMPOSITE_DESIGNED`。

## 一、核心参考（8）

| ID | 媒介 | 子类型 | 观察 |
|---|---|---|---|
| 113302 | woodcut | woodcut_line | 四骑士，粗黑刻线/密集平行排线 |
| 105001 | engraving | engraving_hatch | 圣安东尼，极细交叉排线/灰阶 |
| 136129 | woodcut | woodcut_line | 七头兽，黑刻线/多层叙事 |
| 130334 | engraving | engraving_hatch | 米迦勒刺龙，细线/衣褶/鳞 |
| 149086 | blockbook woodcut+watercolor | blockbook_color | 手绘粉/绿，线较简，文字块 |
| 163801 | ink/tempera/gold on vellum | manuscript_ink | 时祷书边框/小圆图，明亮彩色 |
| 108386 | woodcut | woodcut_line | 钉十字架，粗刻线/密集排线 |
| 104613 | engraving | engraving_hatch | 客西马尼，细线/交叉排线 |

## 二、特征分级

### 当前 8 张共性（上位）
1. 线条是主要结构/灰度手段；
2. 轮廓+排线/交叉排线组织体积；
3. 底材（纸/羊皮纸）参与明度；
4. 宗教/怪诞题材可选，不是风格必要。

### 不成立/未确认
- “必须暗黑” → 错；163801 明亮彩色；
- “必须黑白” → 错；149086/163801 有彩色；
- “必须宗教/怪诞” → 错；题材不是风格；
- “密集排线=焦虑” → 错；这里排线主要造体积/灰度；
- “木刻=粗线/铜版=细线” → 粗分可，但不能凭外观断媒介；
- 具体版次/刻工/纸张 → UNKNOWN。

### 子类型（有证据）
- **木刻线**：113302/136129/108386；粗黑刻线、平行排线、硬边。
- **铜版排线**：105001/130334/104613；极细线、交叉排线、丰富灰阶。
- **手绘上色木刻/blockbook**：149086；线较简+粉/绿，文字块。
- **手抄本墨线**：163801；细墨线+金/彩，明亮装饰，不是暗黑。
- **现代暗黑幻想（设计）**：无历史核心；只能 `COMPOSITE_DESIGNED`。

## 三、四组近邻比较

### 1. 木刻 vs 铜版
- 木刻：粗黑刻线、硬边、平行排线、黑白对比强（113302/108386）。
- 铜版：细线、交叉排线、灰阶丰富、轮廓细（105001/130334）。
- 相似：线造体积；差异：线宽/密度/版痕。
- 不能凭图断媒介；以馆藏字段为准。

### 2. 手抄本 vs 晚期哥特版画
- 手抄本：细墨线+金/彩、边框/圆图、明亮（163801）。
- 版画：黑线/排线、纸本、黑白/手绘色（149086）。
- 相似：线+宗教题材；差异：装饰/媒介/色彩。

### 3. 历史怪诞 vs 现代暗黑幻想
- 历史：怪诞服务于宗教叙事/道德寓言（105001/136129）。
- 现代：暗黑幻想是设计类型，不是历史风格；无核心图。
- 不能把骷髅/恶魔直接当“中世纪风格”。

### 4. 中世纪墨线 vs 焦虑线描
- 中世纪：排线造体积/灰度，轮廓服务图像学；视觉重心稳定（113302/105001）。
- 焦虑线描：断裂/多重/角状造成形体/空间不稳定（`ref.anxious.127527` 等）。
- 密集排线不自动=焦虑；形体变形不自动=宗教怪诞。

## 四、纯风格提示词

**中文简洁**：`线刻/墨线图像：轮廓+平行/交叉排线，灰度由线密度形成，底材可见；题材不限，暗黑不是必要。`
**中文详细**：`以木刻/铜版/手绘墨线构成图像；粗黑刻线或极细交叉排线按形体组织；灰阶由线密度而非平滑渐变；轮廓清晰，局部黑白块；纸/羊皮纸底材参与明度；宗教/怪诞题材可选；不把暗黑当必要。`
**English concise**：`line-built print/ink image: contour + parallel/cross hatching; grey from line density; substrate visible; subject open; dark not required.`
**English detailed**：`woodcut/engraving/drawn ink image; thick cut line or fine cross-hatching organised by form; tonal steps built by line density, not smooth gradient; clear contour, local black/white masses; paper/vellum substrate participates; religious/grotesque subject optional; no necessary darkness.`

## 五、五类主体（S6）

- **人物**：`a traveller, cut contour, parallel hatching on cloak, paper ground`（有版画人物证据）
- **动物**：`an antelope, engraved contour, fine cross-hatching, no religious symbol`（`TRANSFER_DESIGN`；动物仅在怪诞组合中）
- **室内**：`narrow stone room, thick woodcut contour, parallel hatching, deep black corner`（部分迁移）
- **室外**：`complex architecture and wilderness, line hatching, layered depth`（有 104613/113302 证据）
- **道具**：`mechanical key, engraved contour, cross-hatching, no emblem`（`TRANSFER_DESIGN`）
- **非中世纪控制**：`modern subway station, woodcut line, parallel hatching, no saint/devil`（去题材测试）

## 六、S6 审计

| 项 | 人物 | 动物 | 室内 | 室外 | 道具 | 地铁 |
|---|---|---|---|---|---|---|
| 线/排线造形 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 灰度由线密度 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 底材可见 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 题材非必要 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 直接证据 | ✅ | ◐ | ◐ | ✅ | ◐ | — |

`S6_SELF_REVIEW`；动物/道具/地铁为迁移设计。

## 七、叙事应用（条件性）

| 叙事 | 线条策略 | 反效果 |
|---|---|---|
| 神话/寓言 | 多层叙事/象征尺度 | 全画面等密=读不清 |
| 荒诞戏剧 | 稳定刻线+怪诞形体 | 过暗=恐怖 |
| 身体陌生 | 轮廓/排线错位 | 无依据变形=怪诞 |
| 心理创伤象征 | 黑块/密集排线 | 直译=说教 |
| 怪诞生物 | 人兽混合/鳞羽排线 | 随机拼贴=无逻辑 |
| 宗教历史 | 图像学符号+线刻 | 符号堆砌=无叙事 |
| 实验动画 | 线密度变化 | 闪烁=噪声 |
| 黑白幻想 | 木刻/铜版语言 | 通用暗黑滤镜 |

不把暗黑=恐惧/邪恶。

## 八、动态设计（MOTION_DESIGNED）

- 黑白刻线逐渐生成形体；
- 排线密度随剧情变化；
- 轮廓稳定，内部线改变方向；
- 版画空间逐层展开；
- 怪诞形体通过轮廓重组转化；
- 静态版画构图在移动镜头中形成空间变化。
静态图不证明运动。

## 九、限制

`photoreal 3D, smooth digital gradient, airbrush, generic dark fantasy, religious symbol without source, “medieval” filter`

## 十、证据状态

- 8 核心 L3；7 版画 +1 手抄本；全部 CMA CC0；
- 暗黑仅 7/8；163801 明亮，打破“暗黑必要”；
- 题材/图像学与风格分开；
- S6 自审；S7 BLOCKED；S8 NOT_RUN。
