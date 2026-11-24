---
type: 技法卡
id: technique.three-render-two
name_zh: 三渲二
name_en: 3D-to-2D / Cel-Shaded 3D
style_type: technique
style_subtype: animation
synonyms: ["三渲二", "3D to 2D", "cel-shaded 3D", "卡通渲染"]
definition: "用三维几何/骨骼/摄像机生成运动，再通过着色器、描边、色阶分层与有限帧率，把画面处理成二维动画的视觉语言。它不是“三维动画加个滤镜”，而是两套语言在制作管线里的结合。"
medium: ["3d", "digital"]
technique: ["cel-shading", "inverted-hull-outline", "posterized-lighting", "limited-frame-rate", "hand-drawn-overpaint"]
evidence_level: E1
knowledge_status: researched
quality_grade: D
sources:
  - type: book
    title: "Thomas & Johnston, The Illusion of Life（动画运动规律）"
  - type: book
    title: "Blender/Unity/UE 卡通渲染管线文档（工具层）"
relations:
  - type: DIFFERS_FROM
    target: style.anime-cel
    note: "赛璐璐是逐帧手绘/摄影合成；三渲二是三维几何+二维着色"
  - type: COMPATIBLE_WITH
    target: element.flat-plane
    note: "三渲二的核心是平面色块+硬边阴影"
  - type: CONFLICTS_WITH
    target: element.impasto
    note: "厚涂笔触与三渲二的干净色块通常冲突，除非做风格化混合"
updated: 2026-11-24
---

# 三渲二 · 3D-to-2D

> [!abstract] 定义
> 三维提供**稳定的几何、透视、摄像机和运动**；二维提供**色块、描边、有限帧率、手绘瑕疵**。
> 判断是不是三渲二，不看“像不像二维”，而看：
> **阴影是不是硬边色阶、描边是否随视角变化、运动是否过于顺滑、材质是否被简化为色块。**

## 1. 识别签名

1. **硬边/阶梯阴影**：明暗交界是清晰色阶，不是连续渐变。
2. **描边**：外轮廓/内轮廓线，粗细可能随距离变化；有时只在外轮廓。
3. **平涂色块**：皮肤/衣服/头发被简化为 2–4 个色阶。
4. **高光形状化**：头发/眼睛的高光是几何形，不是写实反射。
5. **运动太顺**：三维插值导致动作过于平滑，需要抽帧/改曲线。
6. **摄像机自由**：可以复杂运镜，但画面仍是二维语言。
7. **材质简化**：布料/金属/皮肤被压成色块+少量纹理。

## 2. 与纯二维的差异

| 维度 | 三渲二 | 纯二维 |
|---|---|---|
| 几何 | 三维模型，透视稳定 | 逐帧绘制，透视可变形 |
| 运动 | 骨骼/插值，易过顺 | 手绘节奏，可夸张 |
| 线条 | 着色器描边，随视角 | 手绘线，粗细自由 |
| 阴影 | 色阶/硬边，可自动 | 手绘色块，可破形 |
| 材质 | 简化贴图 | 手绘纹理 |
| 修改 | 改参数/模型 | 重画 |
| 风险 | “像游戏过场” | “像flash/廉价” |

## 3. 关键参数（提示词可转译）

- **色阶数**：2 阶（最卡通）/ 3 阶（常见）/ 4 阶（更写实）。
- **描边**：外轮廓 only / 内外都有 / 粗细随距离 / 颜色（黑/深棕/彩色）。
- **帧率**：12fps（有限）/ 24fps（顺滑）/ 抽帧（2 拍 3）。
- **高光**：几何形/无高光/手绘高光。
- **阴影色**：冷紫/暖褐/纯色，不用黑。
- **材质**：纯色/渐变/手绘纹理/网点。

## 4. 适用 / 不适用

**适合**：赛博都市、机甲、奇幻、游戏改编、需要复杂运镜的二维风动画、音乐 MV。

**不适合**：需要厚涂油画质感、需要真实皮肤/毛发、需要逐帧变形/夸张拉伸的纯手绘喜剧。

## 5. 提示词

**中文**

```text
三渲二动画画面：三维几何与摄像机，二维色块着色；皮肤/衣服只有 2–3 个硬边色阶，
阴影是冷紫色块不是黑色；外轮廓有细描边，头发高光是几何形；材质简化为平涂+少量手绘纹理；
动作为有限帧率（12fps 感），但摄像机可以复杂运镜；整体干净、平面、图形化，不是写实 3D。
```

**English**

```text
3D-to-2D cel-shaded animation, 3D geometry and camera with 2D colour language,
skin and cloth reduced to two or three hard-edged tonal steps, shadows in cool
violet blocks rather than black, thin outer contour line, geometric hair highlights,
materials simplified to flat fills with sparse hand-drawn texture, limited frame rate
(12fps feel) but free camera movement, clean graphic planes, not photoreal 3D
```

## 6. 针对性限制词

```text
photoreal 3D, soft global illumination, continuous gradients, subsurface scattering,
fuzzy hair, realistic skin pores, depth of field, motion blur, glossy PBR,
uniform vector line, anime screentone, flat 2D drawing
```

## 7. 证据状态

- 本卡目前 **E1**：有可靠文本/制作知识，**没有本库自己的参考图与逐图分析**。
- 不应该在质量审计里标 A/B；在补足 6–12 张合法参考图前，保持 **D**。
- 参考图来源建议：开放授权的游戏/动画制作幕后、CC0 三维渲染样本、公开技术演示；
  不使用版权不明的商业动画截图。
