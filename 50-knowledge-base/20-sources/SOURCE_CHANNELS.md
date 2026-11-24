---
type: 来源方法
title: 多来源视觉资源采集方法
updated: 2026-11-24
---

# 多来源视觉资源采集方法

> 记录实际测试结果，不把“网站能打开”当成“图片可下载/可再分发”。

| 渠道 | 地址 | 适合 | 可下载 | 再分发 | 实测（2026-11-24） |
|---|---|---|---|---|---|
| Cleveland Museum of Art | openaccess-api.clevelandart.org | 绘画/版画/水彩/工艺 | ✅ CC0 | ✅ CC0 | **可用**；49 张已入库 |
| The Met | collectionapi.metmuseum.org | 全球艺术 | API 可用 | 公共领域 CC0 | API v1.1 可用；**图片 CDN 被 Incapsula 拦截** |
| Art Institute of Chicago | api.artic.edu | 绘画/版画 | ? | 公共领域 CC0 | API 被 Cloudflare 拦截（本次） |
| Wikimedia Commons | commons.wikimedia.org | 全领域 | 逐文件 | 逐文件 | API 可用；图片请求 429/HTML，未入库 |
| Rijksmuseum | rijksmuseum.nl | 荷兰黄金时代 | 需 key | 公共领域 | 未测试（无 key） |
| Smithsonian Open Access | si.edu/openaccess | 跨门类 | 需 key/下载 | CC0 | 未测试（无 key） |
| Europeana | europeana.eu | 欧洲聚合 | 需 key | 逐条 rights | 未测试（无 key） |
| Getty Open Content | getty.edu | 西方艺术 | 逐作品 | 按其条款 | 未测试 |
| GitHub 开源艺术项目 | github.com | 数字/生成/代码 | 逐仓库 | 逐仓库 LICENSE | 只做方法研究，未把代码许可证套到作品 |
| 开放动画/技术演示 | 各项目 | 三渲二/定格/剪纸 | 逐项目 | 逐项目 | 未测试；是下一批重点 |

## 采集纪律

1. 先读许可，再下载；许可不明只建索引。
2. 逐图记录 objectID/作者/年代/来源 URL/许可/本地路径/SHA-256。
3. 不把 API 元数据许可自动套到图片；以机构页面为准。
4. 不把“公开可访问”当“可再分发”。
5. 不使用版权不明的电影剧照/商业动画截图补数。
6. 合成/教学图必须标 `DIDACTIC`/`SYNTHETIC`，不能当真实作品。

## 当前可用的唯一稳定主渠道

**Cleveland Museum of Art Open Access**：API + CDN 均可自动化，CC0，元数据完整。
本库 49 张参考图全部来自该渠道。

## 下一批要打通的渠道

- Wikimedia Commons：换 User-Agent/限速/`Special:FilePath`，或只索引不下载；
- The Met：只取 API 元数据 + 官方 object page 链接，不直接下载 CDN；
- 开放动画/技术演示：找明确 CC-BY/CC0 的 demo/制作资料，建立 DIDACTIC 图；
- 艺术家授权：逐作品书面许可，建立 `artist-authorized` 来源类型。
