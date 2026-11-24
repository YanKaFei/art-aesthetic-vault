---
type: 验证记录
阶段: R7-I
日期: 2026-11-24
状态: 5/5 同会话开发验证；非独立
---

# R7-I · 5 个完整短剧本开发验证

> 每个剧本实际读取知识卡；测试确认是模拟，不是用户确认。无生成。

## 剧本 1《纸人回城》

**故事**：剪纸人阿纸从戏台走出，进入实拍老城寻找消失的戏台；她遇到一个老放映员，最后发现戏台被拆，只剩一面白墙。她把自己贴回墙上，成为新的戏台。两个空间：老城街道/废弃戏台。情绪：好奇→失落→安静。

**检索**：`medium.papercut`、`technique.papercut-animation`、`element.material-layering`、`narrative.memory`、`composite.papercut-liveaction`、`desc.ink-line-watercolour`。

**候选**

1. 剪纸+实拍（COMPOSITE，材料证据强，运动证据弱）。
2. 水墨+剪影（墨/留白，弱化纸材质）。
3. 上海月份牌+实拍（复古城市，但纸感弱）。

**测试确认（模拟）**：选 1，标 `COMPOSITE_DESIGNED`；运动部分用 DIDACTIC `motion.papercut-layer`。

**人物**：`flat jointed paper cut-out woman, red paper coat, visible scissor edge, real cast shadow`
**场景**：`live-action old street, wet stone, paper theatre at the end, real perspective`
**道具**：`paper theatre ticket, fibres, cut edge, real shadow`
**视频**：`slight stop-motion stutter, paper shadow stays real, no CGI smoothness`

**审计**：使用新增剪纸/复合/动态教学知识；无真实剪纸动画代表图，标 GAP。

## 剧本 2《清线夜班》

**故事**：未来城市清洁工在巨型建筑间夜班，发现城市广告屏在播放他童年的家。他走进屏幕，回到一间纸一样的房间。空间：清线科幻街道/巨型中庭。情绪：麻木→好奇→脆弱。

**检索**：`desc.clean-sci-fi`、`element.giant-scale`、`narrative.memory`、`style.impressionism`（童年暖光）、`composite.particle-pigment`。

**候选**

1. 清线科幻（平涂/银蓝/几何，强）。
2. 巴洛克巨物光（戏剧，太重）。
3. 水彩记忆（柔，缺科幻）。

**测试确认（模拟）**：选 1，记忆段用 3 的水彩软边作为“插入层”。

**人物**：`clean-line sci-fi cleaner, silver-blue suit, thin outline, flat pale colour`
**场景**：`giant geometric atrium, flat colour planes, hard-edged shadows, no GI`
**道具**：`a small paper photograph, flat colour, thin outline, no gloss`
**视频**：`12fps feel, slow lateral camera, flat colour, hard shadow`

**审计**：清线卡为单样本 C；巨物/记忆有元素支持；无生成。

## 剧本 3《焦虑便利店》

**故事**：夜班店员在便利店反复整理货架；顾客一个个变成模糊的线团。她试图擦掉监控里的自己。空间：便利店/后仓。情绪：焦虑→崩溃→空白。

**检索**：`desc.anxious-line`、`narrative.anxiety`、`element.hand-tremor`、`element.compressed-space`、`style.expressionism`（理论）。

**候选**

1. 焦虑线描（抖线/密集短线，强）。
2. 表现主义（理论，无图）。
3. 黑色电影低调（有巴洛克图，但无线条）。

**测试确认（模拟）**：选 1；表现主义只作理论补充。

**人物**：`jittery dense ink line, wide eyes,便利店 uniform, hand-lettered name tag`
**场景**：`convenience store at night, fluorescent light, compressed shelves, scratchy line`
**道具**：`a price gun, shaky outline, white ground, black line`
**视频**：`hand-drawn boil, 12fps, static wide, lines multiplying`

**审计**：焦虑线描有单样本；无跨主体/生成。

## 剧本 4《上海回信》

**故事**：1940 年代上海，女儿替不识字的母亲写信给远行父亲；每封信都被退回。多年后，女儿在旧月份牌背面发现母亲画的家。空间：弄堂/照相馆/码头。情绪：等待→失望→温柔。

**检索**：`desc.shanghai-poster`、`style.realism`、`narrative.grief-loss`、`element.paper-fiber`、`medium.watercolor`。

**候选**

1. 上海月份牌（暖色/旗袍/柔光，强）。
2. 现实主义（8 图，社会场景，强）。
3. 水彩（信纸/褪色，柔）。

**测试确认（模拟）**：选 1 为主，2 的弄堂场景作空间参考，3 作信件插入。

**人物**：`Shanghai calendar poster woman, qipao, warm retro colour, soft light`
**场景**：`old Shanghai lane, warm ochre, soft focus, period signage`
**道具**：`a returned letter, paper fibre, faded ink, warm light`
**视频**：`slow push, warm lamp, paper texture, no modern gloss`

**审计**：月份牌为单样本；现实主义 8 图；无水彩生成。

## 剧本 5《月下宫》

**故事**：少女为寻找亡母进入月下宫；宫殿由纸、木、灯构成，每走一层就失去一段记忆。最后她在最高层看见母亲，但选择带着空白离开。空间：宫门/回廊/月台。情绪：敬畏→恐惧→释然。

**检索**：`desc.guochao-architecture`、`narrative.sacred`、`narrative.grief-loss`、`element.volumetric-light`、`style.byzantine`（金底/正面）。

**候选**

1. 国潮建筑（粉紫/月/对称，强）。
2. 拜占庭金底（神圣，但有图）。
3. 水墨留白（空，但弱建筑）。

**测试确认（模拟）**：选 1 为主，2 的金底/正面用于母亲显影。

**人物**：`girl in Chinese fantasy costume, pink-violet moonlight, symmetrical composition`
**场景**：`Chinese fantasy palace, pink-violet clouds, moon, symmetrical gate`
**道具**：`a paper lantern, gold line, soft glow, flat colour`
**视频**：`slow symmetrical push, lantern glow, no fast cuts`

**审计**：国潮建筑为单样本；拜占庭有 4 图；无生成。

## 汇总

| 项 | 结果 |
|---|---|
| 剧本 | 5 |
| 使用新增描述性风格 | 5/5 |
| 使用新增复合/动态知识 | 3/5 |
| 只看旧 6 风格 | 0/5 |
| 真实用户确认 | 0 |
| 生成验证 | 0 |
| 独立会话 | BLOCKED |
