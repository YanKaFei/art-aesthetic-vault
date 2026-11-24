---
type: 研究报告
项目: Art Aesthetic Vault 2.0
阶段: M1
日期: 2026-11-24
范围: Obsidian 知识组织、Zettelkasten、MOC、受控词汇、SKOS、IIIF、博物馆开放数据、图像标注、Agent 知识调用
---

# M1 · 知识库建设方法研究

> [!abstract] 结论
> 本项目需要的不是「更复杂的知识图谱平台」，而是五种轻量方法的组合：
> **原子卡（Zettelkasten） + 地图（MOC） + 受控词汇（AAT/SKOS 的思路） +
> 图像证据链（IIIF/Schema.org 字段） + 分层检索（Agent Skill）**。
> 数据库、图数据库、向量库、IIIF 服务器都不进入必需依赖。

## 一、评估标准

每个方法/仓库按五项判断：

1. **是否直接提升「剧本 → 风格 → 提示词」的可追溯性**；
2. **是否能在纯 Markdown + YAML 中落地**；
3. **是否引入不可维护的依赖**；
4. **许可证是否允许采用/再分发**；
5. **是否与现有 421 张卡和 CLI 兼容**。

## 二、知识组织方法

### 2.1 Zettelkasten：原子化，但不要教条化

**核心方法**

- 一张卡只表达一个可独立引用的知识单元；
- 卡与卡之间用**有语义的链接**连接，而不是文件夹层级；
- 每张卡有稳定 ID，标题可改、ID 不改；
- 通过「入口卡 / 索引卡」而不是目录树来导航。

**对本项目的改造**

- 风格卡仍是「风格」这一级的原子单元，但把 28 个字段拆成可独立引用的段落；
- 新增「视觉元素卡」「叙事卡」「比较卡」「参考图卡」「图像分析卡」「提示词卡」，
  每张只回答一个问题；
- 用 `id`（如 `style.baroque`、`element.wet-in-wet`、`narrative.grief`）稳定引用；
- 不强制每张卡 200 字；风格卡可以长，元素卡必须短。

**不采用的部分**

- 不要求「每张卡都必须从另一张卡生长出来」；
- 不建立复杂的卡片编号树（`1a2b3c`）；
- 不把标签当成分层结构。

**参考**

- `groepl/Obsidian-Templates`（MIT，2020 stars）：
  https://github.com/groepl/Obsidian-Templates
  提供 Zettelkasten / MOC 的 Obsidian 模板。可借鉴其「模板 + 入口卡」的组织方式，
  不直接复制模板文本。

### 2.2 MOC（Map of Content）：给人看的地图，也给 AI 看的入口

**核心方法**

- 每个知识领域一张 MOC，列出「从这里开始读什么」；
- MOC 不是目录，而是**带解释的路径**：为什么读这张、读完解决什么问题；
- 允许一个知识点出现在多张 MOC 中（不同使用场景）。

**对本项目的改造**

- 建立 10 张领域 MOC：风格、媒介、元素、色彩光影、造型空间、材质、影视、动画、
  叙事、参考图/分析/提示词；
- 每张 MOC 顶部写「AI 何时读这张」与「读完应该能回答什么」；
- 总入口 `00-guides/知识库2.0导航.md` 只放 10 条路径，不堆全量列表。

**参考**

- `groepl/Obsidian-Templates`（MIT）中的 MOC 模板；
- Obsidian 官方帮助的「Maps of Content」概念（非代码依赖）。

### 2.3 受控词汇：AAT 的分面思想，而不是全套 AAT

**核心方法**

- Getty Art & Architecture Thesaurus (AAT) 用**分面**组织术语：
  对象/行为/材料/风格/角色等，而不是单一树；
- 每个术语有优先词、变体词、范围注释、上位/下位/相关关系；
- 术语可以跨分面组合（如「油画 + 巴洛克 + 宗教题材」）。

**许可证**

- Getty AAT 发布版使用 **ODC-By 1.0**：
  https://www.getty.edu/research/tools/vocabularies/aat/
- 使用时保留署名；不把 AAT 全量数据打包进仓库。

**对本项目的改造**

- 建立本地受控词表 `taxonomy.yml`：
  - `style_type`（历史流派/地区传统/媒介/技法/视觉语言/影视风格/描述性风格/复合风格）
  - `medium`（油画/水彩/水墨/版画/数字/定格……）
  - `technique`（湿画法/干刷/罩染/厚涂/拼贴/三渲二……）
  - `visual_element`（边缘扩散/颗粒沉积/硬边阴影……）
  - `narrative_theme`（孤独/丧失/记忆/创伤……）
- 字段值只允许来自词表；同义词放 `synonyms`，不另建卡；
- 不复制 AAT 的百万术语，只借「分面 + 优先词 + 范围注释」的结构。

**参考**

- Getty AAT：https://www.getty.edu/research/tools/vocabularies/aat/
- Getty Vocabularies 许可说明（ODC-By 1.0，同上页）。

### 2.4 SKOS：把「关系」写成类型，而不是一堆双链

**核心方法**

- SKOS 用 `skos:broader` / `narrower` / `related` / `exactMatch` 等
  把概念关系显式化；
- 关系是有方向的，不能只写「相关」。

**许可证**

- W3C SKOS Reference（2009）是 W3C Recommendation；
  文档版权 W3C，按 W3C 文档许可使用：
  https://www.w3.org/TR/skos-reference/

**对本项目的改造**

- 在 YAML 中写类型化关系，而不是只写 `[[...]]`：

```yaml
relations:
  - type: SUBSTYLE_OF
    target: style.baroque
    note: "卡拉瓦乔主义是巴洛克的一个子倾向，不是同义词"
  - type: DIFFERS_FROM
    target: style.impressionism
    note: "后印象派保留印象派的色彩自由，但把‘光’换成‘结构与象征’"
  - type: COMPATIBLE_WITH
    target: element.wet-in-wet
    note: "水彩媒介的湿画法可与‘不闭合线’组合"
```

- 关系类型限定为任务书 M10 的 15 种；
- 重要关系必须写 `note`（判断依据），禁止无意义双链；
- 生成「关系索引」时从 YAML 复算，不手写。

**不采用的部分**

- 不引入 RDF 三元组库、SPARQL 端点、图数据库；
- 不把每张卡变成 OWL 本体。

### 2.5 图像证据链：IIIF + Schema.org 字段

**核心方法**

- IIIF 把图像、画布、标注、许可拆成可引用的资源；
- Schema.org 的 `ImageObject` / `CreativeWork` 提供通用字段：
  `contentUrl`、`creator`、`license`、`creditText`、`copyrightNotice`、
  `datePublished`、`width`、`height`。

**许可证**

- IIIF Image API 3.0 文档：CC-BY：
  https://iiif.io/api/image/3.0/
- Schema.org：Apache-2.0：
  https://github.com/schemaorg/schemaorg

**对本项目的改造**

- 不搭 IIIF 服务器；只在 Reference Card 中记录：
  `object_id`、`institution`、`source_url`、`image_url`、`license`、
  `credit`、`sha256`、`width`、`height`、`mime`；
- 图像分析卡引用 `reference_id`，不复制图片；
- 提示词卡引用 `analysis_id` 与 `style_id`，形成
  `图片 → 分析 → 提示词 → 风格` 的可追溯链。

**参考**

- IIIF Image API 3.0：https://iiif.io/api/image/3.0/
- Schema.org：https://schema.org/ImageObject

## 三、博物馆与开放图像来源

> 原则：**先确认许可，再下载；许可不明只建来源索引。**
> 不把「网页可访问」当成「可再分发」。

| 来源 | 许可/条款 | 可用内容 | 本项目用法 |
|---|---|---|---|
| The Met Open Access | 公共领域作品图像 CC0；元数据 CC0 | 约 49 万件 | **主来源**：按风格检索、下载、记录 objectID |
| Art Institute of Chicago | 公共领域图像 CC0（按其 Open Access 说明） | 大量绘画/版画 | 备选来源 |
| Rijksmuseum | 公共领域图像可自由使用；API 需 key | 荷兰黄金时代等 | 备选；不依赖 key 时用网页/IIIF |
| Smithsonian Open Access | CC0（标注 SI 开放访问） | 跨门类 | 备选 |
| Wikimedia Commons | **逐文件许可**（PD/CC0/CC-BY-SA 等） | 极广 | 只选 PD/CC0；逐图记录许可与作者 |
| Europeana | **逐条目 rights 字段** | 欧洲博物馆聚合 | 只选 `rights` 明确的 PD/CC0 |
| Getty Open Content | 按其 Open Content 条款 | 部分藏品 | 备选；逐图核对 |
| The Met API | 公共 API | 搜索/对象/图像 URL | 采集主通道 |

**关键实现细节（2026-11 实测）**

- Met 的 `/public/collection/v1/search` 已于 **2026-10-01 退役**，
  返回明确提示；必须改用 `/public/collection/v1.1/search`（支持 `limit`/`offset`）。
- 对象端点 `/public/collection/v1/objects/{id}` 仍可用；
  `isPublicDomain=true` 且 `primaryImage` 非空才下载。
- 下载后立刻算 SHA-256，写 sidecar JSON；同一 `objectID` 不重复下载。
- 不把 `primaryImageSmall` 当原图；记录使用的是 `primaryImage` 还是 `primaryImageSmall`。

**参考链接**

- Met Open Access：https://www.metmuseum.org/about-the-met/policies-and-documents/open-access
- Met API 文档：https://metmuseum.github.io/
- AIC Open Access：https://www.artic.edu/open-access/public-domain-images
- Rijksmuseum data：https://www.rijksmuseum.nl/en/research/conduct-research/data
- Smithsonian Open Access：https://www.si.edu/openaccess
- Wikimedia Commons 许可：https://commons.wikimedia.org/wiki/Commons:Licensing
- Europeana rights：https://www.europeana.eu/en/rights
- Getty Open Content：https://www.getty.edu/about/opencontent/

## 四、图像分析与反推提示词方法

### 4.1 五级证据分层（采用）

任务书要求区分：

- **OBSERVED**：直接看到的（主体、颜色、构图、笔触方向）；
- **MEASURED**：算法测得的（亮度/对比/饱和度/主色/边缘密度/哈希）；
- **INFERRED**：由视觉事实推断的技法（“边缘有干刷擦痕 → 可能用了干笔”）；
- **INTERPRETED**：审美/叙事解释（“空旷让人感到孤独”）；
- **DESIGNED**：为再生成写的指令（提示词）。

这套分层比学术论文里的「形式分析/图像学/解释」更适合 Agent，
因为它强制模型把「我看到的」「我算的」「我猜的」「我编的」分开。
本项目直接采用，并写入 `IMAGE_ANALYSIS_METHOD.md`。

### 4.2 图像标注的参考框架

- **Panofsky 三层图像学**（前图像描述 / 图像学分析 / 图像学解释）：
  用来提醒「不要从母题直接跳到时代精神」。不照搬术语，转化为
  OBSERVED → INFERRED → INTERPRETED 的纪律。
- **Barthes 的 `studium` / `punctum`**：
  用来区分「文化上可读的意义」与「刺痛我的细节」。只作为解释层的两个提问，
  不作为自动标签。
- **Arnheim / Itten / Albers 的形式与色彩理论**：
  用来约束「色彩面积、冷暖、同时对比、明度结构」的描述，不用来生成空泛形容词。

### 4.3 图像反推提示词的工程方法（采用）

1. **先描述，再命名**：先写 10–20 条视觉事实，再决定它像什么风格；
2. **五类提示词**：完整画面 / 纯风格 / 视觉元素 / 跨主体迁移 / 针对性限制；
3. **去名字测试**：删掉艺术家、导演、电影、流派名，提示词仍能生成近似效果；
4. **跨主体测试**：同一风格提示词换人物/动物/建筑/风景，核心特征仍成立；
5. **失败模式记录**：每个风格记录 3–8 个「模型最容易加错的东西」；
6. **可追溯**：Prompt Card 必须引用 `analysis_id` 与具体视觉证据，不声称是原作提示词。

### 4.4 不采用的方法

| 方法 | 原因 |
|---|---|
| 纯 CLIP 相似度作为风格判断 | 现库实测 Top-1 约 39%，只能做候选信号；且需 150MB 模型与 numpy |
| 自动图像描述模型直接生成分析卡 | 会产生「看起来像分析」的幻觉；必须有人/Agent 真正看图 |
| 全量 AAT/Iconclass 导入 | 体量与维护成本远超收益；只借分面结构 |
| 图数据库/向量数据库 | 当前规模（<1 万卡）用 YAML + 生成索引足够 |
| Obsidian Dataview 作为必需依赖 | 插件不是所有 AI/读者都有；索引必须能从原始文件复算 |

## 五、Agent 知识调用方法

### 5.1 分层阅读（采用）

不要一次读全库。按五层渐进：

```text
L0 导航卡（<2KB）        → 这是不是我要的领域？
L1 MOC / 索引（<10KB）   → 有哪些候选？
L2 卡片摘要（<5KB/卡）   → 哪 2–3 个值得深读？
L3 完整卡 + 参考图       → 视觉证据是否支持？
L4 图像分析 + 提示词卡   → 具体怎么落到生成？
```

每层都有「停止条件」：如果 L2 找不到视觉证据，回到 L1 换路径，
而不是硬写提示词。

### 5.2 检索路由（采用）

| 用户给了什么 | 先查什么 | 再查什么 |
|---|---|---|
| 完整剧本 | 叙事卡（主题/情绪/视角/时间/空间） | 视觉元素卡 → 风格卡 |
| 单场戏 | 叙事卡 + 元素卡 | 风格卡 → 比较卡 |
| 一张参考图 | 图像分析卡（或现场分析） | 元素卡 → 风格卡 |
| 一个风格名 | 风格卡 → 比较卡 | 元素卡 → 提示词卡 |
| 模糊形容词（“高级感”） | 追问具体视觉维度 | 元素卡；不直接推风格 |
| 库里没有的风格 | 明确说没有 | 用相近元素组合；标注为描述性方案 |

### 5.3 参考仓库（许可证与采用决定）

| 仓库/资源 | 许可证 | 核心方法 | 采用什么 | 不采用什么 |
|---|---|---|---|---|
| `metmuseum/openaccess` | CC0-1.0 | 博物馆开放数据 | 图像来源与元数据字段 | 不整包镜像 |
| `openai/CLIP` | MIT | 图文对比学习 | 仅作为可选的候选召回信号 | 不作为核心依赖/裁判 |
| `salesforce/BLIP` | BSD-3-Clause | 图像描述 | 仅作为离线辅助 | 不用它替代人看图 |
| `groepl/Obsidian-Templates` | MIT | Zettelkasten/MOC 模板 | 入口卡与模板结构 | 不复制模板全文 |
| `blacksmithgu/obsidian-dataview` | MIT | Markdown 查询 | 了解可行查询方式 | 不作为必需插件 |
| `iiif/iiif.io` | 文档 CC-BY | 图像互操作 | 图像字段设计 | 不搭 IIIF 服务器 |
| `schemaorg/schemaorg` | Apache-2.0 | 通用元数据 | ImageObject/CreativeWork 字段 | 不引入 JSON-LD 运行时 |
| `mermaid-js/mermaid` | MIT | 文本绘图 | 可选关系图 | 不作为知识依赖 |
| Getty AAT | ODC-By 1.0 | 分面受控词汇 | 分面/优先词/范围注释 | 不导入全量数据 |
| W3C SKOS | W3C 文档许可 | 概念关系模型 | 15 种类型化关系 | 不引入 RDF 三元组库 |

## 六、对本项目的最终方法选择

### 采用（轻量、可复算）

1. 纯 Markdown + YAML frontmatter；
2. 稳定 `id` + `aliases` + `synonyms`；
3. 分面式 `taxonomy.yml`；
4. 15 种类型化关系（SKOS 思路，不引入 RDF）；
5. 图像证据链：Reference → Analysis → Prompt → Style；
6. MOC + 生成索引（从源文件复算）；
7. 五级证据分层；
8. 分层阅读 + 路由表；
9. 博物馆 CC0/PD 图像，逐图 sidecar；
10. 质量分级 A/B/C/D + 验证状态。

### 不采用（复杂、难维护）

1. 数据库 / 图数据库 / 向量数据库；
2. 服务端 / 前端框架 / 独立应用；
3. IIIF 服务器 / 图像处理流水线；
4. 全量 AAT / Iconclass / RDF 本体；
5. 以 CLIP 或图像描述模型替代「真正看图」；
6. 以艺术家/导演/电影名作为风格定义；
7. 以文件数量/图片数量作为质量指标。

## 七、参考书目（方法层，不是装饰）

- Erwin Panofsky, *Studies in Iconology*（图像学三层）
- Roland Barthes, *Camera Lucida*（studium / punctum）
- Rudolf Arnheim, *Art and Visual Perception*（视觉形式心理学）
- Johannes Itten, *The Art of Color*（色彩对比与面积）
- Josef Albers, *Interaction of Color*（同时对比）
- David Bordwell & Kristin Thompson, *Film Art*（摄影/剪辑/场面调度）
- Bruce Block, *The Visual Story*（视觉结构：空间/线条/色彩/运动）
- W3C SKOS Reference: https://www.w3.org/TR/skos-reference/
- Getty AAT: https://www.getty.edu/research/tools/vocabularies/aat/

> 这些书提供的是「看什么、怎么描述」的框架；具体风格结论仍必须回到图像证据。
