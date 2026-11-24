---
type: 验证记录
阶段: R2-J
日期: 2026-11-24
状态: 10/10 执行；非真实用户确认
---

# R2-J · 10 个完整创作案例（第一批）

> [!important] 调用边界
> 这 10 个案例在**当前会话**内由同一模型执行：读方法 → 查叙事/元素/风格 → 读参考图/分析 → 给方案 → 写四类提示词。
> “测试确认”是**测试者模拟确认**，不是真实用户确认；不得写成用户已选。
> 没有真实图像生成，因此所有提示词状态是 `PROMPT_DESIGNED`，不是 `GENERATION_VERIFIED`。
> 检索日志：`reports/r2/case_retrieval.log`；知识卡：`50-knowledge-base/`。

## 通用读取

每个案例实际读取（或引用）：
`AI_KNOWLEDGE_GUIDE` → `SCRIPT_ANALYSIS_METHOD` → 对应叙事卡 1–2 张 →
对应元素卡 2–3 张 → 风格 dossier/媒介卡 → 参考图 2–4 张 → 图像分析（有则读）。

---

## Case 1 · 母亲失忆，海边旧屋

**输入**：母亲患失忆，儿子带她回海边旧屋；她把他认作已故的丈夫。

**叙事**：`narrative.memory` + `narrative.grief-loss`；核心不是“病”，是“同一个人被不同时间层占用”。

**元素**：`element.wet-in-wet`、`element.paper-fiber`、`element.negative-space`。

**候选**

1. **水彩（透明叠染 + 留白）**：记忆层用湿画法，现实层用干画法；纸白=海雾/空白。参考 `131338`、`131337`、`173965`。
2. **印象派（外光碎笔）**：用光斑/海水反光表现“记得的夏天”，但容易甜美。参考 `135382`、`128392`。
3. **拜占庭圣像（金底/正面）**：把母亲做成“被供奉的记忆”，风险是过度神圣化。参考 `168322`。

**测试确认（模拟）**：选 1，理由是“透明/留白”能同时容纳记忆与缺席；2 太甜，3 太宗教。

**人物**：`middle-aged son, short grey hair, weathered face, plain linen shirt, standing half in shadow, transparent watercolour layers, paper-white rim on shoulder, no hard outline`

**场景**：`old seaside house interior, faded wallpaper, salt-stained window, wet-in-wet sea light bleeding through the glass, large unpainted paper areas, dry-brush floorboards, muted ochre and grey-blue`

**道具/动物**：`two chipped teacups on a worn table, one filled one empty, transparent washes, paper fibre, soft shadow, no photoreal ceramic gloss`

**视频**：`10s, locked-off medium shot; sea light moves across the wall; the mother's face stays sharp while the room's edges bloom and dissolve; one slow push-in; no fast cuts; sound of gulls and a kettle`

**一致性**：三组都保留“透明叠染 + 纸白 + 软边”，没有切换成写实 3D。
**人名审计**：无艺术家/导演/电影名。✅

---

## Case 2 · 废土修道院，修士维护会做梦的 AI

**输入**：废土修道院里，最后一名修士维护一台会做梦的 AI。

**叙事**：`narrative.sacred` + `narrative.alienation-identity`；核心是“信仰的容器坏了，但仪式还在”。

**元素**：`element.chiaroscuro`、`element.granulation`、`element.film-grain`。

**候选**

1. **拜占庭圣像（金底/正面/龟裂）**：把 AI 做成“新的圣像”，金箔剥落、线路外露。参考 `168322`、`283088`、`126030`。
2. **巴洛克（硬光/暗部/材料）**：修士被一束光审问，AI 在暗部。参考 `148758`、`128842`、`149107`。
3. **黑色电影（低调/硬光）**：更都市/调查，弱化“神圣”。参考无本地图，标知识缺口。

**测试确认（模拟）**：选 1，理由是“金底/龟裂/正面”能把 AI 变成祭坛对象；2 更戏剧但容易变成普通暗调科幻。

**人物**：`last monk, shaved head, soot-stained robe, holding a cracked gold-leaf panel, frontal iconic pose, gold ground flaking to reveal circuitry, mineral pigment, no natural light`

**场景**：`abandoned monastery nave, gold mosaic falling away to expose cables, dust in a single shaft of light, flat reverse perspective, cracked tempera surface, ochre and oxidized blue`

**道具/动物**：`AI core shaped like a reliquary, gold leaf over black glass, hairline cracks, faint warm glow at the seams, no glossy sci-fi chrome`

**视频**：`10s, slow frontal push; dust drifts through one shaft; gold flakes fall; the AI's seams glow once; camera never orbits; sound of low chant and electrical hum`

**一致性**：金底/正面/龟裂/矿物色贯穿三组；没有变成写实赛博。
**人名审计**：无。✅

---

## Case 3 · 雨夜，有人每天把伞放回门口

**输入**：雨夜，女人发现有人每天把她的伞放回门口。

**叙事**：`narrative.loneliness` + `narrative.trauma-flashback`；核心是“日常被看不见的人介入”。

**元素**：`element.low-key`、`element.film-grain`、`element.diagonal-composition`。

**候选**

1. **巴洛克低调光（硬光/暗部/门框）**：把门口拍成小舞台；伞是唯一亮物。参考 `128842`、`148758`。
2. **黑色电影**：最贴类型，但本库 0 张参考图，只能作为方向。
3. **印象派雨窗**：更柔/更记忆，弱化悬疑。参考 `135382`。

**测试确认（模拟）**：选 1 + 黑色电影构图（复合），理由是能用现有图验证硬光/门框/暗部；2 暂缺图。

**人物**：`woman in a wet trench coat, standing just inside a dark doorway, face half-lit by a streetlamp, hard shadow of the doorframe across her body, no fill light`

**场景**：`narrow apartment entrance at night, wet umbrella leaning against the wall, single sodium streetlamp from screen left, deep shadows, rain streaks, worn paint, film grain`

**道具/动物**：`black folding umbrella, water beads, one broken rib, standing in a pool of reflected amber light, hard highlight on the metal tip, everything else in shadow`

**视频**：`10s, static wide of the doorway; rain falls; the umbrella is already there; a shadow passes at the edge of frame; the woman enters and stops; no cut, no music, only rain`

**一致性**：硬光/门框/暗部/雨的反光贯穿；没有变成明亮都市。
**人名审计**：无。✅

---

## Case 4 · 怕黑的小熊第一次独自睡觉

**输入**：儿童绘本，怕黑的小熊第一次独自睡觉。

**叙事**：`narrative.loneliness` + `narrative.dream`；恐惧不是怪物，是“房间变大”。

**元素**：`element.wet-in-wet`、`element.paper-fiber`、`element.negative-space`。

**候选**

1. **水彩（软边/纸白/暖夜）**：黑暗用透明蓝紫，不用黑；留白=月光。参考 `173965`、`172894`。
2. **浮世绘（平面/留白/装饰）**：更图形化，但可能太“日本”。
3. **剪纸（分层/剪影）**：怕黑的剪影很贴，但本库缺参考图。

**测试确认（模拟）**：选 1；理由是透明暗部不吓人，纸白能保留“安全的光”。

**人物**：`small round bear cub in a cotton nightshirt, sitting up in bed, ears lowered, transparent blue-violet shadow around the bed, paper-white moonlight on the blanket, soft wet edges, no black outline`

**场景**：`child's bedroom at night, bed like a small island, walls dissolving into soft indigo washes, one window with paper-white moon, dry-brush floor, no hard perspective`

**道具/动物**：`a worn stuffed rabbit on the pillow, one button eye, soft grey-brown washes, paper fibre, gentle shadow, no plastic toy gloss`

**视频**：`8s, slow lateral drift; the room's dark corners bloom softly; the moon patch moves; the bear's eyes close; no jump scare; lullaby hum`

**一致性**：透明暗部/纸白/软边贯穿；没有变成 3D 卡通。
**人名审计**：无。✅

---

## Case 5 · 精卫填海

**输入**：少女溺亡化为鸟，衔石填海。

**叙事**：`narrative.sacred` + `narrative.grief-loss`；核心是“身体消失，意志留下”。

**元素**：`element.unclosed-contour`、`element.wet-in-wet`、`element.granulation`。

**候选**

1. **水墨（墨色/留白/书写性）**：鸟/石/海用墨的浓淡；留白是海。参考 `145430`、`143462`。
2. **浮世绘（平面/装饰/波浪）**：更适合“海”的图形化，但容易变成日本风。参考 `152481`。
3. **拜占庭（金底/圣像）**：把少女做成圣徒，风险是过度宗教。

**测试确认（模拟）**：选 1；理由是“墨的浓淡 + 留白”能同时表达身体消散与海的无边。

**人物**：`girl turning into a bird, half-formed face and wing, ink wash, wet brush dissolving the shoulder, dry brush for feathers, no outline, vast unpainted sea`

**场景**：`grey sea and sky as one empty silk ground, a few dark ink waves, a small bird carrying a stone, huge negative space, no horizon line, mineral granulation`

**道具/动物**：`a small stone in a bird's beak, dark ink, dry-brush texture, one pale highlight, surrounded by empty paper, no photoreal feather detail`

**视频**：`12s, slow horizontal scroll; ink bleeds into the sea; the bird flies once across the empty silk; stones fall; no 3D camera; sound of wind and water`

**一致性**：墨色/留白/书写性贯穿；没有变成彩色奇幻。
**人名审计**：无。✅

---

## Case 6 · 老宅墙壁里的呼吸声

**输入**：老宅墙壁里传来呼吸声，只有孩子听见。

**叙事**：`narrative.trauma-flashback` + `narrative.sacred`（恐惧的神圣化）；核心是“房子像活物”。

**元素**：`element.chiaroscuro`、`element.film-grain`、`element.rim-light`。

**候选**

1. **巴洛克（硬光/暗部/材料）**：墙壁的裂缝/织物/灰尘被一束光切出。参考 `149107`、`128842`。
2. **黑色电影**：更类型化，但缺图。
3. **水墨**：用墨的渗化表现“呼吸”，但容易太诗意。

**测试确认（模拟）**：选 1；理由是材料感/暗部能承载“房子在呼吸”的恐怖。

**人物**：`child standing barefoot in a dark hallway, ear against the wall, face lit by a thin hard light from a doorway, most of the body in shadow, no fill`

**场景**：`old house interior, peeling wallpaper, hairline cracks like veins, dust in a hard shaft, deep brown-black shadows, one cold blue rim on the wall, film grain`

**道具/动物**：`a small toy horse on the floor, chipped paint, one hard highlight on its flank, surrounded by deep shadow, dust, no glossy plastic`

**视频**：`10s, static close-up of the wall; dust moves with a slow breath; the child's eye enters frame; the wall's crack opens a millimetre; no cut; low sub-bass`

**一致性**：硬光/暗部/材料/冷边缘贯穿；没有变成 jump scare 特效。
**人名审计**：无。✅

---

## Case 7 · 剪纸人物走进实拍老城

**输入**：剪纸人物走进实拍老城，寻找消失的戏台。

**叙事**：`narrative.memory` + `narrative.alienation-identity`；核心是“平面的人进入有纵深的世界”。

**元素**：`element.flat-plane`、`element.paper-fiber`、`element.rim-light`。

**候选**

1. **剪纸 + 实拍复合**：纸偶/剪口/真实阴影；参考缺（BLOCKED）。
2. **拼贴**：材料断裂/旧照片；参考缺。
3. **浮世绘平面 + 实拍**：平面色块与真实空间对撞；参考 `152481`。

**测试确认（模拟）**：选 1，但标 **REFERENCE_BLOCKED**：本库无合法剪纸动画参考图；只能给设计，不能给“有图依据”的方案。

**人物**：`flat jointed paper cut-out of a young woman, visible scissor edges, red paper coat, no facial modelling, real cast shadow on a stone street`

**场景**：`live-action old town street, wet flagstones, real perspective, a paper theatre at the end, the cut-out stands in front of it, hard afternoon sun, real shadow`

**道具/动物**：`paper cut-out theatre ticket, fibres, cut edge, held by a paper hand, real shadow on the ground, no 3D gloss`

**视频**：`10s, handheld live-action street; the paper figure moves in slight stop-motion steps; its shadow stays real; the camera pans to the empty theatre; no CGI smoothness`

**一致性**：平面/剪口/真实阴影贯穿；但参考图 0，方案标“设计待验证”。
**人名审计**：无。✅

---

## Case 8 · 三渲二赛博少女奔跑

**输入**：赛博都市，少女奔跑，二维质感、三维运镜。

**叙事**：`narrative.alienation-identity`；核心是“人被城市的速度推着走”。

**元素**：`element.flat-plane`、`element.rim-light`、`element.film-grain`。

**候选**

1. **三渲二 + 浮世绘平面**：三维镜头 + 二维色阶/描边；参考缺（BLOCKED）。
2. **赛博朋克概念图**：氛围对，但本库 0 图。
3. **印象派速度**：碎笔/光斑，但不适合赛博。

**测试确认（模拟）**：选 1，标 **REFERENCE_BLOCKED**；只能给技术设计，不能给图像依据。

**人物**：`teenage girl running, 3D geometry with 2D cel shading, two hard tonal steps on skin, thin outer contour, flat magenta and cyan hair highlight, no photoreal skin`

**场景**：`cyber city street, 3D camera with 2D flat colour planes, hard-edged neon blocks, no soft GI, limited frame rate, speed lines as flat graphic strokes`

**道具/动物**：`a floating drone, 3D shape with flat 2D shading, hard outline, two colour steps, no glossy PBR, graphic shadow`

**视频**：`10s, low tracking shot; 3D camera moves fast, character animated on 12fps; flat colour shadows; one speed-line frame; no motion blur, no photoreal GI`

**一致性**：色阶/描边/有限帧率贯穿；但参考图 0。
**人名审计**：无。✅

---

## Case 9 · 城中村早餐摊母女

**输入**：凌晨四点，城中村早餐摊，母女开工。

**叙事**：`narrative.grief-loss` + `narrative.loneliness`；核心是“日常劳动里的相依”。

**元素**：`element.wet-in-wet`、`element.dry-brush`、`element.paper-fiber`。

**候选**

1. **印象派外光**：蒸汽/灯泡/湿地面；参考 `135382`、`128392`、`121188`。
2. **水彩**：更轻/更记忆；参考 `131337`、`173965`。
3. **巴洛克**：把摊子拍成祭坛，风险是过度戏剧。

**测试确认（模拟）**：选 1；理由是外光碎笔能同时给“蒸汽/油光/凌晨的蓝”。

**人物**：`mother and daughter in aprons, steam between them, faces lit by a single warm bulb, broken brushwork on skin and cloth, cool blue dawn behind, no hard outline`

**场景**：`street breakfast stall before dawn, steamer baskets, wet asphalt reflecting a warm bulb, blue-grey sky, broken brushstrokes, cropped composition, no studio light`

**道具/动物**：`steaming bamboo basket, translucent steam, worn metal counter, warm highlight on the rim, cool blue shadow, visible brushwork, no glossy 3D`

**视频**：`10s, handheld medium shot; steam rises; the bulb flickers once; the daughter wipes the counter; dawn shifts from blue to grey; no fast cuts`

**一致性**：碎笔/冷暖/蒸汽贯穿；没有变成美食广告。
**人名审计**：无。✅

---

## Case 10 · 麦克白夫人梦游洗手

**输入**：舞台影像，麦克白夫人梦游洗手，投影与真人同台。

**叙事**：`narrative.trauma-flashback` + `narrative.sacred`；核心是“罪无法洗掉”。

**元素**：`element.chiaroscuro`、`element.rim-light`、`element.diagonal-composition`。

**候选**

1. **巴洛克（硬光/暗部/手）**：手是事件核心；参考 `148758`、`128842`。
2. **拜占庭（金底/圣像）**：把罪做成圣像，风险是过度装饰。
3. **黑色电影**：更现代/心理，但缺图。

**测试确认（模拟）**：选 1；理由是硬光把“手”从黑暗里切出来，和舞台投影天然兼容。

**人物**：`woman in a plain white nightgown, walking in her sleep, hands held in front of her, one hard light from stage left, most of the stage in shadow, projected bloodstain on the wall`

**场景**：`bare stage, black cyclorama, a single hard spotlight, projected red stain spreading on the wall, deep shadows, diagonal beam, no natural light`

**道具/动物**：`a small basin and a white towel, hard highlight on the porcelain rim, red stain on the towel, deep shadow, no glossy commercial product`

**视频**：`12s, slow dolly-in; the projected stain grows; her hands rub; the light narrows to a slit; no cut; sound of water and a low drone`

**一致性**：硬光/手/暗部/投影贯穿；没有变成恐怖片血浆。
**人名审计**：无。✅

---

## 汇总（严格口径）

| 项 | 结果 |
|---|---|
| 执行案例 | 10 |
| 有参考图依据的方案 | 8/10（Case 7/8 为 REFERENCE_BLOCKED） |
| 首选方案视觉上成立（测试者判断） | 8/10 |
| 提示词含艺术家/导演/电影名 | 0/10 |
| 生成验证 | 0/10（NOT_RUN） |
| 真实用户确认 | 0/10（模拟） |
| 独立审计 | 无（同一会话） |

> 这不是“系统已通过验收”，而是“10 个案例的文本级调用记录”。
> 真实生成、独立审计、真实用户确认仍未完成。
