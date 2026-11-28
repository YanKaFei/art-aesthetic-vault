---
type: 提示词卡
id: prompt.baroque.148758.transfer
prompt_evidence: IMAGE_DERIVED
prompt_type: cross-subject
reference_id: "ref.baroque.148758"
analysis_id: "analysis.baroque.148758"
style_id: style.baroque
language: [zh, en]
updated: 2026-11-24
---

# 跨主体迁移 · 验证风格是否可复用

> 目的：把“受难者”换掉，看风格是否还成立。若换主体后画面变成普通暗调肖像，
> 说明提示词只记住了内容，没有记住视觉规律。

## A. 动物

```text
a heavy wounded stag suspended in a dark barn, single hard light from upper left,
rope and wood diagonal, dark red cloth, oily fur highlights, deep glazed shadows,
low viewpoint, baroque still-life drama, no outline, visible brushwork
```

## B. 建筑

```text
a ruined stone chapel interior at night, one hard shaft of light from upper left,
most of the nave in warm-black shadow, a diagonal wooden beam crossing the space,
ochre stone, muted red banner, low viewpoint, glazed darkness, no fill light
```

## C. 自然景观

```text
a storm-bent tree on a dark ridge, one hard break of light from upper left,
three quarters of the scene in layered brown-green shadow, a diagonal fallen trunk,
ochre earth, muted red sky at lower right, low horizon, oil painting, visible brushwork
```

## 判定

- 通过：三张都保留“单一硬光 + 大面积暗部 + 对角线 + 材料感”。
- 不通过：出现均匀布光、平涂、无暗部，说明风格层没有锁住。
