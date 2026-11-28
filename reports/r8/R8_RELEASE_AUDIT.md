---
type: 版本审计
阶段: R8-FINAL-UAT
日期: 2026-11-28
---

# R8 版本冻结审计

## 一、真实统计（冻结口径）

| 指标 | 数值 |
|---|---:|
| Reference 卡 | **203** |
| 去重 object_id | **196** |
| L3 独立研究参考 | **80** |
| 旧 L1/未标深度 | **123** |
| Prompt 卡 | **172** |
| IMAGE_DERIVED | **85**（80 五合一 +5 拆分） |
| TEMPLATE_DERIVED | **87** |
| 未标 evidence | **0** |
| Analysis | 203 |
| 风格卡 | 60 |
| Motion（DIDACTIC） | 5 |

> 203 卡 ↔ 196 个 object_id：同作品多风格关联/拆分卡，不等于 203 件独立作品。

## 二、权利分布

| 许可 | 数量 | 说明 |
|---|---:|---|
| CC0-1.0（CMA 三种写法合计） | **183** | 公共图集可用 |
| CC-BY-4.0 | **8** | 2 个 Blender 3D +6 个 cutout 演示 |
| CC BY-SA 4.0 | **6** | MOMus/Europeana，署名+相同方式共享 |
| Public domain (NASA/NSS) | **3** | 科幻空间参考 |
| CC BY-NC-SA 3.0 | **3** | Derideal，仅外部链接，不本地再分发 |
| PRIVATE_RESEARCH 电影帧 | **8** | low-key，无 public refs/不发布 |

## 三、L3 与 Prompt 对应

- L3 refs：80；
- 五合一 IMAGE_DERIVED：80，与 80 个 L3 ref 一一对应；
- 额外 5 张拆分 prompt（full/style/elements/transfer/negative）来自同一 L3 ref 148758；
- 合计 IMAGE_DERIVED 85；
- TEMPLATE_DERIVED 87；
- 未标 0。

## 四、10 风格门禁摘要

| 风格 | 核心 | G1 | G5 | G7 | G11/G12 |
|---|---:|---|---|---|---|
| 墨线水彩 | 8+3 | PASS | PASS（3 裁切） | PASS | BLOCKED/NOT_RUN |
| 颗粒色块 | 8 | PASS | PASS（3 裁切） | PASS | BLOCKED/NOT_RUN |
| 焦虑线描 | 9 | PASS | PASS（3 裁切） | PASS | BLOCKED/NOT_RUN |
| 清线科幻 | 3+3 | **FAIL** | PARTIAL | PARTIAL | BLOCKED/NOT_RUN |
| 水粉 | 8 | PASS | PASS（3 裁切） | PASS | BLOCKED/NOT_RUN |
| 中世纪墨线 | 8 | PASS | PASS（3 裁切） | PASS | BLOCKED/NOT_RUN |
| 超现实空间 | 8 | PASS | PARTIAL | PARTIAL | BLOCKED/NOT_RUN |
| 新艺术装饰 | 8 | PASS | PARTIAL | PASS | BLOCKED/NOT_RUN |
| 低调摄影 | 8 私人 | PASS | PARTIAL | PASS | BLOCKED/NOT_RUN |
| 东方墨线 | 8 | PASS | PARTIAL | PASS | BLOCKED/NOT_RUN |

> 数量达标 ≠ 全门禁通过。G2 权利、G3 读取、G4 L3、G6 反推、G8 提示词、G9 五类主体、G10 S6 已按卡记录。

## 五、EVIDENCE_REVIEW_REQUIRED 实际效果

测试：

- `desc.anxious-line`：E3，无 review；
- `desc.botanical-pen`：E1 + review；
- `prompt.watercolor.131337.five`：TEMPLATE_DERIVED + review；
- `composite.watercolor-comic-line`：E1 + COMPOSITE_DESIGNED。

结论：索引可见 `research_depth`、`prompt_evidence`、`evidence_review`；低等级证据不会显示为 L3。

## 六、仍需 UNVERIFIED

- 123 张旧 Reference 无 L3 深度；
- 旧综合卡未逐条重写，仅元数据降级；
- 清线科幻 3 核心同源；
- 超现实 4 张同艺术家；
- 东方墨线无现代幻想核心；
- 所有 S7/S8 未执行。

## 七、冻结

冻结口径：**203 refs / 196 object_id / 80 L3 / 85 image prompts / 87 template prompts**。  
此后 UAT 使用本检查点；不新增风格、不批量补卡。
