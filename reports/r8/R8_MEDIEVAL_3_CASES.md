---
type: 验证记录
阶段: R8-G
日期: 2026-11-26
状态: 3/3 同会话；无生成
---

# 中世纪墨线与版画 · 3 案例

## 案例 1 · 梦境合成怪诞生物

**输入**：人物在梦中遇到动物/骨骼/建筑碎片组成的怪诞生物；空间：卧室/废墟。情绪：好奇→恐惧→醒。

**读取**：`desc.medieval-ink`、`ref.medieval.105001`（铜版排线/群魔）、`ref.medieval.113302`（木刻粗线）、`ref.medieval.130334`（细线/鳞）。

**候选**

1. 铜版细排线 + 木刻粗轮廓（复合）：怪诞生物用细线鳞/骨，环境用粗刻线；`COMPOSITE_DESIGNED`。
2. 纯木刻粗线：太像版画海报，缺梦境细节。
3. 纯铜版：太精细，缺梦境断裂。

**模拟确认**：选 1；不加十字架/圣徒符号。

**人物**：`dreamer, woodcut contour, sparse hatching, dark room`
**生物**：`hybrid of antelope skull/bones/building fragments, fine engraving cross-hatching, no religious emblem`
**场景**：`ruined room, thick woodcut lines, deep black corner`
**视频**：`slow push, creature reassembles, line density changes`

## 案例 2 · 现代荒诞戏剧，无宗教

**输入**：人类与机器共处，荒诞/冷面；空间：办公室/机房。情绪：秩序→荒诞→失控。

**读取**：`desc.medieval-ink`、`ref.medieval.105001`（细排线）、`ref.medieval.104613`（线刻空间）、`desc.clean-sci-fi`（有限样本，仅作机械结构）。

**候选**

1. 铜版排线 + 机械结构：细线造金属/阴影；无宗教符号；最合适。
2. 木刻粗线：太历史/海报。
3. 纯清线：太干净，缺荒诞。

**模拟确认**：选 1；明确禁用 halo/十字/圣徒。

**人物**：`office worker, engraved contour, fine cross-hatching, deadpan`
**机械**：`office machine, engraved line, precise hatching, no emblem`
**场景**：`bureaucratic room, line-built perspective, black corner`
**视频**：`static wide, machine extends, hatching densifies`

## 案例 3 · 中世纪儿童寓言，不恐怖

**输入**：儿童在修道院花园寻找会说话的羊；空间：花园/回廊。情绪：好奇→温柔→安全。

**读取**：`desc.medieval-ink`、`ref.medieval.149086`（手绘色 blockbook）、`ref.medieval.163801`（明亮手抄本）、`ref.medieval.108386`（木刻线）。

**候选**

1. 手绘色 blockbook + 明亮手抄本：线较简、粉/绿/金，少黑块；最合适。
2. 铜版密集排线：太暗/太精细。
3. 木刻高对比：易恐怖。

**模拟确认**：选 1；限制黑块面积/排线密度。

**人物**：`child, simple woodcut contour, light hand-colour, paper ground`
**动物**：`talking sheep, simple contour, pink/green wash, no dark shadow`
**场景**：`monastery garden, clear line, light border, no black mass`
**视频**：`gentle pan, hand-colour shifts, no horror lighting`

## 汇总

| 案例 | 选择 | 分离点 |
|---|---|---|
| 梦境怪诞 | 铜版+木刻复合 | 怪诞题材≠宗教 |
| 现代荒诞 | 铜版排线+机械 | 历史线条≠宗教 |
| 儿童寓言 | blockbook+手抄本 | 中世纪≠恐怖/暗黑 |

同会话；无独立；无生成。
