---
type: 审计报告
阶段: R2-B
日期: 2026-11-24
---

# R2-B · 49 张参考图与知识关系修复

> 结论：**没有删除任何一张有研究价值的图**；把“放错图集”的图重新标为相邻/对比/跨文化/技法角色。
> 代表图从“49 张都算”降为 **30 张**；这是更诚实、也更有用的数字。

## 一、角色分布

| 角色 | 数量 | 含义 |
|---|---:|---|
| `representative` | **30** | 可作为目标风格/媒介的代表图 |
| `adjacent` | 8 | 属于相邻风格，保留作差异比较 |
| `comparison` | 6 | 技法/传统对比（如欧洲淡彩 vs 水墨） |
| `cross_cultural` | 3 | 跨文化影响/回应（如 Japonisme） |
| `contrast` | 1 | 刻意保留的反例（文艺复兴 vs 巴洛克） |
| `technique` | 1 | 技法/器物，不是风格图像 |

## 二、污染修复

| 图集 | 问题 | 处理 |
|---|---|---|
| Impressionism | 4 张后印象派/新印象派（Van Gogh、Gauguin、Cézanne、Hayet） | 标 `adjacent`；不参与印象派特征统计；保留作“印象派 vs 后印象派”比较 |
| Ukiyo-e | 3 张 Japonisme/西方回应（Cassatt、Toulouse-Lautrec、Dow）+ 1 张 shin-hanga（Kanae）+ 1 张西方插画（Nicholson） | 标 `cross_cultural` / `adjacent`；只有 Masanobu、Harunobu、Kuniyoshi 3 张代表浮世绘 |
| Ink Wash | 6 张欧洲淡彩/素描（van Poelenburch、Altdorfer、Guercino、Dürer、Anonymous、Murillo） | 标 `comparison`；只把赵衷、彭旭 2 张中国水墨作代表 |
| Art Nouveau | 1 张 Company school（162495）、1 张新印象派（Cross） | 标 `adjacent`；代表图 3 张 |
| Byzantine | 1 张 Eulogia 模具（128158） | 标 `technique`；代表图 3 张 |
| Baroque | 1 张文艺复兴（Andrea del Sarto, 117032） | 标 `contrast`；代表图 7 张 |

> 每张卡的 `reference_role`、`representativeness`、`secondary_styles`、`audit_note` 已写入 frontmatter；
> 机器可读表：`50-knowledge-base/20-sources/REFERENCE_AUDIT.csv`。

## 三、证据链状态

| 项 | 数量 |
|---|---:|
| 参考图卡 | 49 |
| 有 Analysis 卡 | 49 |
| OBSERVED | **6** |
| measured-only / pending | **43** |
| 有 Prompt 卡 | **6**（5 张 five-in-one + 1 张 five-files） |
| 有风格深度卡/媒介卡 | Baroque、Watercolor、Ink Wash |
| 完整文本链（Ref→Analysis→Prompt→Style） | **6** |
| 生成验证（S8） | **0** |

> 不能把 49 个 Reference→Analysis 记录算成 49 条完整链。
> 43 张仍只有测量，6 张才有 OBSERVED；6 张才有 Prompt。

## 四、这次没有做的事

- 没有为 43 张 pending 图补 OBSERVED（下一批）；
- 没有替换污染图，只做了重新分类；
- 没有为 6 张对比图建立独立的“欧洲 wash drawing”卡；
- 没有把 49 张全部补成 5 类提示词。

## 五、下一批

1. 为 Impressionism 补 4 张真正印象派代表图（Monet/Renoir/Pissarro/Sisley/Morisot）；
2. 为 Ukiyo-e 补 4 张日本浮世绘（Hiroshige/Hokusai/Utamaro）；
3. 为 Ink Wash 补 4 张中国水墨（山水/花鸟/人物）；
4. 把现有污染图保留在“相邻/对比”索引，不删除；
5. 43 张 pending 按 8 张/批补 OBSERVED。
