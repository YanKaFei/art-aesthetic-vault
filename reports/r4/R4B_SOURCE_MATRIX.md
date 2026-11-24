---
type: 来源审计
阶段: R4-B/C
日期: 2026-11-24
---

# R4-B/C · 视觉资料渠道实测

> 只记录实际测试结果。JSON 可用 ≠ 图片可用；图片可下载 ≠ 可再分发。

| 渠道 | 发现 | 元数据 | 图片 | 许可 | 本地 | 结论 |
|---|---|---|---|---|---|---|
| Cleveland Museum of Art | ✅ | ✅ | ✅ | CC0 | ✅ | **PASS**，主渠道 |
| Europeana | ✅ | ✅ | ✅ | 逐条 rights，CC0/CC-BY/CC-BY-SA | ✅ | **PASS**，现代/全球补充 |
| NGA GitHub + IIIF | ✅ CSV | ◐ objects CSV 超时 | ✅ IIIF 800px | open access | 未批量 | **PARTIAL** |
| Smithsonian Open Access | ✅ DEMO_KEY | ✅ 但多为图书馆记录 | 未取得艺术品图 | CC0 元数据 | 未 | **METADATA_ONLY** |
| Blender Studio | ✅ | ✅ | ✅ header stills | CC-BY-4.0 | ✅ 2 | **PASS**（静态） |
| Morevna / Synfig | ✅ | ✅ | ✅ posters/UI stills | CC-BY-4.0 | ✅ 6 | **PARTIAL**（缺视频） |
| Library of Congress | ❌ 403 Cloudflare | — | — | — | — | **BLOCKED** |
| Openverse | ❌ 000 timeout | — | — | — | — | **BLOCKED** |
| Digital Comic Museum | ❌ 403 | — | — | — | — | **BLOCKED** |
| Internet Archive | ❌ empty | — | — | — | — | **BLOCKED** |
| NYPL | ❌ 401 | — | — | — | — | **KEY_REQUIRED** |
| The Met | ✅ API | ✅ | ❌ Incapsula | CC0 | — | **IMAGE_BLOCKED** |
| Art Institute Chicago | ❌ Cloudflare | — | — | — | — | **BLOCKED** |
| Wikimedia Commons | ✅ API | ✅ | ❌ 429/HTML | 逐文件 | — | **IMAGE_BLOCKED** |
| Rijksmuseum | 未测 | — | — | 需 key | — | **NOT_TESTED** |
| Getty Open Content | 未测 | — | — | 按其条款 | — | **NOT_TESTED** |

## 实测细节

- **Europeana**：`api2demo` 可用；`qf=TYPE:IMAGE&reusability=open` 能过滤；
  `edmIsShownBy` 直链可下载，`rights` 逐条可读。
- **NGA**：`published_images.csv` 与 IIIF 图片可用（621×800 JPEG 解码成功）；
  `objects.csv` 多次超时，标题/作者元数据不完整，因此只作候选渠道。
- **Smithsonian**：DEMO_KEY 可用，但 `surrealism/papercut` 首批结果是图书馆书目，
  没有拿到艺术品图像；不能算 IMAGE_ACCESSIBLE。
- **Blender/Morevna**：页面明确 CC-BY-4.0，静态图可下载；视频文件未定位/未下载。
- **LOC**：Cloudflare 403，未规避。
- **Openverse**：请求 000/超时，未重试到成功。

## 渠道结论

1. 可稳定用于下一批的：**CMA + Europeana**。
2. 可补充但需手工元数据的：**NGA + Blender + Morevna**。
3. 当前不可用：LOC/Openverse/DCM/IA/NYPL/Met 图片/AIC/Wikimedia 图片。
4. 不再反复撞已阻断路径；下一批优先 Europeana 的 `TYPE:IMAGE` + `reusability=open`。
