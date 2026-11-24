---
type: 交付报告
项目: Art Aesthetic Vault 2.0
日期: 2026-11-24
状态: 首批 v2 知识层已落地；M17 未完成
---

# Art Aesthetic Vault 2.0 · 首批建设报告

> [!important] 先说结论
> 本次**没有**完成「数千张图逐张分析 + 60 个创作案例全部验收」。
> 完成的是：M0 全量审计、M1 方法研究、M2 分类迁移、M3 Schema 与 1 张深度风格卡、
> M4/M5/M6 的 49 张 CC0 参考图与证据链、M7/M8/M9 的 12 个元素 + 8 个叙事 +
> 5 个比较 + 4 个复合、M10/M11 的类型化关系与方法论、M14 Skill 升级、
> M15 索引、M16 首轮质量审计。
> 其余 420 张风格、48 张逐图分析、60 个案例仍待后续批次。**没有虚报。**

## 一、M0 审计（已完成）

- 本地 HEAD `b3f20a5`，`main` 与 origin 同步，工作区干净。
- 全量备份：`~/Desktop/知识（能指）库/_backups/art-aesthetic-vault-20261124-pre-M0`，
  16847 文件，README / `.repo/artvault.py` SHA-256 校验一致。
- 审计报告：`reports/M0_KNOWLEDGE_AUDIT.md`；检索日志：`reports/m0_query_log.json`。
- 20 组真实需求复现：**14/20 的 top-1 视觉上不成立，14/20 只有 0–1 张图**。
- 关键断点：无叙事层、无元素层、无 `style_type`、无逐图分析、检索靠字面词、提示词靠人名。

## 二、M1 方法研究（已完成）

`reports/M1_METHOD_RESEARCH.md`：研究 Zettelkasten、MOC、Getty AAT、SKOS、IIIF、
Schema.org、Met/AIC/Rijks/Smithsonian/Wikimedia/Europeana/Getty 的许可与方法；
记录 10 个仓库/资源的许可证与采用决定。

**采用**：纯 Markdown+YAML、稳定 ID、分面词表、15 种类型化关系、五级证据、
图像证据链、分层阅读。
**不采用**：数据库/图数据库/向量库、IIIF 服务器、全量 AAT、CLIP 作为裁判。

## 三、M2 分类体系（已完成迁移）

- 8 种 `style_type`：historical_movement / regional_tradition / medium / technique /
  visual_language / cinematic_style / descriptive_style / composite_style。
- 421 张旧卡全部补：`id`、`style_type`、`style_subtype`、`synonyms`、
  `knowledge_status: legacy-migrated`、`evidence_level: E0`、`updated`。
- 正文、路径、wikilink 未改；旧 CLI 仍可用。
- 迁移分布：descriptive 289、historical 92、regional 18、visual_language 15、
  technique 4、medium 2、cinematic 1。
- 文档：`50-knowledge-base/02-taxonomy/STYLE_TAXONOMY.md`；词表：`taxonomy.yml`。

> 局限：类型是规则映射，未逐卡人工复核；错分会在后续修正，当前全部标 E0。

## 四、M3 风格深度卡（1 张）

`50-knowledge-base/03-style-dossiers/`：
- `_SCHEMA.md`：27 节 + 机器字段 + 证据等级 + 质量分级；
- `baroque-dossier.md`：8 张 CC0 图、5 张已观察、27 节、去名字中英提示词、
  近邻差异、组合/冲突、来源与验证状态。

Baroque 评分 **89/B**；不是 A，因为提示词未生成验证、3 张图未观察。

## 五、M4/M5/M6 参考图、分析、提示词

| 项 | 实际 |
|---|---:|
| 下载的 CC0 参考图 | **49** |
| 机构 | Cleveland Museum of Art |
| 许可 | 49/49 CC0-1.0 |
| 唯一 SHA-256 | 49/49，无重复 |
| 有来源 URL | 49/49 |
| 本地体积 | 15.8 MB |
| Reference Cards | 49 |
| Image Analysis Cards | 49 |
| 其中 observed | **1** |
| 其中 measured-only | **48** |
| Prompt Cards | 5（只覆盖 1 张图） |
| 覆盖风格/媒介 | 7（Baroque、Impressionism、Ukiyo-e、Art Nouveau、Byzantine、Ink Wash、Watercolor） |

- 台账：`reports/REFERENCE_LEDGER.csv`、`50-knowledge-base/20-sources/LICENSE_LEDGER.md`。
- 可追溯链：`Reference → Analysis → Prompt → Style`，已跑通 1 组（Caravaggio 148758）。
- 污染/局限：Impressionism 集含 Van Gogh/Gauguin/Cézanne（后印象派）；
  Ukiyo-e 集含 Cassatt/Toulouse-Lautrec/Nicholson（日本主义/西方版画）；
  Ink Wash 集含 6 张欧洲淡彩；这些已在卡上标注，后续需替换。

> [!warning] 48 张 measured-only 不是“逐图分析”
> 它们只有像素测量（明度/对比/饱和/主色/面积），没有 OBSERVED。
> 不能拿它们证明风格特征。

## 六、M7/M8/M9 元素、叙事、比较、复合

| 类型 | 数量 | 说明 |
|---|---:|---|
| 视觉元素 | **12** | 湿画法扩散、颗粒沉积、干刷、明暗对照、低调照明、轮廓光、平面色块、不闭合线、胶片颗粒、纸纤维、对角构图、厚涂 |
| 叙事审美 | **8** | 孤独、丧失、记忆、创伤闪回、梦、荒诞、神圣、疏离/身份 |
| 比较卡 | **5** | 印象/后印象、水彩/水墨、表现/抽象表现、三渲二/二维、剪纸/纸偶 |
| 复合卡 | **4** | 水彩+漫画线、剪纸+实拍、粒子+颜料、墨水+数字流体 |

每张元素/叙事卡都有多种策略、适用/不适用、提示词、常见错误、类型化关系。
叙事卡明确拒绝「孤独=蓝色」的机械映射。

## 七、M10/M11 关系与方法

- 15 种关系类型写入 `taxonomy.yml`。
- 首批 **42 条**类型化关系（`SUBSTYLE_OF`、`DIFFERS_FROM`、`COMPATIBLE_WITH`、
  `SUITABLE_FOR` 等），每条重要关系带 note。
- 9 篇方法文档 + 分类方法，共 10 篇：
  `AI_KNOWLEDGE_GUIDE`、`SCRIPT_ANALYSIS_METHOD`、`STYLE_RETRIEVAL_METHOD`、
  `IMAGE_ANALYSIS_METHOD`、`STYLE_COMPARISON_METHOD`、`STYLE_COMPOSITION_METHOD`、
  `PROMPT_WRITING_METHOD`、`VISUAL_CONSISTENCY_METHOD`、`KNOWLEDGE_UPDATE_METHOD`。

## 八、M12/M13/M14 调用流程与 Skill

- `SKILL.md` 已升级为 v2：先方法、再叙事/元素、再风格/证据、最后提示词；
  旧版保留为 `SKILL.v1.md`。
- 新增 `.repo/kb.py`：`stats / route / search / narratives / elements / refs / show`。
- 旧 `.repo/artvault.py` 保持可用（421 卡七层 / compose / film / shots）。
- 索引由 `.repo/build_indexes.py` 从 Markdown 复算，不手改。

## 九、M15 结构

新增 `50-knowledge-base/`，含 00 导航、01 方法、02 分类、03 风格深度、
04 媒介、05 元素、10 动画技法、11 参考图、12 分析、13 提示词、14 叙事、
15 比较、16 复合、19 案例、20 来源、21 质量。
旧目录 `00-guides / 10-movements / 20-my-prompts / 30-handraw-style / 40-films / 45-shots`
全部保留，路径稳定。

## 十、M16 质量审计

见 `reports/M16_QUALITY_AUDIT.md`：

- Baroque 89/B；
- 水彩 79/C（逐图分析未完成）；
- 元素/叙事 43–44/C；
- 三渲二 50/D（无参考图）；
- 旧卡 421 张 C/D（类型已迁移，证据不足）。

没有用自动评分掩盖「48 张未看图」的问题。

## 十一、M17 验收（未完成）

- M0 已执行 20 组检索复现；
- 已定义 **60 个**创作案例：`50-knowledge-base/19-cases/CASE_MATRIX.md`；
- **60 个均未执行完整方案生成**，状态 `defined`；
- 没有真实图像生成模型对比，因此没有新旧提示词生成结果；
- 没有 60 个 AI 调用能力验收结论。

> 这一项不能算完成。下一批必须先做 10 个完整案例（每案 3–5 方案 + 提示词），
> 再扩到 60 个。

## 十二、真实数字

| 指标 | 数值 |
|---|---:|
| 旧风格卡迁移 | 421 |
| 新增风格深度卡 | 1 |
| 新增媒介卡 | 1 |
| 新增技法卡 | 1 |
| 新增参考图卡 | 49 |
| 新增逐图分析卡 | 49（1 observed / 48 measured-only） |
| 新增提示词卡 | 5（1 张图的 5 类） |
| 新增视觉元素卡 | 12 |
| 新增叙事卡 | 8 |
| 新增比较卡 | 5 |
| 新增复合卡 | 4 |
| 新增方法文档 | 10 |
| 类型化关系 | 42 |
| 60 案例矩阵 | 61 行（defined） |
| v2 Markdown | 163 |
| v2 知识库体积 | 944 KB（不含参考图） |
| 参考图体积 | 18 MB |

## 十三、已解决 / 仍不足

**已解决**

1. 421 张卡有了稳定 ID 与 style_type，不再混为一谈；
2. 有了叙事层/元素层，剧本可以先转译再选风格；
3. 有了 49 张 CC0 图与逐图来源/许可/哈希；
4. 有了 1 条完整证据链（图→分析→5 类提示词→风格）；
5. 有了去名字提示词样板与失败模式；
6. 有了比较/复合/类型化关系；
7. 有了 AI 使用方法论与 v2 Skill；
8. 有了可复算索引与轻量 CLI。

**仍不足**

1. 420 张风格没有深度卡；
2. 48 张分析只有测量，没有 OBSERVED；
3. 只有 1 组 5 类提示词；
4. 没有生成验证/跨主体测试；
5. 60 个案例未执行；
6. 7 个图集有近邻污染；
7. 421 张类型映射未逐卡复核；
8. 没有 12–30 张/风格的核心图集（当前最多 8 张）。

## 十四、AI 现在怎么用

```text
剧本
→ AI_KNOWLEDGE_GUIDE（读法）
→ SCRIPT_ANALYSIS_METHOD（拆叙事）
→ 14-narrative（2–3 张策略）
→ 05-elements（色/光/形/线/空间/材质/运动）
→ 03-style-dossiers + 11-references（有证据的候选）
→ 15-comparisons（排除近邻）
→ 12-image-analysis + 13-prompt-cards（落到提示词）
→ 3–5 个方案（含图、提示词、局限）
```

命令：

```bash
python3 .repo/kb.py route "母亲失忆 海边"
python3 .repo/kb.py search "湿画法 边缘"
python3 .repo/kb.py refs style.baroque
python3 .repo/artvault.py layers 巴洛克
```

## 十五、下一批（按优先级）

1. 把 48 张 measured-only 补成 observed（每张 6–10 条）；
2. 补 Baroque 3 张、Watercolor 8 张，升 E3；
3. 清理 Impressionism/Ukiyo-e/Ink Wash 污染样本；
4. 为 6 个高频风格建 8–12 张图集 + 1 组 5 类提示词；
5. 执行 10 个完整案例，再扩到 60；
6. 逐卡复核 421 张类型，写 `taxonomy_note`；
7. 重建索引 + 更新本报告。

## 十六、变更文件

- 修改：421 张 `10-movements/*.md`（仅 frontmatter）、`.repo/skill/SKILL.md`
- 新增：`50-knowledge-base/**`（160 md）、`99-attachments/references-v2/**`（49 jpg + manifest + contact sheet）、
  `reports/**`、`00-guides/知识库2.0导航.md`、`.repo/kb.py`、`.repo/build_indexes.py`、
  `.repo/migrate_v2_meta.py`、`.repo/fetch_cma_refs.py`、`.repo/build_reference_cards.py`
- 备份：`.repo/skill/SKILL.v1.md`
- 未提交：所有改动仍在工作区；未 push。建议先审阅 `reports/M0` 与 `reports/FINAL`，再决定 commit。
