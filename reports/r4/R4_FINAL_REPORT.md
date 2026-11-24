---
type: 交付报告
阶段: R4
日期: 2026-11-24
状态: 新增 105 图；18 张完成观察；7 个无图风格仅 1 个取得代表图
---

# R4 最终报告

> [!important] 先看实际新增
> 本轮新增 **105 张唯一图片**（全部有来源/许可/SHA-256），新增 **87 张 Reference 卡**；
> 其中 **18 张完成 OBSERVED**，18 张有 five-in-one 提示词。
> 七种无图风格里，只有 **超现实主义**取得 6 张代表候选；
> 拼贴、剪纸、漫画、形而上、黑色电影、三渲二仍没有足够的代表图。
> 没有 Motion Reference Card，没有局部裁切，没有重跑 20 组，没有真实生成。

## 一、视觉资料新增

| 项 | 数值 |
|---|---:|
| 新增图片文件 | **105** |
| 新增唯一 SHA-256 | **105** |
| 新增 Reference 卡 | **87** |
| 新增 OBSERVED | **18** |
| 新增 Prompt 卡 | **18** |
| 全库 Reference | **136** |
| 全库 OBSERVED | **67** |
| 全库 Prompt 卡 | **71** |
| 新来源 | CMA、Europeana（稳定）；NGA、Blender、Morevna（部分） |

## 二、渠道测试

| 渠道 | 状态 |
|---|---|
| Cleveland Museum of Art | **PASS** |
| Europeana | **PASS**（`api2demo`，`TYPE:IMAGE` + `reusability=open`） |
| NGA GitHub + IIIF | **PARTIAL**（图片可下，objects CSV 超时） |
| Smithsonian DEMO_KEY | **METADATA_ONLY**（多为图书馆记录） |
| Blender Studio | **PASS**（静态，CC-BY-4.0） |
| Morevna | **PARTIAL**（poster/UI 截图，无视频） |
| LOC / Openverse / DCM / IA | **BLOCKED** |
| NYPL | **KEY_REQUIRED** |
| Met / AIC / Wikimedia 图片 | **IMAGE_BLOCKED** |

详见 `reports/r4/R4B_SOURCE_MATRIX.md`。

## 三、七种无图风格

| 风格 | 新增 | 代表 | OBSERVED | 判定 |
|---|---:|---:|---:|---|
| 超现实主义 | 9 | **6** | 6 | **PARTIAL/PASS**（有代表图，未完成 S5） |
| 拼贴 | 8 | 0 | 0 | **FAIL**（查询混入素描/照片） |
| 剪纸（静态） | 8 | 0 | 0 | **FAIL**（仅少量剪纸） |
| 漫画线描 | 8 | 0 | 0 | **FAIL**（16–18 世纪版画，不是漫画） |
| 形而上绘画 | 0 | 0 | 0 | **FAIL** |
| 黑色电影 | 0 | 0 | 0 | **BLOCKED**（无合法片源） |
| 三渲二 | 2 | 0 | 0 | **BLOCKED**（只有 3D 邻近静帧） |
| 定格动画 | 6 | 0 | 0 | **BLOCKED**（只有 poster/UI） |

> 不能把这 105 张都算“已解决 7 个缺口”。真正取得代表图的只有超现实主义。

## 四、首批 12 种现状

| # | 单元 | 现有图 | 代表 | OBSERVED | five-in-one |
|---:|---|---:|---:|---:|---:|
| 1 | 巴洛克 | 16 | 15 | 6 | 5 |
| 2 | 印象派 | 16 | 12 | 4 | 4 |
| 3 | 水彩湿画法 | 16 | 16 | 5 | 5 |
| 4 | 浮世绘 | 16 | 11 | 7 | 7 |
| 5 | 漫画线描 | 8 | 0 | 0 | 0 |
| 6 | 超现实主义 | 9 | 6 | 6 | 6 |
| 7 | 形而上 | 0 | 0 | 0 | 0 |
| 8 | 剪纸动画 | 8 | 0 | 0 | 0 |
| 9 | 拼贴 | 8 | 0 | 0 | 0 |
| 10 | 黑色电影 | 0 | 0 | 0 | 0 |
| 11 | 三渲二 | 2 | 0 | 0 | 0 |
| 12 | 拜占庭 | 8 | 7 | 1 | 1 |

> 只有 5/12 有可用的“代表图 + 观察 + 提示词”组合；
> 7/12 仍缺代表图。S7/S8 仍为 0。

## 五、AI 实际多学了什么

1. **超现实**：巨大手臂/不可能尺度、生物形态、非连续空间、眼球/细胞母题；
2. **巴洛克变体**：Danaë 的金光、Ribera 的暗背景老者、Velázquez 的全身边缘、Dolci 的圣家庭暖光；
3. **水彩变体**：Homer 的鱼/湿画、Demuth 的蓝色水手/淡彩、Palmer 的金色日落、Burchfield 的装饰山坡；
4. **浮世绘变体**：广重雨桥/雪/月，北斋赤富士/雪中人物，平面/斜线/色版；
5. **渠道知识**：Europeana 的 `rights` 必须逐条看，NGA 图片可下但元数据不完整，LOC/Openverse 当前不可用。

## 六、未完成 / 阻断

1. 105 张里只有 **18 张 OBSERVED**；87 张仍 pending；
2. 拼贴/剪纸/漫画/形而上/黑色电影/三渲二/定格仍缺代表图；
3. **Motion Reference Card = 0**；没有合法视频/连续帧；
4. 视觉元素局部裁切 = 0；60 张元素卡仍缺直接证据；
5. 20 组配对 **NOT_RUN**；
6. 新 DSH 会话 Skill 验收 **BLOCKED**；
7. 真实生成 **NOT_RUN**；
8. 第二批 18 种 **NOT_RUN**。

## 七、Gate 状态

| Gate | 状态 | 说明 |
|---|---|---|
| 01 新渠道实测 | **PASS** | CMA/Europeana 稳定 |
| 02 新增 100 图 | **PASS** | 105 唯一图 |
| 03 七种无图风格 | **PARTIAL** | 1/7 有代表图 |
| 04 定格动态资料 | **FAIL** | 无视频/连续帧 |
| 05 12 种综合描述 | **PARTIAL** | 5 有证据，7 缺图 |
| 06 新图观察+提示词 | **PARTIAL** | 18/105 |
| 07 元素视觉证据 | **FAIL** | 0 裁切/0 直接证据 |
| 08 影视片段卡 | **FAIL** | 0 |
| 09 20 组复核 | **NOT_RUN** | — |
| 10 第二批 18 种 | **NOT_RUN** | — |

## 八、下一批入口

1. 先把 105 张中已入库的 87 张按 8 张/批补 OBSERVED，优先 18 张已开始的风格；
2. Europeana 继续用 `collage/papercut/comic strip` + `TYPE:IMAGE&reusability=open`，只收真正匹配的；
3. 为黑色电影/定格/三渲二找 CC-BY/PD 视频或技术演示，建立 Motion Reference Card，不拿静帧冒充动态；
4. 用已有 18 张观察做 12 个元素的局部裁切（记录原图/坐标/派生）；
5. 有生成服务后再跑 20 组与 S8。

> 本轮没有把 105 张“下载”说成 105 张“研究”，
> 也没有把 6 张超现实代表图说成“七种缺口全部解决”。

---

## R5-00 更正

R4 的“105 张”包含 14 张 contact sheet；实际新增作品图 **91 张**，
Reference 卡 **91 张**（补登 4 张 artnouveau2）。全库 Reference **140**，
OBSERVED **67**，pending **73**。以 `reports/r5/R5_00_CONSISTENCY.md` 为准。
