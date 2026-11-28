<div align="center">

<img src="docs/media/hero.png" width="100%" alt="Art Aesthetic Vault 2.0 · 艺术审美风格库">

# 艺术审美风格库 2.0

**不是堆风格词，是把视觉语言拆成可验证、可调用的知识。**

`203 张参考` · `196 件作品` · `80 张 L3 深度研究` · `10 种示范风格` · `172 张提示词卡`

[![Stars](https://img.shields.io/github/stars/YanKaFei/art-aesthetic-vault?style=flat-square&color=C6A460)](https://github.com/YanKaFei/art-aesthetic-vault/stargazers)
[![License](https://img.shields.io/github/license/YanKaFei/art-aesthetic-vault?style=flat-square)](LICENSE)
[![Obsidian](https://img.shields.io/badge/Obsidian-vault-7C3AED?style=flat-square&logo=obsidian)](https://obsidian.md)
[![Release](https://img.shields.io/github/v/release/YanKaFei/art-aesthetic-vault?style=flat-square&color=C6A460)](https://github.com/YanKaFei/art-aesthetic-vault/releases/tag/v2.0.0)
[![UAT](https://img.shields.io/badge/UAT-waiting%20for%20script-B08D57?style=flat-square)](reports/r8/R8_UAT_TASK.md)

[中文](README.md) ｜ [English](#english) ｜ [10 风格地图](50-knowledge-base/00-navigation/R8第一阶段10风格.md) ｜ [版本审计](reports/r8/R8_RELEASE_AUDIT.md)

</div>

---

## 60 秒看完

<a href="https://github.com/YanKaFei/art-aesthetic-vault/releases/download/v2.0.0/art-aesthetic-vault-2.0.mp4">
  <img src="docs/media/preview.gif" width="100%" alt="60 秒视频预览：10 种风格与使用方式">
</a>

<p align="center"><sub>▶ 内嵌为 6 秒 GIF 预览；<a href="https://github.com/YanKaFei/art-aesthetic-vault/releases/download/v2.0.0/art-aesthetic-vault-2.0.mp4">点此播放完整 60 秒 MP4</a>（GitHub README 不保证内嵌 MP4）。</sub></p>

---

## 这是什么

这不是一个「风格名 + 几张图」的收藏夹。

它把一种视觉语言拆成可以逐项检查的东西：

- **参考图**：来自哪里、什么许可、有没有真正看过；
- **逐图研究**：线条、色层、材质、空间、光，具体到画面区域；
- **多图矩阵**：哪些是共性、哪些只是这一张；
- **提示词**：纯风格、元素、五类主体、限制；
- **证据等级**：L0–L6 研究深度，S0–S8 成熟度；
- **诚实边界**：哪些是深度研究，哪些只是理论、有限样本或原创设计。

> 大多数「风格库」回答「像什么」。
> 这个库回答「**凭什么说它像，以及怎么把它交给下一个模型**」。

---

## 现在有什么

| | 数量 | 说明 |
|---|---:|---|
| Reference 卡 | **203** | 去重后 **196 件作品**；同作品多卡不重复算作品 |
| L3 独立研究 | **80** | 逐张读取、逐图分析、逐图反推 |
| 旧 L1 / 未标深度 | **123** | 保留为线索，不冒充 L3 |
| Prompt 卡 | **172** | 80 张五合一 + 5 张拆分；87 张模板派生 |
| 10 种示范风格 | **10** | 9 种达到 8 张下限；1 种保留有限样本 |
| 视觉元素 | **60** | 40 条有区域证据 |
| 叙事卡 / 比较卡 | **35 / 20** | 情绪、母题、硬光/柔光等 |
| 动态卡 | **5** | 全部 DIDACTIC，不是真实电影片段 |
| 风格卡 | **60** | 历史、描述性、媒介、复合 |

**权利不是一句“开源”带过：**

- CC0：**183**
- CC-BY-4.0：**8**
- CC BY-SA 4.0：**6**
- Public domain（NASA/NSS）：**3**
- CC BY-NC-SA 3.0：**3**（Derideal，仅外链，不本地再分发）
- PRIVATE_RESEARCH 电影帧：**8**（low-key，不发布）

---

## 10 种示范风格

<img src="docs/media/styles-grid.png" width="100%" alt="10 种示范风格：墨线水彩、颗粒色块、焦虑线描、清线科幻、水粉、中世纪墨线、超现实空间、新艺术、低调摄影、东方墨线">

| # | 风格 | 核心 | 一句话 |
|---:|---|---:|---|
| 1 | [墨线水彩](50-knowledge-base/03-style-dossiers/desc-ink-line-watercolor.md) | 8+3 | 线是结构，纸白与透明水彩是第二层 |
| 2 | [颗粒色块](50-knowledge-base/03-style-dossiers/desc-grainy-colour-block.md) | 8 | 石版颗粒 vs 色粉纸齿，两种机制不混 |
| 3 | [焦虑线描](50-knowledge-base/03-style-dossiers/desc-anxious-line.md) | 9 | 稀疏断线也能紧张；不是“越乱越焦虑” |
| 4 | [清线科幻](50-knowledge-base/03-style-dossiers/desc-clean-sci-fi.md) | **3+3** | **有限样本**：同创作者/同宇宙；G1 FAIL |
| 5 | [水粉与不透明](50-knowledge-base/03-style-dossiers/desc-gouache-still.md) | 8 | 不透明覆盖≠实体厚涂；静物不是必要 |
| 6 | [中世纪墨线/版画](50-knowledge-base/03-style-dossiers/desc-medieval-ink.md) | 8 | 木刻/铜版/手抄本分开；暗黑不是必要 |
| 7 | [超现实空间](50-knowledge-base/03-style-dossiers/demo-surreal-space.md) | 8 | 不可能建筑 + 生物形态/宇宙场 |
| 8 | [新艺术装饰](50-knowledge-base/03-style-dossiers/demo-art-nouveau-core.md) | 8 | 曲线/植物/女性/金色都不是必要 |
| 9 | [低调高反差](50-knowledge-base/60-core-styles/low-key-photo.md) | 8 私人 | 暗部≠低调；mean/std 不单独判定 |
| 10 | [东方墨线/工笔](50-knowledge-base/03-style-dossiers/desc-eastern-wild-ink.md) | 8 | 中国/日本分开；没有现代幻想核心 |

完整入口：[R8 第一阶段 10 风格](50-knowledge-base/00-navigation/R8第一阶段10风格.md)

---

## 怎么用

### 1. 当 Obsidian 仓库读

```text
打开 Obsidian → Open folder as vault → 选择本仓库文件夹
从 50-knowledge-base/00-navigation/R8第一阶段10风格.md 进入
```

每张风格卡都有：参考图、逐图分析、共性矩阵、纯风格提示词、五类主体、限制、证据状态。

### 2. 用 CLI 查

```bash
python3 .repo/kb.py search "墨线水彩"
python3 .repo/kb.py show desc.ink-line-watercolor
python3 .repo/kb.py stats
```

输出会带 `research_depth`、`prompt_evidence`、`evidence_review`，低等级知识不会显示成 L3。

### 3. 当 AI Skill 用

```text
.repo/skill/SKILL.md
```

调用顺序：

```text
剧本分析 → 3–5 个有实质差异的方案 → 用户确认 → 视觉规范 → 人物/场景/道具/分镜/15s
```

**不先推风格**；**用户确认前不锁方案**；**不把 L1 说成 L3**。

<img src="docs/media/workflow.png" width="100%" alt="从剧本到资产的五步流程">

---

## 证据等级：这是本库和“风格词库”的分水岭

| 层 | 含义 |
|---|---|
| **L0** | 资源收录 |
| **L1** | 概览/contact sheet 级 |
| **L2** | 单图独立观察 |
| **L3** | 单图深度研究（区域证据） |
| **L4** | 多图比较 |
| **L5** | 创作迁移 |
| **L6** | 实际生成 |

| 成熟度 | 含义 |
|---|---|
| S0–S2 | 定义/理论/索引 |
| S3–S5 | 图像观察/多图综合/变体 |
| **S6** | 跨主体文本审计（本库为 `S6_SELF_REVIEW`） |
| **S7** | 独立 AI 调用（**BLOCKED**） |
| **S8** | 真实生成（**NOT_RUN**） |

> **80 张 L3 是真实读图；123 张旧参考不是。**  
> 这个区别写在索引里，不靠读者猜。

---

## 诚实边界

- **9/10 风格达到 8 张下限，不等于全门禁通过。**
- 清线科幻只有 **3 核心 +3 空间**，同创作者/同宇宙，**G1 FAIL**。
- 超现实空间 **4 张同艺术家簇**，G7 PARTIAL。
- 低调摄影 **8 张私人电影帧**，只本地研究，不发布。
- 东方墨线 **8 张全传统**，没有现代幻想核心；现代组合是 `COMPOSITE_DESIGNED`。
- 新艺术装饰 4 个子类型是单样本。
- **S7 未执行，S8 未执行，真实 UAT 未开始。**
- 不声称“生产验收通过”。

---

## 仓库地图

```text
50-knowledge-base/
  00-navigation/     10 风格地图、索引
  03-style-dossiers/ 风格深度卡
  11-references/     203 张参考卡（含许可/哈希）
  12-image-analysis/ 逐图分析（L3）
  13-prompt-cards/   172 张提示词卡
  09-film-visual/    电影静态帧研究（私人）
reports/r8/          审计、UAT 任务、对照模板
docs/media/          README 图、60 秒视频
.repo/kb.py          轻量检索
```

关键文档：

- [版本审计](reports/r8/R8_RELEASE_AUDIT.md)
- [第一阶段知识地图](reports/r8/R8_PHASE1_KNOWLEDGE_MAP.md)
- [A 组基线任务](reports/r8/R8_UAT_A_BASELINE.md)
- [B 组知识增强任务](reports/r8/R8_UAT_B_KNOWLEDGE.md)
- [盲评表](reports/r8/R8_UAT_SCORECARD.md)

---

## 真实 UAT：等待你的剧本

这个库不自己写测试剧本、不自己选方案、不自己宣布通过。

需要你提供：

1. 真实短剧本（1–2 页）；
2. 目标媒介、画幅、时长；
3. 使用的生成模型与版本（没有就写“无生成”）；
4. 是否授权真实生成实验。

然后开两个独立会话：

- **A**：不接触本库，普通 AI；
- **B**：只通过 `kb.py` / MOC 调用本库。

同一剧本、同一输出结构、方案中性编号盲评；由你真实选择/拒绝/修改。  
当前状态：**S6 自审；S7 BLOCKED；S8 NOT_RUN；UAT NOT_RUN。**

---

## 权利与致谢

本库只把可核验的图像放进公共参考：

- **Cleveland Museum of Art Open Access（CC0）**：183 张；
- **MOMus / Europeana（CC BY-SA 4.0）**：6 张超现实空间参考；
- **NASA / NSS 70s space art（Public Domain）**：3 张科幻空间参考；
- **Blender open movies / cutout demos（CC-BY-4.0）**：8 张；
- **Derideal（CC BY-NC-SA 3.0）**：3 张仅外链，不本地再分发；
- **私人电影帧**：8 张，PRIVATE_RESEARCH，不发布。

README 媒体使用 CC0 / Public Domain 图像，不含私人帧。  
代码与文本：MIT。图像权利以各作品卡为准，MIT 不覆盖第三方图像。

---

## English

**Art Aesthetic Vault 2.0** is an evidence-first art-direction knowledge base for AI film/illustration work.

It separates what is actually studied from what is only theory:

- **203 reference cards / 196 unique works**;
- **80 L3 image studies** with per-image evidence;
- **172 prompt cards**;
- **10 demonstrated styles**, 9 with 8+ core references, 1 limited;
- L0–L6 research depth, S0–S8 maturity;
- **S6 self-review only; S7 blocked; S8 not run**;
- public CC0/CC BY-SA references and private film frames kept separate.

Start with the [10-style map](50-knowledge-base/00-navigation/R8第一阶段10风格.md), or run:

```bash
python3 .repo/kb.py search "ink-line watercolor"
python3 .repo/kb.py show desc.ink-line-watercolor
```

---

<div align="center">

**如果这个库对你有用，点一个 Star。**  
它不会让风格词变多，但会让“凭什么说它像”变得可查。

</div>
