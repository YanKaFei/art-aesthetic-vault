---
type: 风格深度卡
id: desc.gouache-still
name_zh: 水粉与不透明色层（原“厚涂水粉静物”）
name_en: Gouache and Opaque Colour Layers
style_type: medium_layer_descriptive_entry
definition: "水粉/不透明水彩的视觉入口：不透明色层、覆盖、可见笔触与哑光表面；不等于实体厚涂，也不等于静物题材。基于 8 张核心 L3。"
evidence_level: E3
knowledge_status: image-verified
quality_grade: B
research_depth: L4_PARTIAL
s6_status: S6_SELF_REVIEW
generation_status: NOT_RUN
core_refs: ["ref.gouache.145195","ref.gouache.101498","ref.gouache.156571","ref.gouache.118157","ref.gouache.452866","ref.gouache.173962","ref.gouache.117901","ref.gouache.149397"]
updated: 2026-11-26
---

# 水粉与不透明色层

> [!important] 名称修正
> 原“厚涂水粉静物”把三件事混在一起：**水粉媒介、厚涂外观、静物题材**。
> 8 张核心中没有一张能证明实体颜料厚涂；静物也不是必要条件。
> 保留 ID，显示名改为“水粉与不透明色层”。实际颜料厚度标 **UNKNOWN**。

## 一、核心参考（8）

| ID | 主体 | 子类型 | 关键观察 |
|---|---|---|---|
| 145195 | 雅各之梦/天使/岩 | expressive_opaque | 不透明云/岩，宽笔触，戏剧光 |
| 101498 | 老市场/人群 | expressive_opaque | 宽笔触色块，白裙/棚布覆盖 |
| 156571 | 战神面具/符号 | graphic_flat_opaque | 红边框/黄面，平涂+粗线 |
| 118157 | 圣人/海浪 | expressive_opaque | 白浪不透明覆盖，蓝袍宽笔 |
| 452866 | 巴兰/驴/城 | fine_opaque | 细笔不透明，金箔，精细风景 |
| 173962 | 树/太阳/白光 | graphic_flat_opaque | 平涂/粗线/厚白射线 |
| 117901 | 冶炼厂/烟 | mixed_atmospheric | 烟不透明，天空水彩薄 |
| 149397 | 树林/草 | mixed_atmospheric | 枝细线，草不透明点画 |

## 二、逐图 L3

每张有 Reference + L3 Analysis + five-in-one Prompt。  
关键区分：**可见笔触/覆盖**是 OBSERVED；**实体厚度/颜料成分**是 UNKNOWN。

## 三、特征分级

### 当前 8 张共性
1. 不透明/半不透明色层可覆盖下层；
2. 笔触方向/长度可见；
3. 哑光表面常见，但不是绝对材料判定；不把哑光/光泽作为区分水粉/油画的唯一依据；
4. 色块边缘可硬可软；
5. 题材跨人物/风景/宗教/工业，**静物不是必要**。

### 不成立/未确认
- “厚涂”=可见笔触 → 错；可见笔触不等于实体厚度；
- “水粉=平涂” → 错；145195/101498 有宽笔触/覆盖；
- “水粉=静物” → 错；8 张仅部分有静物；
- “不透明=没有透明层” → 错；117901/149397 是水彩+水粉混合；
- “笔触越厚越水粉” → 错；156571/173962 平涂也有水粉；
- 实际颜料厚度/底材/品牌 → UNKNOWN。

### 子类型（有证据）
- **表现性不透明**：145195/101498/118157；宽笔触、覆盖、戏剧光。
- **平面图形水粉**：156571/173962；平涂/粗线/高对比，少体积。
- **精细不透明**：452866；细笔、金箔、复杂风景（`SINGLE_SAMPLE_VARIANT`）。
- **水彩+水粉混合**：117901/149397；薄天空+不透明烟/草。
- **厚涂外观（设计）**：无一张能证明实体厚涂；只能作为 DESIGNED 目标。

## 四、四组近邻比较

### 1. 水粉 vs 透明水彩
- 水彩：透明叠色、纸白、边缘水痕；见 [[desc.ink-line-watercolor]] / 131338。
- 水粉：不透明覆盖、笔触/色块、哑光；见 101498。
- 图像不能判断：颜料厚度、是否混合阿拉伯胶。

### 2. 水粉 vs 厚涂油画
- 油画：光泽、厚堆、笔触立体；见 `ref.baroque.135661`（Rubens）。
- 水粉：哑光、覆盖、少高光；见 101498。
- 不能把“厚涂外观”直接归为油画；实际厚度 UNKNOWN。

### 3. 水粉 vs 色粉纸齿
- 色粉：纸齿断续、粉层、软边；见 `ref.grain.95271`。
- 水粉：液体不透明覆盖、笔触连续/可干刷；见 145195。
- 相似：哑光/颗粒；差异：载体与覆盖方式。

### 4. 水粉 vs 平面数字插画
- 数字：均匀渐变/矢量边/无底材；见清线科幻封面（有限样本）。
- 水粉：笔触/覆盖/底材；见 156571/173962。
- 数字可模拟，但无材料证据；标 DESIGNED。

## 五、纯风格提示词

**中文简洁**：`不透明水粉/水彩：色层可覆盖，笔触方向可见，哑光表面；色块边缘可硬可软；不要求静物，也不声称实体厚涂。`
**中文详细**：`不透明或半不透明水粉色层覆盖下层；宽笔触/短笔触/干刷按形体组织；颜色以局部色块叠加，边缘可硬可软；表面哑光、少高光；可保留薄水彩天空/纸白；题材不限；不把可见笔触写成实体颜料厚度。`
**English concise**：`opaque gouache/watercolour: covering layers, visible brush direction, matte surface, hard/soft edges; no still-life requirement; no claim of physical impasto.`
**English detailed**：`opaque or semi-opaque water-based paint covering underlying layers; broad/short/dry brush marks organised by form; local colour blocks with hard/soft edges; matte surface, little gloss; thin watercolour sky/paper white may remain; subject open; visible brush ≠ physical impasto.`

## 六、五类主体（S6）

- **人物**：`market crowd, opaque broad brush, white dress/awning, matte surface`（101498）
- **动物**：`donkey in landscape, fine opaque gouache, gold accents`（452866）
- **室内**：`market stall interior, opaque colour blocks, hard/soft edges`（101498 部分）
- **室外**：`forest with thin branches, opaque grass dabs, watercolour sky`（149397）
- **道具**：`wooden crate, opaque gouache, broad brush, matte`（`TRANSFER_DESIGN`；无独立道具参考）

## 七、S6 审计

| 项 | 人物 | 动物 | 室内 | 室外 | 道具 |
|---|---|---|---|---|---|
| 不透明覆盖 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 可见笔触 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 哑光 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 静物非必要 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 直接证据 | ✅ | ✅ | ◐ | ✅ | ◐（迁移） |

`S6_SELF_REVIEW`；道具标迁移。

## 八、叙事与动态

条件性叙事：

- 童话/绘本：不透明色块+清晰形体；反效果=过厚变油画。
- 高饱和幻想：覆盖色+硬边；反效果=失去空气。
- 心理记忆：薄厚交替/覆盖旧层；反效果=脏。
- 手工动画：笔触方向稳定；反效果=闪烁。
- 舞台/商业：大色块+哑光；反效果=塑料。

动态（`MOTION_DESIGNED`）：色块稳定/笔触方向变；新层覆盖旧层；人物稳定/环境色块重组；稀疏→浓重覆盖；轮廓稳定/局部色层解构。静态图不证明运动。

## 九、跨风格选择

- 墨线水彩 vs 水粉：线/透明 vs 覆盖/笔触；见 [[desc.ink-line-watercolor]]。
- 颗粒色块 vs 水粉：颗粒机制 vs 不透明覆盖；见 [[desc.grainy-colour-block]]。
- 焦虑线描 vs 表现性水粉：线张力 vs 色层张力；见 [[desc.anxious-line]]。
- 清线插画 vs 水粉平面色块：清线/平涂 vs 水粉覆盖/笔触；清线科幻仅有限样本，不提高等级。

## 十、限制

`photoreal oil impasto claim, glossy varnish, HDR, digital airbrush, “thick paint” without evidence, still-life-only`

## 十一、证据状态

- 8 核心 L3；全部 CMA CC0；
- 4 子类型 + 1 设计型厚涂外观；
- 实际颜料厚度/成分 UNKNOWN；
- S6 自审；S7 BLOCKED；S8 NOT_RUN。
