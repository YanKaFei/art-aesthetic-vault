---
type: 风格深度卡
id: desc.eastern-wild-ink
name_zh: 东方墨线与工笔视觉语言（原“东方幻想墨线”）
name_en: East Asian Ink-Line and Fine-Line Colour
style_type: descriptive_historical_entry
definition: "上位研究入口：中国/日本等东亚传统中的墨线、工笔线色、写意水墨、界画与人物画语言；不等于‘东方幻想’，不合并不同地域/时期/宗教传统。基于 8 张核心 L3。"
evidence_level: E3
knowledge_status: image-verified
quality_grade: B
research_depth: L4_PARTIAL
s6_status: S6_SELF_REVIEW
generation_status: NOT_RUN
core_refs: ["ref.east.142579","ref.east.153727","ref.east.152444","ref.east.137125","ref.east.137121","ref.east.148384","ref.east.149098","ref.ink-wash.145430"]
updated: 2026-11-27
---

# 东方墨线与工笔视觉语言

> [!important] 名称修正
> 原“东方幻想墨线”把**地域传统、历史时期、媒介、神怪题材、当代幻想**混成一个风格。
> 8 张核心全部是传统绘画（7 中国 +1 日本，按 CMA 元数据），没有当代幻想样本。
> 保留 ID，显示名改为“东方墨线与工笔视觉语言”；现代幻想组合标 `COMPOSITE_DESIGNED`。

## 一、核心 8

| ID | 类型 | 语言 |
|---|---|---|
| 142579 | 山水/水墨淡彩 | 细线+皴法、留白、题字、小人物 |
| 153727 | 工笔人物/重彩 | 铁线描、平涂矿物色、石/树/器物 |
| 152444 | 日本美人画 | 极细线、平涂、发/衣纹密度 |
| 137125 | 山水叙事 | 细线+短皴、人物群、金底 |
| 137121 | 界画/建筑人物 | 界画直线、对称、蓝绿金 |
| 148384 | 水墨山水 | 干笔/飞白、岩壁/人物对比 |
| 149098 | 写意动物 | 粗墨线/墨块、鹰/枯树、留白 |
| 145430 | 水墨梅枝 | 书写性墨线、飞白、留白 |

## 二、特征分级

### 当前样本共性
1. 线是结构/造型主手段；
2. 墨/色层服务线，或线色并置；
3. 留白/底材参与空间；
4. 题材（山水/人物/花鸟/建筑）可变。

### 不成立
- 必须“东方幻想”/仙侠/龙/祥云/古装 → 错；8 张无现代幻想；
- 必须水墨黑白 → 错；153727/137121 重彩；
- 必须写意 → 错；152444/137121 工笔；
- 必须留白 → 错；137121/153727 满构图；
- 必须同一地域传统 → 错；中国/日本分开；
- 神怪/宗教题材=风格 → 错；题材与视觉语言分开。

### 子类型
- 水墨山水：142579/148384；
- 工笔人物/重彩：153727/152444；
- 界画/建筑：137121；
- 山水叙事：137125；
- 写意动物：149098；
- 水墨植物：145430；
- 单样本：界画、写意动物、植物、山水叙事各 1，标 `SINGLE_SAMPLE_VARIANT`。

## 三、跨传统/跨风格比较

1. **东方墨线 vs 西方墨线水彩**：线/留白/书写性 vs 透明水彩/纸白；`desc.ink-line-watercolor` L3。
2. **东方写意 vs 焦虑线描**：书写性/结构 vs 断裂/多重/不稳定；`desc.anxious-line` L3。
3. **东方木版 vs 欧洲历史版画**：平涂/线/留白 vs 交叉排线/灰阶；`desc.medieval-ink` L3。
4. **工笔重彩 vs 水粉不透明**：线+矿物平涂 vs 不透明覆盖/笔触；`desc.gouache-still` L3。
5. **东方装饰 vs 新艺术**：图案/线/结构 vs 曲线/植物抽象；`demo.art-nouveau-core` L3。
6. **东方山水 vs 超现实空间**：留白/高远 vs 尺度/非连续；`demo.surreal-space` L3（同艺术家簇限制保留）。

不进行笼统“东西方”对立；只比较可见组织。

## 四、提示词

**中文简洁**：`线-led 东亚绘画语言：墨线/工笔细线/写意墨块/界画直线；墨与矿物色并置；留白或满构图；题材不限，不强制龙/云/古装/宫殿。`
**中文详细**：`以墨线或工笔细线组织形体，线宽/浓淡/断续随衣纹、山石、羽毛变化；可平涂矿物色、淡彩渲染或写意墨块；留白/底材参与空间，或满构图；建筑可用界画直线；神怪/宗教/古装只是可选题材，不是风格必要。`
**English concise**：`line-led East Asian painting: ink contour / fine-line colour / expressive ink mass / ruled architecture; ink + mineral colour; negative space or full composition; no required dragon/cloud/costume/palace.`
**English detailed**：`organise form through ink contour or fine even line; weight/dryness/breaks vary with drapery, rock, feather; flat mineral colour, light wash or expressive ink mass; negative space/substrate or full composition; architecture may use ruled lines; grotesque/religious/historical costume are optional subjects, not style requirements.`

## 五、五类主体 + 三个非古代控制（S6）

- **人物**：`traveller, fine ink contour, light colour, negative space`
- **动物**：`eagle on branch, dry brush/ink mass, paper white`（149098）
- **室内**：`stone room, ruled line + ink wash, minimal colour`（界画迁移）
- **室外**：`rock/waterfall, texture strokes, mist/negative space`（148384）
- **道具**：`mechanical key, fine line + flat colour, no ornament`（`TRANSFER_DESIGN`）

**非古代控制：**

- 现代都市人物：`modern commuter, fine ink line, flat grey/blue, no costume`
- 未来交通建筑：`future station, ruled line/ink wash, no palace`
- 机械生物：`mechanical creature, fine line + ink mass, no dragon`

## 六、S6 审计

| 项 | 人物 | 动物 | 室内 | 室外 | 道具 |
|---|---|---|---|---|---|
| 线-led | ✅ | ✅ | ✅ | ✅ | ✅ |
| 墨/色并置 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 留白/满构图 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 题材非必要 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 直接证据 | ✅ | ✅ | ◐ | ✅ | ◐ |

`S6_SELF_REVIEW`；室内/道具迁移；现代/未来/机械为 `TRANSFER_DESIGN`。

## 七、叙事与动态

条件性叙事：神怪形态变化；人物稳定/墨线环境解构；山水转都市；衣纹/发丝/环境线关联；墨色↔重彩；平面转电影纵深。  
动态 `MOTION_DESIGNED`：初始/最终/稳定/变化/方向/镜头/节奏；静态图不证明运动。

## 八、限制

`generic guofeng, xianxia game art, dragon/cloud/palace/costume default, photoreal 3D, HDR, faux ink filter`

## 九、证据状态

- 8 核心 L3（7 中国 +1 日本，按 CMA 元数据）；全部 CC0；
- 无当代幻想核心；现代组合 `COMPOSITE_DESIGNED`；
- 单样本子类型已标；
- S6 自审；S7 BLOCKED；S8 NOT_RUN。
