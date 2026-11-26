---
type: 验证记录
阶段: R8-D
日期: 2026-11-26
状态: 3/3 同会话开发验证；无生成
---

# 焦虑线描 · 3 个无风格名案例

## 案例 1 · 身体陌生感

**输入**：一个人物照镜子，觉得镜中身体不是自己的；两个空间：浴室/走廊。情绪：困惑→陌生→冷。

**实际检索**：`desc.anxious-line`、`ref.anxious.135772`（稀疏多重轮廓）、`ref.anxious.155952`（多重轮廓）、`element.unclosed-contour`、`narrative.alienation-identity`。

**候选**

1. `sparse_distorted_contour`：极细断续线/大留白，身体拉长；适合“陌生”而非“恐怖”。
2. `multiple_contour_litho`：多重轮廓/角状，适合“身体不对位”。
3. `charcoal_mass`：黑块太重，容易变压抑/恐怖。

**模拟确认**：选 1，镜中局部用 2 的多重轮廓。

**人物**：`standing figure, thin broken graphite contour, elongated proportion, multiple outline at shoulder, large paper negative space`
**场景**：`bathroom mirror, sparse line, one hard vertical, most paper white`
**道具**：`mirror frame, broken contour, single hatching patch`
**视频**：`static frame, line doubles at shoulder, no gore`

**审计**：使用 2 张核心参考；无生成；情绪靠留白/断线，不靠黑雾。

## 案例 2 · 房间越来越不稳

**输入**：同一间办公室保持不变，人物觉得墙/桌在挤压；空间：办公室/走廊。情绪：日常→压迫→失衡。

**实际检索**：`desc.anxious-line`、`ref.anxious.140070`（角状笔线/平面化）、`ref.anxious.138356`（炭黑块）、`element.compressed-space`、`element.warped-space`。

**候选**

1. `angular_brush`：粗短折线/重复方向，墙/桌角状，空间平面化；最贴合“空间不稳”。
2. `charcoal_mass`：黑块压迫，但人物会消失。
3. `woodcut_gouge`：黑白太硬，容易变恐怖。

**模拟确认**：选 1，暗角用 2 的炭黑块。

**人物**：`office worker, angular brush contour, repeated short strokes, compressed perspective`
**场景**：`same office, wall/desk edges angular, repeated directional lines, flat depth`
**道具**：`desk lamp, thick angular line, black shadow mass`
**视频**：`fixed camera, wall lines multiply slowly, desk edges tilt, no camera shake`

**审计**：空间不稳靠线方向/压缩，不靠模糊；无生成。

## 案例 3 · 荒诞喜剧，不恐怖

**输入**：办公室职员动作夸张，线条不稳，但整体是冷面喜剧；空间：会议室/走廊。情绪：荒诞→好笑→尴尬。

**实际检索**：`narrative.absurdity`、`desc.anxious-line`、`ref.anxious.155952`（黄纸多重轮廓）、`technique.comic-line`、`element.exaggerated-proportion`。

**候选**

1. `multiple_contour_litho`：黄纸/多重轮廓，线不稳但底色暖；适合冷面荒诞。
2. `woodcut_gouge`：黑白高对比，容易恐怖。
3. `sparse_distorted_contour`：太安静，不够喜剧。

**模拟确认**：选 1；禁用黑雾/血迹/低-key。

**人物**：`office worker, multiple overlapping contour, angular elbow, yellow paper ground, deadpan face`
**场景**：`meeting room, off-register line, pale yellow paper, no dark shadow`
**道具**：`coffee cup, shaky double contour, yellow paper`
**视频**：`static wide, exaggerated arm, line doubles, no horror lighting`

**审计**：线条不稳≠恐怖；靠暖纸/冷面/日常道具反向控制。

## 汇总

| 案例 | 选择 | 与剧情关系 |
|---|---|---|
| 身体陌生 | sparse + multiple | 断线/多重=身体不对位 |
| 空间不稳 | angular + charcoal | 角线/压缩=空间挤压 |
| 荒诞喜剧 | multiple contour + 黄纸 | 线不稳但暖底/冷面=荒诞非恐怖 |

同会话；无独立；无生成。
