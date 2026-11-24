---
type: 媒介卡
id: medium.ink-wash
name_zh: 水墨
name_en: Ink Wash
style_type: medium
synonyms: ["ink wash", "水墨", "墨画", "sumi-e", "shuimo"]
definition: "以墨（松烟/油烟）加水在纸/绢上的绘画。核心不是“黑白”，而是墨的浓淡干湿、笔的中锋侧锋、纸/绢的渗化，以及留白。"
medium: ["ink", "paper", "silk"]
technique: ["five-ink-tones", "wet-brush", "dry-brush", "flying-white", "broken-ink", "accumulated-ink", "negative-space"]
evidence_level: E2
knowledge_status: researched
quality_grade: C
sources:
  - type: museum
    title: "Cleveland Museum of Art · Chinese ink paintings (CC0)"
    url: "https://www.clevelandart.org/art/collection/search?q=ink%20wash"
    accessed: "2026-11-24"
  - type: book
    title: "Cahill, Chinese Painting"
relations:
  - type: SIMILAR_TO
    target: medium.watercolor
    note: "都靠水/纸/透明；水墨用墨的浓淡与笔法，水彩用彩色叠染"
  - type: COMPATIBLE_WITH
    target: element.unclosed-contour
    note: "写意/减笔常以断线、留白提示结构"
updated: 2026-11-24
---

# 水墨 · Ink Wash

> [!abstract] 识别签名
> 墨分浓淡、笔有中锋/侧锋、纸/绢渗化、留白参与构图、书法性用笔。
> 不是“黑白水彩”，也不是“把颜色去饱和”。

## 1. 核心视觉规律

1. **墨色分层**：焦/浓/重/淡/清（“五墨”），靠水与墨比例。
2. **笔法**：中锋（圆厚）、侧锋（宽薄）、逆锋（毛涩）、飞白（干笔）。
3. **渗化**：纸/绢吸水，墨边缘有软/硬、毛/光。
4. **留白**：不画的地方是雾/水/天/气，不是“没画完”。
5. **书写性**：一笔成形，少修改；枝干/衣纹像写字。
6. **干湿并置**：湿笔铺面，干笔提骨。
7. **印章/题跋**：构图的色块/文字，不只是签名。

## 2. 技法与后果

| 技法 | 做法 | 后果 |
|---|---|---|
| 泼墨 | 大量墨/水 | 大面积渗化，偶发 |
| 破墨 | 湿墨上叠不同浓度 | 墨色互相破开 |
| 积墨 | 干后反复叠加 | 厚重、层次多 |
| 飞白 | 干笔快扫 | 毛涩、速度 |
| 减笔 | 少笔提示 | 靠观者补全 |
| 工笔 | 细线+层层渲染 | 精细、装饰 |

## 3. 色彩/光影/空间

- 色彩：墨+纸/绢底色；可加少量矿物色（青绿/赭石/朱砂）。
- 光影：无固定光源；靠墨的浓淡与留白。
- 空间：散点/高远/平远；空白推远；不依赖线性透视。
- 造型：写意可夸张/简化；工笔重形准。
- 材质：宣纸/绢；墨粒沉积；老化发褐。

## 4. 适合 / 不适合

**适合**：山水、花鸟、文人、禅、记忆、雾/雨、留白、书法性动态。

**不适合**：需要强立体/真实皮肤/金属高光；需要全信息可读的信息图；霓虹/赛博（除非混合）。

## 5. 参考图与污染说明

- 代表：`143462`（Ink Flowers）、`145430`（Ink Plum）。
- 对比：`329340/126219/107189/141931/153723/144216` 是欧洲淡彩/素描，
  **不是水墨**；保留为“wash drawing 对比”，不参与水墨特征统计。
- 这 6 张标 `reference_role: comparison`，不计入代表图。

## 6. 综合提示词（去名字）

**中文**

```text
水墨画在宣纸/绢上：墨分焦浓重淡清，湿笔铺面、干笔提骨；枝干中锋/侧锋转换，
有飞白与顿挫；花瓣/远山用淡墨或留白；大面积空白是雾/水/气；无固定光源；
墨边缘有渗化，纸/绢有纤维与老化；少量赭石/花青作辅助色；书写性用笔，一笔成形。
```

**English**

```text
ink wash on xuan paper or silk, five tones from charred black to pale grey,
wet washes for masses and dry brush for bone, centred and side brush transitions,
flying-white and pauses, pale ink or reserved white for blossoms and distant hills,
large negative space as mist/water/air, no fixed light source, bleeding edges,
paper/silk fibre and ageing, sparse ochre/indigo accents, calligraphic one-stroke logic
```

## 7. 针对性限制词

```text
black and white watercolour, uniform grey gradient, photoreal 3D, airbrush,
every area filled, no paper texture, no brush variation, colour photo,
neon, glossy ink, digital vector
```

## 8. 完整度

| 项 | 状态 |
|---|---|
| 代表图 | 2 张（145430 observed；143462 pending） |
| 对比图 | 6 张（不计入代表） |
| 逐图分析 | 1/2 代表图 observed |
| 提示词 | 已写，未生成验证 |
| 等级 | C（E2） |
