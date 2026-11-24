---
type: 视觉元素
id: element.film-grain
name_zh: 胶片颗粒
name_en: Film Grain
element_type: material
synonyms: []
definition: "胶片银盐/染料颗粒在画面中形成的随机细密噪点；随曝光/显影变化。"
evidence_level: E2
knowledge_status: researched
quality_grade: C
relations:
  - type: SUITABLE_FOR
    target: narrative.memory
    note: "该元素可用于此类叙事，但不是唯一解"
  - type: COMPATIBLE_WITH
    target: element.low-key
    note: "常见组合"
updated: 2026-11-24
---

# 胶片颗粒 · Film Grain

> [!abstract] 定义
> 胶片银盐/染料颗粒在画面中形成的随机细密噪点；随曝光/显影变化。

## 视觉特征（OBSERVED 可用）

- 随机、非均匀
- 暗部更明显
- 有大小/密度变化
- 不跟随物体边缘
- 可与 halation 并存

## 形成方式（INFERRED）

胶片拍摄/扫描；或后期颗粒叠加（要匹配尺寸/密度）。

## 图像案例

黑色电影；纪实摄影；独立电影；复古动画。

## 常见于哪些风格

- `cinematic_style.film-noir`
- `style.documentary-photography`

## 适用情境

年代、真实、粗粝、统一材质。

## 审美效果

旧、真、电影感；也可能显脏。

## 可兼容元素

- `low-key`
- `halation`
- `paper-fiber`

## 冲突元素

- `clean-digital`
- `vector-flat`
- `hdr`

## 提示词

**中文**：`胶片颗粒，随机细密噪点，暗部更明显，大小密度不均，复古电影感`

**English**：`film grain, random fine noise, stronger in shadows, varying size and density, vintage cinematic texture`

## 容易产生的生成错误

均匀数字噪点；或颗粒大到像雪花。

## 关联

- 上级索引：[[视觉元素索引]]
- 适用叙事：[[narrative.memory]]
