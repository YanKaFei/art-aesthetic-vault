---
type: 权利测试
阶段: R8-F
日期: 2026-11-26
---

# 真实受限资源 ID 负向测试

## 资源

- ID：`zhang-yimou-hero/63.jpg`
- 路径：`99-attachments/images-films/zhang-yimou-hero/63.jpg`
- 类别：PRIVATE_RESEARCH（电影帧，版权原片方）
- 本地存在：是
- SHA256：`d7210d25cf11a61fbc3a4b207d46b35a59f56c41272c6915b8259e66391d7ce4`

## 测试入口

| 入口 | 结果 |
|---|---|
| 公共检索 `kb.py search "zhang-yimou-hero"` | **NO RESULT** |
| 公共 `11-references` 是否含该路径 | **无** |
| 公共图集/导航是否含该图 | **无** |
| 导出命令 | **NOT_APPLICABLE**（本库无导出器） |
| 直接本地读取 | **允许（私人研究）**，但不产生公共卡 |

## 结论

- 公共检索/图集排除：**PASS**
- 直接本地读取：按现有私人研究政策允许，不冒充公共
- 导出：NOT_APPLICABLE，不开发新功能
- 这是实际存在的 ID 测试，不是只搜 `RIGHTS_UNKNOWN` 字符串。
