---
type: 审计报告
阶段: R3-11
日期: 2026-11-24
状态: 20 张抽样；非全量 421
---

# R3-11 · 分类抽样审计

> 只审了 20 张，不是 421 全量。抽样用于找“系统性错误”，不是给全库盖章。

| # | 卡 | 当前 style_type | 判断 | 问题 |
|---:|---|---|---|---|
| 1 | 巴洛克 | historical_movement | ✅ | — |
| 2 | 拜占庭艺术 | historical_movement | ❌ | 应为 regional_tradition（东罗马/东正教传统） |
| 3 | 浮世绘 | regional_tradition | ✅ | — |
| 4 | 黑色电影 | cinematic_style | ✅ | — |
| 5 | 赛博朋克 | descriptive_style | ✅ | — |
| 6 | 废土风 | descriptive_style | ✅ | — |
| 7 | 梦核 | descriptive_style | ✅ | — |
| 8 | Y2K | descriptive_style | ✅ | — |
| 9 | 像素艺术 | descriptive_style | ◐ | 更像 visual_language / medium |
| 10 | 数字艺术 | descriptive_style | ❌ | 太宽泛；应为 visual_language 或 medium |
| 11 | 90 年代复古动画 | technique | ◐ | 更像 descriptive_style（年代/趣味），不是技法 |
| 12 | 创作版画 | medium | ❌ | 是版画运动/技法（sōsaku-hanga），不是媒介 |
| 13 | 超现实摄影 | visual_language | ◐ | 可保留，但应加 technique 关联（物影/负感/多重曝光） |
| 14 | 时尚编辑摄影 | visual_language | ✅ | — |
| 15 | 照相写实主义 | historical_movement | ✅ | — |
| 16 | 超写实主义 | historical_movement | ✅ | — |
| 17 | 古典写实主义（当代） | historical_movement | ◐ | 当代运动，可保留但需 note |
| 18 | 社会主义现实主义 | historical_movement | ✅ | — |
| 19 | 原住民艺术 | regional_tradition | ✅ | — |
| 20 | 韩国民画 | regional_tradition | ✅ | — |

## 结论

- 抽样 20 张：明确错误 3（拜占庭/数字艺术/创作版画），可辩 4（像素/90s/超现实摄影/古典写实）。
- 错误集中在“时代/媒介/描述性风格”三者混用；
- 不批量改 421 张；下一批按“影响检索”优先修：
  1. 拜占庭 → regional_tradition；
  2. 创作版画 → technique（sōsaku-hanga）；
  3. 数字艺术 → visual_language；
  4. 90 年代复古动画 → descriptive_style；
- 每张修正写 `taxonomy_note`，保留原 ID。
