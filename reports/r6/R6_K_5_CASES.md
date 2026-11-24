---
type: 验证记录
阶段: R6-K
日期: 2026-11-24
状态: 5/5 同会话；无生成
---

# R6-K · 5 个缺口案例修复调用

> 只记录真实读取的知识 ID/参考图；不写“理想答案”冒充调用。
> 5 个案例仍没有本地代表图的风格，必须明确标 GAP/EXTERNAL。

## Case 1 · 剪纸人物走进实拍老城

**读取**：`technique.papercut-animation`、`medium.papercut`、`element.cut-edge`、`COMPOSITE_15_R6` #7、`R5_F_EXTERNAL_RESEARCH` F4。

**方案**

1. 静态剪纸+实拍（有材料知识，无运动证据）：`DIDACTIC`。
2. 纸偶+实拍（`COMPOSITE` #7）：角色/空间分工明确，但无本地图。
3. 剪影+实拍（`element.flat-silhouette`）：最省，但丢纸纤维。

**测试确认（模拟）**：选 2，标 `COMPOSITE_DESIGNED`；不声称有剪纸动画代表图。

**人物**：`flat jointed paper cut-out, visible scissor edge, red paper coat, real cast shadow on stone`
**场景**：`live-action old street, wet flagstones, paper theatre at the end, real perspective`
**道具**：`paper ticket with fibres, cut edge, real shadow`
**视频**：`slight stop-motion stutter, paper shadow stays real, no CGI smoothness`

**审计**：无本地剪纸运动证据；`GAP` 未完全解决。

## Case 2 · 三渲二赛博少女

**读取**：`technique.three-render-two`、`3d2d-vs-2d`、`element.flat-plane`、`R5_F_EXTERNAL_RESEARCH` F6。

**方案**

1. 3D 几何+色阶+描边（技法知识，无本地图）：`TECH_NOTE`。
2. 3D 邻近（Blender Wing It）→ 只能证明 3D 风格，不是 3R2。
3. 二维色块+伪 3D 镜头 → 不是三渲二。

**测试确认（模拟）**：选 1，标 `EXTERNAL_ONLY`；不拿 3D 静帧冒充 3R2。

**人物**：`3D geometry, two hard tonal steps, thin outer contour, flat magenta/cyan hair`
**场景**：`3D camera + 2D flat colour planes, hard neon blocks, no GI`
**道具**：`drone, 3D shape + flat shading, hard outline`
**视频**：`12fps character, free 3D camera, no motion blur`

**审计**：`GAP` 未解决；需要真实 3R2 连续帧/制作资料。

## Case 3 · 雨夜伞悬疑

**读取**：`style.film-noir`、`element.low-key`、`element.hard-shadow`、`style.baroque` 148758/128842。

**方案**

1. 巴洛克硬光+门框（有图）：可执行。
2. 黑色电影（历史类型）：无本地图，`EXTERNAL_ONLY`。
3. 水彩雨窗（135382）：柔，不够悬疑。

**测试确认（模拟）**：选 1，标“巴洛克光 + noir 构图”的复合。

**人物**：`woman in wet trench coat, face half-lit by streetlamp, hard doorframe shadow`
**场景**：`narrow entrance, wet umbrella, single sodium light, deep shadow, rain`
**道具**：`black umbrella, broken rib, amber reflection, hard highlight`
**视频**：`static wide, rain, shadow passes, no cut`

**审计**：有巴洛克图，但“黑色电影”本身仍 0 图；`PARTIAL`。

## Case 4 · 毛毡狐狸定格

**读取**：`technique.papercut-animation`、`medium.papercut`、`R5_F_EXTERNAL_RESEARCH` F7、`element.paper-fiber`。

**方案**

1. 毛毡材质+逐帧（材质知识，无运动证据）：`DIDACTIC`。
2. 剪纸/纸偶（`COMPOSITE` #7）：材料不同。
3. 纯 3D 毛毡渲染：不是定格。

**测试确认（模拟）**：选 1，标 `DIDACTIC`；不拿 poster/UI 证明运动。

**人物**：`felt fox, visible wool fibre, seam, slight frame-by-frame stutter`
**场景**：`miniature moss forest, practical light, shallow depth`
**道具**：`felt moon, thread, real shadow`
**视频**：`12fps, hand-adjusted puppet, no motion blur`

**审计**：`GAP` 未解决；无合法定格连续帧。

## Case 5 · 办公室变沙漠

**读取**：`narrative.absurdity`、`element.flat-plane`、`element.compressed-space`、`style.surrealism` EU 6。

**方案**

1. 超现实“不可能空间”（有 6 图）：沙漠进入会议室，尺度/材质错位。
2. 荒诞戏剧（冷面/对称）：更舞台，少梦。
3. 拼贴（无代表图）：`GAP`。

**测试确认（模拟）**：选 1（超现实空间），但保留“会议继续”的冷面。

**人物**：`office workers in suits, seated, sand entering the room, deadpan`
**场景**：`meeting room half-submerged in sand, impossible scale, cold blue`
**道具**：`laptop on sand, dust, flat light`
**视频**：`static wide, sand rises slowly, no one reacts`

**审计**：有超现实 6 图，`PARTIAL/PASS`。

## 汇总

| 案例 | 有本地代表图 | 结果 |
|---|---|---|
| 剪纸 | 0 | GAP/COMPOSITE |
| 3R2 | 0 | GAP/EXTERNAL |
| 黑色电影 | 0 | PARTIAL（借巴洛克） |
| 定格 | 0 | GAP/DIDACTIC |
| 荒诞空间 | 6（超现实） | PARTIAL/PASS |
| 真实生成 | 0 | NOT_RUN |
| 独立新会话 | 0 | BLOCKED |
