---
type: 权利测试
阶段: R8-D
日期: 2026-11-26
---

# 权利过滤负向测试

## 输入

`50-knowledge-base/20-sources/LEGACY_RIGHTS_LAYERS.md` 记录：

- RIGHTS_UNKNOWN：452 张旧艺术史图 + 294 张 handraw + 340 张接触表；
- PRIVATE：212 张 Pinterest；
- PRIVATE_RESEARCH：5791 张电影图；
- EXTERNAL：6142 条 film-grab 外链。

## 测试

1. `kb.py search "RIGHTS_UNKNOWN"` → 无结果；
2. 公共 `11-references/` 无 `RIGHTS_UNKNOWN` 参考卡；
3. `99-attachments/images/art`、`images/handraw`、`images-films` 不在 `11-references` 索引；
4. 本轮 9 张焦虑线描参考全部 CMA CC0，另 8 张颗粒色块全 CC0。

## 结果

- **PASS（公共索引层）**：权利未知/私人物料不能通过 `kb.py` 公共检索返回；
- 限制：这是索引/路径层测试，不是 DRM；本地文件仍存在，只保证不进入公共知识卡/图集；
- 没有把私人电影帧当公共参考，也没有把 RIGHTS_UNKNOWN 图当核心证据。
