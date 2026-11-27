---
type: 风格深度卡
id: demo.art-nouveau-core
name_zh: 新艺术装饰语言
name_en: Art Nouveau Decorative Language
style_type: descriptive_decorative_entry
definition: "新艺术装饰的可迁移视觉语言：曲线/植物抽象/平面图案/结构装饰形成统一秩序；不等于历史运动，不强制女性/花朵/金色。基于 8 张核心 L3。"
evidence_level: E3
knowledge_status: image-verified
quality_grade: B
research_depth: L4_PARTIAL
s6_status: S6_SELF_REVIEW
generation_status: NOT_RUN
core_refs: ["ref.nouveau.147115","ref.nouveau.144596","ref.nouveau.153129","ref.nouveau.148499","ref.nouveau.130369","ref.nouveau.152861","ref.nouveau.149466","ref.nouveau.148803"]
updated: 2026-11-27
---

# 新艺术装饰语言

> [!important] 职责分离
> `style.art-nouveau` 负责历史运动研究；本卡 `demo.art-nouveau-core` 负责可迁移装饰语言。
> 8 张核心覆盖海报/图案/黑白插画/家具/玻璃/柜体；**曲线、植物、女性、金色都不是必要条件**。
> 区分：主轮廓 / 局部装饰曲线 / 整体节奏；结构装饰 / 形体构造 / 表面装饰。
> 单张浮世绘不能代表整个传统；Art Deco/巴洛克/普通植物比较保持暂定。

## 一、核心 8

| ID | 类型 | 装饰组织 |
|---|---|---|
| 147115 | 海报/人物 | 窄长边框/植物曲线/文字，人物居中 |
| 144596 | 图案板 | 罂粟重复单元/平涂/深底 |
| 153129 | 海报/人物 | 粗黑轮廓/平涂橙灰，几乎无细装饰 |
| 148499 | 海报/双骑 | 动态曲线/平涂蓝粉/手写文字 |
| 130369 | 黑白插画 | 细线/图案填充/边框，女性+室内 |
| 152861 | 家具 | 结构曲线（椅背/腿）即装饰，无附加花纹 |
| 149466 | 玻璃 | cameo 切割的植物/鸟，材料表面 |
| 148803 | 柜体 | 木纹/金属曲线/结构装饰 |

## 二、特征分级

### 当前样本共性
1. 装饰与主体/结构有明确关系，不只是贴花纹；
2. 曲线/图案/材质三者至少一个承担组织；
3. 平面色块或材料表面参与装饰；
4. 边框/重复/节奏常见，但非全部。

### 不成立
- 必须曲线 → 错；153129 粗直线轮廓、130369 图案填充；
- 必须植物 → 错；152861 结构曲线；
- 必须女性 → 错；148499 双骑、家具/器物；
- 必须金色/复杂边框 → 错；
- 必须低饱和 → 错；Mucha 橙红/绿；
- 金色外观≠金箔；曲线≠某一工艺。

### 子类型
- 海报人物：147115/153129/148499（构图/文字/轮廓）
- 平面图案：144596（重复单元/平涂）
- 黑白插画：130369（细线/图案/边框）
- 结构装饰：152861/149466/148803（曲线/材料/结构）
- 单样本：144596 图案板、130369 黑白、149466 玻璃、148803 柜体，标 `SINGLE_SAMPLE_VARIANT`。

## 三、四组近邻

1. **Art Deco**：几何/重复/对称/机械感 vs 新艺术有机曲线/植物抽象；本库无 L3 Art Deco，标暂定。
2. **巴洛克装饰**：厚重/立体/光影/建筑结构 vs 新艺术平面/线/植物；`ref.baroque.135661` 仅 L1，标暂定。
3. **浮世绘**：平涂/线/装饰构图相似，但浮世绘少 whiplash 曲线/植物抽象；`ref.ukiyo-e.152481` L3。
4. **普通植物图案**：只有花/叶排列，无结构/边框/节奏统一；无反例 L3，标暂定。

## 四、提示词

**中文简洁**：`装饰秩序：曲线/植物抽象/平面图案/结构装饰统一；轮廓与色块服务主体；不强制女性/花朵/金色/复古海报。`
**中文详细**：`以曲线节奏、植物形态简化、重复图案或结构曲线组织画面；装饰线与主体轮廓/边框/文字形成统一秩序；平面色块/材料表面参与；可对称/非对称；不强制女性、花朵、金色、复杂边框或低饱和；金色外观不声称金箔。`
**English concise**：`decorative order: curve rhythm / plant abstraction / flat pattern / structural ornament unified with contour and colour; no required woman/flower/gold/poster.`
**English detailed**：`organise the image through curve rhythm, simplified plant forms, repeating pattern or structural curves; ornament, contour, border and lettering share one order; flat colour or material surface participates; symmetry/asymmetry allowed; no obligatory woman, flower, gold, complex border or low saturation; gold appearance ≠ gold leaf.`

## 五、五类主体 + 跨资产

- **人物**：`standing figure, thick black contour, flat ochre/grey, simple border`
- **动物**：`a peacock, curve rhythm in tail, flat teal/gold, no floral border`（`TRANSFER_DESIGN`）
- **室内**：`a salon, structural curves on chair/rail, flat cream/green`
- **室外**：`a garden gate, plant abstraction in ironwork, flat colour`
- **道具**：`a lamp, structural curve, material surface, no applied flower`（`TRANSFER_DESIGN`）

**跨资产一致性**：服装/建筑/道具/海报/片头共享曲线节奏、植物抽象方式、图案密度、色块关系；不机械复制同一花纹。

## 六、S6 审计

| 项 | 人物 | 动物 | 室内 | 室外 | 道具 |
|---|---|---|---|---|---|
| 装饰秩序 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 轮廓/结构关系 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 平面/材料色 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 不强制女性/花/金 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 直接证据 | ✅ | ◐ | ✅ | ◐ | ◐ |

`S6_SELF_REVIEW`；动物/部分室外/道具迁移。

## 七、叙事与动态

条件性叙事：装饰=身份/世界观；自然/建筑融合；装饰秩序渐变；人物稳定/环境图案生长；曲线局部→场景；平面图案→空间结构。  
动态 `MOTION_DESIGNED`：初始/变化/稳定/方向/阶段/镜头/最终；静态图不证明运动。

## 八、限制

`generic floral wallpaper, Art Deco geometry, photoreal 3D, HDR, gold=gold-leaf, woman/flower/gold as default`

## 九、证据状态

- 8 核心 L3；全部 CMA CC0；
- 4 子类型 + 单样本标记；
- Art Deco/Baroque/普通植物比较暂定；
- S6 自审；S7 BLOCKED；S8 NOT_RUN。
