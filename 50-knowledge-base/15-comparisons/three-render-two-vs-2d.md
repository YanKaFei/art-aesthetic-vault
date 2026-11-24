---
type: 比较卡
id: comparison.three-render-two-vs-2d
name_zh: "三渲二 vs 纯二维动画"
style_a: technique.three-render-two
style_b: technique.cel-animation
evidence_level: E1
knowledge_status: researched
quality_grade: C
updated: 2026-11-24
---

# 三渲二 vs 纯二维动画

> [!abstract] 一句话
> 都追求二维色块/描边/有限帧率的视觉；都可能画赛璐璐风。

## 共同特征

都追求二维色块/描边/有限帧率的视觉；都可能画赛璐璐风。

## 根本差异

| 维度 | 三渲二 | 纯二维动画 |
|---|---|---|
| 几何 | 三维模型，透视稳定 | 逐帧手绘，可变形 |
| 运动 | 骨骼/插值，易过顺 | 手绘节奏，可夸张 |
| 线 | 着色器描边 | 手绘线 |
| 阴影 | 色阶自动 | 手绘色块 |
| 运镜 | 自由复杂 | 受绘制限制 |
| 风险 | 游戏过场感 | flash 廉价感 |

## 最容易混淆的提示词

| 容易写成 | 会被误读成 | 应该改成 |
|---|---|---|
| `style_a` 的泛词 | 两者都像 | 加入本卡的判别特征 |
| `dramatic` / `artistic` | 无信息 | 写光/色/形/材质 |

## 判别测试

同一奔跑镜头：A 要稳定透视+色阶；B 要手绘拉伸/速度线。

## 提示词对照

**三渲二**：`cel-shaded 3D, hard tonal steps, shader outline, limited frame rate, free camera`

**纯二维动画**：`hand-drawn 2D animation, variable line weight, hand-painted shadow shapes, limited animation, expressive smears`

## 常见错误

把三渲二写成“2D animation”；或给纯二维加“3D camera”。

## 关联

- [[technique.three-render-two]]
- [[technique.cel-animation]]
