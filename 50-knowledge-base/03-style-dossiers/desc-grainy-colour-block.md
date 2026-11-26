---
type: 风格深度卡
id: desc.grainy-colour-block
name_zh: 颗粒色块
name_en: Grainy Colour Block
style_type: descriptive_style
definition: "上位描述性入口：用可辨识的大色块组织画面，并在色块内/边缘/底材上出现由具体媒介产生的颗粒或表面肌理；不是单一历史风格，也不是‘加噪点’。"
evidence_level: E3
knowledge_status: image-verified
quality_grade: B
research_depth: L4_PARTIAL
s6_status: S6_SELF_REVIEW
generation_status: NOT_RUN
core_refs: ["ref.grain.129168","ref.grain.129167","ref.grain.148753","ref.grain.135262","ref.grain.101646","ref.grain.95271","ref.grain.150058","ref.grain.92480"]
subtypes: ["lithograph_block","pastel_tooth"]
updated: 2026-11-26
---

# 颗粒色块 · Grainy Colour Block

> [!important] 定义修正
> “颗粒色块”不是一种统一材料风格，而是**上位入口**：
> 至少包含 `lithograph_block`（石版/印刷）与 `pastel_tooth`（色粉/纸齿）两个机制不同的子类型。
> 不能因为都“有颗粒”就当成同一种制作方式。

## 一、核心参考（8）

### lithograph_block / texture
- [[ref.grain.129168]] The Avenue：橄榄绿/米白/深蓝/粉红大色块，石版细点，硬边/漏白。
- [[ref.grain.129167]] The Game of Checkers：棕/黑/红/绿，密集印刷斑驳，纹理打散色块。

### pastel_tooth
- [[ref.grain.148753]] Violette Heymann：灰纸上的蓝/紫/绿花束，色粉纸齿，软边。
- [[ref.grain.135262]] Before the Race：绿/蓝/黄/橙大色块，pastel/charcoal 粗附着。
- [[ref.grain.101646]] After the Bath：绿底/橙黄人物，纸/板边露出，色粉颗粒。
- [[ref.grain.95271]] Dancers：橙/绿/红大块，粗颗粒，木柱分割。
- [[ref.grain.150058]] Quai au Sable：蓝/黄/赭低对比风景，灰纸细颗粒。
- [[ref.grain.92480]] Seascape：蓝/白/灰云海大块，纸齿细颗粒。

## 二、逐图研究（L3）

每张有 Reference + L3 Analysis + five-in-one Prompt；关键差异：

| 图 | 机制 | 色块 | 颗粒 | 边缘 |
|---|---|---|---|---|
| 129168 | 石版 | 几何大块 | 印刷细点/漏白 | 硬/切 |
| 129167 | 石版 | 被纹理打散 | 斑驳、密集 | 毛 |
| 148753 | 色粉/灰纸 | 饱和花束块 | 纸齿断续 | 软 |
| 135262 | 色粉/描图纸 | 草地/服装块 | 粗附着+排线 | 毛 |
| 101646 | 色粉 | 人物/背景块 | 纸齿 | 虚 |
| 95271 | 色粉/炭 | 橙/绿大块 | 粗颗粒 | 粗 |
| 150058 | 色粉/灰纸 | 水/草/天块 | 细颗粒 | 软 |
| 92480 | 色粉/灰纸 | 云/海块 | 细颗粒 | 软 |

## 三、共性矩阵（8 核心）

| 特征 | 结果 | 级别 |
|---|---|---|
| 可辨识大色块 | 8/8 | **必要** |
| 色块内有可见颗粒/肌理 | 8/8 | **必要** |
| 颗粒与底材/媒介相关 | 8/8 | **必要** |
| 颗粒不是均匀数字噪点 | 8/8 | **必要** |
| 硬边 | 2/8（石版） | 子类型 |
| 软/毛边 | 6/8（色粉） | 子类型 |
| 高饱和 | 148753/95271/129168；其余低/中 | 可变 |
| 纸/底材露出 | 6/8 | 高频非必要 |
| 暗部也有颗粒 | 8/8（程度不同） | 高频 |
| 颗粒尺度与笔触/色块尺度相关 | 8/8 | 高频 |

**核心不变量（8/8）**：大色块组织 + 媒介相关颗粒 + 颗粒在色块/边缘/底材上可见 + 非均匀数字噪声。
**子类型**：`lithograph_block`（硬边/印刷点/漏白）与 `pastel_tooth`（软边/纸齿/粉层）。
**反例**：156640《Woman with an Umbrella》是黑白线/面，缺彩色块；121035 是彩色 drypoint/aquatint，线/调子为主，不作核心。
**未纳入**：半色调网点/飞尘/点彩/数字颗粒只在机制研究中讨论，未作为核心，避免把不同媒介硬合并。

## 四、提示词

**中文简洁**：`大色块 + 媒介相关颗粒：石版是硬边印刷点/漏白；色粉是软边纸齿/粉层；颗粒在色块内、边缘、底材都可见；不是均匀数字噪点。`

**中文详细**：`用少量可辨识的大色块组织画面；石版子类型用硬边、印刷细点、漏白和局部斑驳；色粉子类型用软/毛边、纸齿断续附着、灰纸或暖纸透出；颗粒在亮部/暗部/色块交界处密度不同，尺度与笔触/色块相关；保留底材，不用均匀噪点或HDR。`

**English concise**：`large colour blocks + medium-specific grain: lithograph = hard edges, print speckle, skipped paper; pastel = soft edges, paper-tooth deposit; grain inside blocks/edges/substrate; not uniform digital noise.`

**English detailed**：`a few large readable colour blocks; lithographic subtype with hard edges, fine print speckle, skipped paper and local mottling; pastel subtype with soft/broken edges, tooth-dependent deposit and grey/warm paper showing through; grain density varies across light/shadow/block boundaries and scales with stroke/block; keep substrate, no uniform noise or HDR.`

## 五、五类主体（S6）

- **人物**：`a seated figure, two large colour blocks, paper-tooth grain, soft edge, grey paper showing`
- **动物**：`a crouching cat, ochre/teal blocks, print speckle, hard edge, skipped paper`
- **室内**：`a bare room, olive/cream blocks, pastel tooth, soft edge, substrate visible`
- **室外**：`a riverbank, blue/ochre blocks, fine paper grain, low contrast`
- **道具**：`a ceramic vase, red/cream blocks, print speckle, hard edge, paper white`

## 六、S6 审计

| 项 | 人物 | 动物 | 室内 | 室外 | 道具 |
|---|---|---|---|---|---|
| 大色块 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 媒介颗粒 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 底材可见 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 非均匀噪声 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 边缘随子类型 | ✅ | ✅ | ✅ | ✅ | ✅ |

`S6_SELF_REVIEW`：同一 Agent 文本审计；未生成。

## 七、限制

`uniform digital noise, HDR, glossy 3D, airbrush, no visible substrate, mixed incompatible grain mechanisms, “grainy texture” without colour blocks`

## 八、动态设计

- 色块稳定、颗粒在色块内漂移；
- 人物轮廓稳定、背景色块缓慢流动；
- 颜料形态解构为颗粒，但保留色块边界；
- 颗粒汇聚成主体，底材仍可见；
- 颗粒扩散但色块位置不变。

以上为 `MOTION_DESIGNED`，静态图不证明运动；无时间序列。

## 九、样本限制

- `lithograph_block`：**2 张有限样本**（129168/129167），不能代表全部石版颗粒。
- `pastel_tooth`：**6 张样本**，覆盖人物/花卉/风景，但仍是有限样本。
- 两种机制的颗粒来源、边缘、底材关系不同，**不能互相替代**。
- 均匀数字噪点是目标限制，不是证据。
- 仅凭图像无法完全排除扫描、压缩、后期锐化/加噪的影响；材料判断以馆藏技法字段为准。

## 十、证据状态

- 8 核心 L3（石版 2 + 色粉 6）；不凑 12；
- 全部 CMA CC0；
- 子类型机制有馆藏技法字段支持；具体颜料/纸种不确定；
- S6 自审；S7 BLOCKED；S8 NOT_RUN。
