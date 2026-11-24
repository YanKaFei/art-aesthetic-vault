---
type: 模板
id: schema.style-dossier
title: 风格知识卡 2.0 Schema
updated: 2026-11-24
---

# 风格知识卡 2.0 Schema

> [!abstract] 目标
> 一张卡读完，AI 应该能回答：
> **这种风格为什么能被认出来？去掉名字还剩下什么？它能表达什么、不能表达什么？
> 它和谁像、差在哪、能和什么组合？证据在哪张图？**
> 如果一张卡只说了「这是某某风格，充满高级感」，它不合格。

## 一、文件与 ID

- 目录：`50-knowledge-base/03-style-dossiers/`
- 文件名：`<slug>-dossier.md`，如 `baroque-dossier.md`
- ID：`style.<slug>`，与旧卡一致；旧卡保留在原路径，dossier 是**证据增强版**
- 旧卡引用：`canonical_card: "[[巴洛克]]"`
- 参考图：`50-knowledge-base/11-references/<slug>/`
- 图像分析：`50-knowledge-base/12-image-analysis/<slug>/`
- 提示词：`50-knowledge-base/13-prompt-cards/<slug>/`

> [!warning] 不复制旧卡正文
> dossier 不复述旧卡已有的「一句话/七层/配色板」，而是补：
> 类型、来源、视觉规律、可变项、差异、组合、逐图证据、限制、验证状态。
> 旧卡负责「快速取层」，dossier 负责「为什么、可不可信、怎么变」。

## 二、YAML 字段（机器可读）

```yaml
---
type: 风格深度卡
id: style.baroque
canonical_card: "[[巴洛克]]"
name_zh: 巴洛克
name_en: Baroque
style_type: historical_movement
style_subtype: null
synonyms: ["Baroque", "巴洛克艺术", "baroque painting"]
definition: "17 世纪起于意大利、扩散到欧洲的天主教/宫廷视觉体系，以运动、戏剧性明暗、感官材料为核心。"
period: "c. 1600–1750"
region: ["Italy", "Flanders", "Netherlands", "Spain", "France"]
medium: ["oil", "canvas", "fresco", "marble", "gilded wood"]
technique: ["chiaroscuro", "tenebrism", "impasto", "glazing", "quadratura"]
evidence_level: E3
knowledge_status: image-verified
quality_grade: B
sources:
  - type: museum
    title: "The Met · Baroque"
    url: "https://www.metmuseum.org/toah/hd/baro/hd_baro.htm"
    accessed: "2026-11-24"
  - type: book
    title: "English: Gombrich, The Story of Art"
relations:
  - type: SUBSTYLE_OF
    target: null
  - type: SIMILAR_TO
    target: style.caravaggisti
    note: "共享明暗对照与宗教题材；卡拉瓦乔主义更依赖单一硬光与街头模特"
  - type: DIFFERS_FROM
    target: style.rococo
    note: "巴洛克重重量/运动/宗教戏剧；洛可可重轻盈/装饰/私人享乐"
  - type: COMPATIBLE_WITH
    target: element.chiaroscuro
    note: "巴洛克是明暗对照最典型的历史载体之一"
updated: 2026-11-24
---
```

字段说明：

| 字段 | 必填 | 说明 |
|---|---|---|
| `id` | 是 | 稳定，不随标题变 |
| `canonical_card` | 是 | 指向旧卡，避免重复维护七层 |
| `style_type` | 是 | 见 `02-taxonomy/taxonomy.yml` |
| `definition` | 是 | 一句话说清「是什么、不是什么」 |
| `medium` / `technique` | 是 | 用词表值；没有就空数组，不编 |
| `evidence_level` | 是 | E0–E4，见下 |
| `knowledge_status` | 是 | legacy-migrated / researched / image-verified / prompt-verified / audited |
| `quality_grade` | 是 | A/B/C/D；不得高于证据允许的等级 |
| `sources` | 是 | 至少 2 条；博物馆/学术/工具书优先 |
| `relations` | 是 | 至少 3 条，必须有 `note` |

## 三、正文 27 节

| # | 节 | 必须回答的问题 | 不接受的写法 |
|---:|---|---|---|
| 1 | 识别签名 | 不看名字，凭哪 5–8 条视觉规律认出它？ | “很有氛围”“高级感” |
| 2 | 历史来源 | 何时、何地、因何出现？ | 只写“起源于欧洲” |
| 3 | 代表作品与来源 | 3–8 件可核查作品；标明博物馆/来源 | 只写艺术家名 |
| 4 | 视觉特征总览 | 一段话，把色彩/光/形/线/空间/材质串起来 | 形容词堆砌 |
| 5 | 核心视觉特征 | 5–10 条**稳定**规律，每条可被图验证 | “笔触生动” |
| 6 | 可变视觉特征 | 哪些随题材/时期/地区变化？ | 把个案当规律 |
| 7 | 色彩规律 | 主色/辅色/强调色/面积/冷暖/明度/饱和/过渡/边缘 | 只给 6 个 hex |
| 8 | 光影规律 | 光源数/方向/软硬/暗部密度/高光/反射/环境光 | “戏剧性光影” |
| 9 | 构图规律 | 重心/前中后景/透视/裁切/留白/密度/视线 | “构图精美” |
| 10 | 造型规律 | 比例/简化/轮廓/解剖/几何化/变形 | “造型准确” |
| 11 | 线条规律 | 粗细/节奏/闭合/方向/工具痕迹 | “线条流畅” |
| 12 | 空间规律 | 平面/纵深/透视/尺度/重叠/空气透视 | “空间感强” |
| 13 | 材质与表面 | 颜料/笔触/颗粒/纤维/渗透/叠层/厚度/反光 | “质感很好” |
| 14 | 动态视觉 | 画面内的运动/视线/节奏；视频如何动 | 只写“镜头运动” |
| 15 | 适合的叙事 | 具体主题/情绪/人物状态，附条件 | “适合所有故事” |
| 16 | 不适用的叙事 | 什么时候会失真/俗套/冲突 | 不写 |
| 17 | 相近风格 | 2–5 个，为什么像 | 只列名字 |
| 18 | 关键差异 | 逐项对照：色彩/形/线/空间/材质/叙事 | “风格不同” |
| 19 | 可组合项 | 哪些元素/媒介/技法可加，谁负责什么 | 机械拼名字 |
| 20 | 冲突项 | 哪些组合会互相破坏 | 不写 |
| 21 | 参考图集 | 6–12 张，覆盖人物/空间/材质/光影等 | 只放同一种构图 |
| 22 | 逐图分析 | 每张图的 `analysis_id` 链接 | 用文件名代替分析 |
| 23 | 反推提示词 | 5 类提示词卡链接 | 只有一段“万能词” |
| 24 | 综合提示词 | 去名字、可跨主体、中英双语 | 含艺术家/导演/电影名 |
| 25 | 针对性限制词 | 3–8 条该风格常见错误 | 通用 `worst quality` |
| 26 | 来源与证据 | 每条结论对应来源/图片 | 无来源 |
| 27 | 完整度与验证 | 哪些已验证/哪些仍缺 | 自评“完成” |

## 四、证据等级

| 等级 | 条件 |
|---|---|
| E0 | 只有名称/二手描述，未核对来源 |
| E1 | 有可靠文本来源，无图像证据 |
| E2 | 1–3 张来源明确的参考图 |
| E3 | 4–8 张来源明确的参考图，至少 1 张逐图分析 |
| E4 | 9+ 张跨主体参考图，多张逐图分析与提示词验证 |

## 五、质量分级

| 等级 | 条件 | 使用建议 |
|---|---|---|
| A | 知识完整、E3+、提示词去名字且跨主体验证 | 优先推荐 |
| B | 主要知识完整、E2+、有 1 张分析 | 可正常推荐，标注局限 |
| C | 知识或图不足、E1 | 谨慎，需补图/补来源 |
| D | 未有效研究、E0 | 不优先推荐 |

> 质量分不是“艺术价值”，是“可调用性”。
> 一张 D 卡可能是很重要的风格，只是本库还没研究好。

## 六、写作纪律

1. **先图后文**：没有看图，不写“OBSERVED”。
2. **名字降级**：艺术家/导演/电影只出现在「来源/案例」，不出现在综合提示词。
3. **一条规律一张证据**：核心特征至少能被 2 张图支持。
4. **区分稳定/可变**：不要把某一幅画的构图当成整个风格。
5. **允许矛盾**：不同地区/时期可以有相反表现，写清条件。
6. **不美化**：不写“高级”“大师级”“震撼”；写可见的形式。
7. **不虚构来源**：没有访问过的链接不写；引用要能点开。
