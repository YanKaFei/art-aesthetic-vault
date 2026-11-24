---
type: 交付报告
阶段: R6
日期: 2026-11-24
状态: 69 pending 全部处理；6 个第二批；15 手绘；30 电影帧；6 缺口仍在
---

# R6 最终报告

> [!important] 先看实质增长
> **69 张 pending 全部有了处理结果**：34 张完成 OBSERVED + five-in-one，35 张分流（3 候选/11 相邻/21 拒收）。
> 全库 **136 Reference / 101 OBSERVED / 35 分流 / 105 Prompt 卡（覆盖 101 图）**。
> 新增 6 个第二批风格卡、18 个变体、15 个复合方向、14 个旧手绘研究、30 个电影帧分析。
> 6 个困难风格仍无本地代表图；真实生成仍 0。

## 一、统计修正

- R5-00 的 4 张 `artnouveau2` 是重复图，已删；
- 新增作品图 **87**，新增 Reference **87**，全库 **136**；
- OBSERVED **101**，分流 **35**，pending **0**；
- Prompt 卡 **105**，覆盖独立图 **101**。

详见 `reports/r6/R6_00_CONSISTENCY.md`。

## 二、R6-A：69 张 pending 全部处理

| 结果 | 数量 |
|---|---:|
| OBSERVED + Prompt | **34** |
| CANDIDATE | 3 |
| ADJACENT | 11 |
| REJECTED | 21 |
| 无法读取 | 0 |

34 张分布：Baroque 4、Impressionism 8、Watercolor 4、Ukiyo-e 4、Byzantine 4、Realism 8、Romanticism 2。
35 张分流：collage 8、papercut 8、comic 8、3D 2、cutout 6、surrealism CMA 3。

详见 `reports/r6/R6_A_TRIAGE.md`。

## 三、R6-B：旧手绘 15 个研究

`50-knowledge-base/17-artists/旧手绘15研究.md`：

- 14/15 有真实观察，1 张（048）空图/无法读取；
- 覆盖：细线肖像、报纸漫画、钢笔恶趣味、焦虑线、极简对话、民俗、钢笔淡彩、拼贴纸感、清线科幻、墨线水彩、北欧细线、原生艺术、波普社论、复古广告；
- 每个有：观察、特征、纯提示词、对比。

局限：这些是 `descriptive_style`，不是历史流派；未做跨主体/生成验证。

## 四、R6-C：旧电影 30 帧

`50-knowledge-base/09-film-visual/旧电影30帧研究.md`：

- 30 帧，来自 30 个不同片目，避免同片重复；
- 每帧记录：画面、光/色、空间/构图、可迁移视觉知识；
- 覆盖：低调/高调、硬光/柔光、暖/冷、封闭/开阔、框架/平面；
- 明确“静态帧不证明运动”；版权仍属原片方，不发布。

局限：只读取静态帧；没有 Motion Reference Card。

## 五、R6-D：第二批 6 种

| 风格 | 证据 | 等级 | 说明 |
|---|---|---|---|
| Realism | 8 张 OBSERVED | **E3/B** | 美国现实主义/风俗/肖像 |
| Art Nouveau | 5 张 OBSERVED | **E3/B** | 曲线/平涂/植物/海报 |
| Post-Impressionism | 4 张相邻/代表 | **E2/C** | Van Gogh/Gauguin/Cezanne/Hayet |
| Romanticism | 2 张（1 核心） | **E1/D** | 低于 3 张门槛 |
| Expressionism | 0 | **E1/D** | 只有理论 |
| Tonalism | 0 | **E1/D** | 只有理论 |

3 个有证据、3 个理论级。没有把理论卡冒充完成。

## 六、R6-F/G：变体与复合

- `_R6_STYLE_VARIANTS.md`：6 种风格 × 3–5 变体，共 **18** 个，每个有证据图/提示词；
- `COMPOSITE_15_R6.md`：**15** 个复合方向，每个说明造型/线/色/材质/光/空间/动态分工与冲突；
- 全部 `COMPOSITE_DESIGNED` / `PROMPT_DESIGNED`；
- 没有组合生成验证。

## 七、R6-E：六种困难风格

仍无本地代表图：
- 漫画：Little Nemo 外部索引；
- 拼贴：Schwitters 外部索引；
- 形而上：De Chirico 外部索引；
- 剪纸：Edouart/Rijksmuseum 外部索引；
- 黑色电影：The Hitch-Hiker，LOC 403；
- 三渲二：Wing It! 制作文档；
- 定格：BLOCKED。

没有伪造本地观察。

## 八、R6-K：5 个缺口案例

`reports/r6/R6_K_5_CASES.md`：

| 案例 | 结果 |
|---|---|
| 剪纸+实拍 | GAP/COMPOSITE |
| 三渲二 | GAP/EXTERNAL |
| 黑色电影 | PARTIAL（借巴洛克光） |
| 定格 | GAP/DIDACTIC |
| 办公室变沙漠 | PARTIAL/PASS（超现实 6 图） |

真实生成 0；独立新会话 BLOCKED。

## 九、Gate

| Gate | 状态 |
|---|---|
| 01 统计一致性 | **PASS** |
| 02 旧库权利分层 | **PASS**（R5） |
| 03 旧手绘激活 | **PARTIAL**（14/15，未 50） |
| 04 旧电影激活 | **PARTIAL**（30/100，静态） |
| 05 未观察参考处理 | **PASS**（69/69 有结果） |
| 06 缺失风格代表图 | **FAIL**（6 个仍 0） |
| 07 元素直接证据 | **PARTIAL**（10/60） |
| 08 多图综合 | **PARTIAL**（6 种文本） |
| 09 风格变体 | **PARTIAL**（18 条） |
| 10 提示词辨识 | **PARTIAL**（R5 10/10 同会话） |
| 11 20 组复核 | **PARTIAL**（R5 15/20，5 GAP） |
| 12 第二批 | **PARTIAL**（6 张卡，3 有证据） |

## 十、AI 现在能做到什么

- **能推荐**：巴洛克、印象派、水彩、浮世绘、拜占庭、超现实主义、现实主义、新艺术；
- **能选图**：上述 8 种有 4–16 张代表/观察图；
- **能写提示词**：105 张卡覆盖 101 图；6 种有综合/变体；18 个变体、15 个复合配方；
- **仍只能理论级**：浪漫主义（2 图）、表现主义、色调主义、漫画、拼贴、形而上、剪纸、黑色电影、三渲二、定格；
- **不能声称**：S6 跨主体、S7 真实调用、S8 生成。

## 十一、下一批

1. 把 35 张分流中的 3 CANDIDATE 做二次审核；
2. 15 手绘剩下 35 个；30 电影帧扩到 100；
3. 6 个困难风格按具体作品做外部研究卡，不批量搜；
4. 元素证据 10→40；
5. 第二批 18 中继续补 3 个有证据的风格；
6. 有独立会话/生成服务后再做 S7/S8。
