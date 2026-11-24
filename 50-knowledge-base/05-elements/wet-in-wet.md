---
type: 视觉元素
id: element.wet-in-wet
name_zh: 湿画法边缘扩散
name_en: Wet-in-Wet Edge Diffusion
element_type: material
synonyms: []
definition: "颜料落在湿纸/湿色层上，随水向外扩散，形成软边、花边与不可控的水痕。"
evidence_level: E2
knowledge_status: researched
quality_grade: C
relations:
  - type: SUITABLE_FOR
    target: narrative.memory
    note: "该元素可用于此类叙事，但不是唯一解"
  - type: COMPATIBLE_WITH
    target: element.paper-fiber
    note: "常见组合"
updated: 2026-11-24
---

# 湿画法边缘扩散 · Wet-in-Wet Edge Diffusion

> [!abstract] 定义
> 颜料落在湿纸/湿色层上，随水向外扩散，形成软边、花边与不可控的水痕。

## 视觉特征（OBSERVED 可用）

- 边缘无硬线，颜色由浓到淡渐变
- 可能出现“花边/水痕”（颜料被水推开）
- 相邻颜色在湿面互相融合
- 纸纹决定扩散方向
- 干后颜色变浅、边缘留下一圈细线

## 形成方式（INFERRED）

纸先铺水或先铺湿色，再落色；控制纸湿度、颜料浓度、倾斜角度。

## 图像案例

水彩的天空/雾/水面；水墨的破墨/泼墨；数字水彩的 bloom 笔刷（模拟）。

## 常见于哪些风格

- `medium.watercolor`
- `medium.ink-wash`
- `style.impressionism`

## 适用情境

需要软边、空气、不可控感、记忆/雾/雨。

## 审美效果

柔、远、呼吸感；也可能显得失控/糊。

## 可兼容元素

- `paper-fiber`
- `granulation`
- `reserving-white`

## 冲突元素

- `hard-edge`
- `vector-flat`
- `impasto`

## 提示词

**中文**：`湿画法边缘扩散，颜色在湿纸上自然融合，柔软花边，水痕，纸纹，干后变浅`

**English**：`wet-in-wet diffusion, soft blooming edges, pigment bleeding into damp paper, water marks, paper tooth, colours drying lighter`

## 容易产生的生成错误

全画面糊成一片、没有结构；或边缘过于均匀像数字高斯模糊。

## 关联

- 上级索引：[[视觉元素索引]]
- 适用叙事：[[narrative.memory]]
