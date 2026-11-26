---
type: 修正报告
阶段: R8-CORRECTION-E
日期: 2026-11-26
---

# R8-CORRECTION-E · 清线科幻有限样本

## 一、数量结论：没有 8 张核心

目标 8 张“同时清线+科幻”核心；实际只有 **3 张**：

- `ref.clean.derideal-remake`
- `ref.clean.derideal-lost`
- `ref.clean.derideal-nova`

且三张同属 Derideal / 同一创作者、同一宇宙。  
**不能冒充 8 张，也不能用同系列其他厚涂封面凑数。**

另外：

- 3 张 NSS/NASA 科幻空间参考（无清线，不计核心）；
- 3 张 handraw 清线线索（314px，L1，不计核心）；
- 其余 Derideal 封面（derideal legacy/project prime/purpurina）是厚涂/软阴影，不是清线，已排除。

## 二、逐图 L3（6 张）

### 清线+科幻核心 3

| 图 | 观察 |
|---|---|
| Derideal Remake | 黑外轮廓/闭合角色/白贴纸边；城市+四角色；局部渐变/软阴影 |
| Lost Memories | 深色清晰轮廓/平涂+局部渐变/科技缆线；单角色白底 |
| Nova | 角色黑轮廓+绘画星球背景；群体/飞船；混合线稿与绘画 |

### 科幻空间参考 3（无清线）

| 图 | 观察 |
|---|---|
| NSS Bernal Construction | 曲面殖民地/宇航员/极端纵深；绘画，无清线 |
| NSS Bernal Agriculture | 圆柱农业舱剖面/模块重复/星空；绘画 |
| NSS Cylinder Exterior | 巨物圆柱/环/星空/机械细节；绘画 |

## 三、重要发现

1. **“清线科幻”是复合入口，不是历史流派。**
2. 清线侧 3/3：闭合黑轮廓、可读剪影、局部色/有限阴影；但**都有渐变/软阴影**。
3. 所以“必须平涂”“阴影必须省略”“线宽必须完全均匀”**不成立**。
4. 同系列其他封面是厚涂，**不能按作者/系列自动归为清线**。
5. NSS 3 张是模块/环/圆柱/剖面/巨尺度，但**没有清线**；只能做空间构成参考。
6. 组合部分 `COMPOSITE_DESIGNED`：清线负责轮廓/剪影，NSS 负责空间/机械；未生成验证。
7. 静态图不能判断矢量、手绘、3D、三渲二流程。

## 四、纯风格与复合提示词

- 清线纯语言（无科幻）：`closed black contour, readable silhouette, local colour, limited soft shading, line defines form, simplified background`
- 科幻空间（无清线）：`modular ring/cylinder cutaway, extreme scale, tiny figures, dense mechanical detail, painterly metal/glass`
- 复合：`clear black contour + readable silhouette over modular space geometry; local colour + limited soft shading; reduce dense structure where it breaks line readability; no PBR`

## 五、五类主体 + 非科幻控制

- 人物：维修工（有清线证据）
- 动物：羚羊（`TRANSFER_DESIGN`）
- 室内：模块控制室（部分迁移）
- 室外：多层未来城市（部分迁移）
- 道具：通讯器（`TRANSFER_DESIGN`）
- 非科幻控制：古代茶馆（纯清线，去科幻后仍成立）

S6 自审；动物/道具/茶馆标迁移设计。

## 六、三个案例

`R8_CLEAN_3_CASES.md`：

1. 未来交通迷失：清线人物 + NSS 巨构，复合；
2. 儿童科幻：清线 + 暖色简化，避免 NSS 冷黑；
3. 古代茶馆：纯清线，无科幻。

3/3 使用真实研究知识；同会话；无生成。

## 七、Gate

| Gate | 状态 |
|---|---|
| G1 8–12 核心 | **FAIL（3/8）** |
| G2 权利 | **PARTIAL**（3 张 CC BY-NC-SA 外部链接；3 张 NSS PD） |
| G3 真实读取 | **PASS（6 张）** |
| G4 L3 | **PASS（6 张）** |
| G5 局部证据 | **PARTIAL**（无裁切；区域说明） |
| G6 逐图反推 | **PASS（6 张）** |
| G7 多图综合 | **PARTIAL**（3 核心同创作者） |
| G8 提示词 | **PASS** |
| G9 五类主体 | **PASS（部分迁移）** |
| G10 S6 | **PASS（SELF_REVIEW）** |
| G11 独立调用 | **BLOCKED** |
| G12 生成 | **NOT_RUN** |

## 八、失败原因

- G1 未达 8：清线+科幻同时成立、且许可允许研究的作品，只找到 3 张同一创作者；
- NGA/Met 之前 403/429，未反复请求；
- Derideal 其余封面是厚涂，不冒充清线；
- 没有用 NSS 空间图或 handraw 314px 凑核心。

## 九、能支持什么 / 未完成

**能**：清线人物/道具的文本提示；NSS 模块空间构成参考；清线+空间的复合设计；去科幻茶馆控制案例。  
**不能**：8 张成熟核心、独立创作者多样性、生成验证、所有清线科幻的普遍规律。

## 十、下一步

清线科幻保留 3 核心 +3 空间参考的有限样本，不再为 8 张硬凑。  
下一风格：`desc.gouache-still`，按同样 L3/裁切/S6 标准；若资料不足，保留有限样本。
