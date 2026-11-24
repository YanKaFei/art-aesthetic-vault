---
name: "art-aesthetic-vault"
description: "艺术审美知识库 2.0：用叙事卡/视觉元素卡/风格证据卡/参考图与逐图分析，把剧本转成有图像依据的美术方案与可执行提示词。涉及剧本视觉化、风格推荐、参考图分析、色彩光影材质、AI 绘画/视频提示词时先查本库，不要凭记忆编流派。"
metadata:
  short-description: "剧本→叙事/元素→风格证据→参考图→提示词"
---

# Art Aesthetic Vault 2.0

这是一个 **Obsidian 知识库 + 轻量访问层**，不是软件平台。
421 张旧风格卡仍在 `10-movements/`，提供快速七层；
v2 新增叙事、视觉元素、类型化关系、参考图/逐图分析、提示词卡与方法论。

**先读方法，再查知识。** 不要一上来堆风格名。

## 第一步：定位仓库

```bash
bash <本skill目录>/locate.sh
```

输出即 `$VAULT`。找不到就 `find ~ -name artvault.py -path '*/.repo/*'`，或问用户。**不要猜路径。**

## 阅读顺序（逐层，不要全库读）

| 层 | 读什么 | 目的 |
|---|---|---|
| L0 | `50-knowledge-base/00-navigation/知识地图.md` | 知道有哪些层 |
| L1 | `01-methods/AI_KNOWLEDGE_GUIDE.md` + 对应索引 | 选路径 |
| L2 | `14-narrative/` / `05-elements/` 的 2–3 张 | 把剧本转成视觉需求 |
| L3 | `03-style-dossiers/` + `11-references/` | 找有证据的风格 |
| L4 | `12-image-analysis/` + `13-prompt-cards/` | 落到提示词 |

每层有停止条件：L2 找不到视觉证据，回 L1 换路径；不要硬写。

## 命令

```bash
cd "$VAULT"

python3 .repo/kb.py stats                 # v2 知识规模
python3 .repo/kb.py route "母亲失忆 海边"  # 给阅读路径
python3 .repo/kb.py search "湿画法 边缘"    # 跨叙事/元素/风格检索
python3 .repo/kb.py narratives            # 叙事卡列表
python3 .repo/kb.py elements              # 元素卡列表
python3 .repo/kb.py refs style.baroque    # 某风格的参考图
python3 .repo/kb.py show narrative.memory # 看一条索引摘要

# 旧库：给定风格名取七层（仍然有效）
cd .repo
python3 artvault.py layers 巴洛克
python3 artvault.py search "霓虹 雨夜"
python3 artvault.py compose --style baroque --lighting film-noir --subject "..."
```

`kb.py` 只读索引；索引由 `python3 .repo/build_indexes.py` 从 Markdown 复算。
不要手改 `00-navigation/index.json`。

## 剧本 → 风格：必须按这个顺序

1. **读完整剧本**：主题/人物/冲突/视角/时间/空间/情绪曲线/核心意象。
2. **分离事实与解释**：剧本事实 vs 你的推断，分开写。
3. **转译视觉需求**：例如“记忆侵入”→ 空间形变/轮廓渗透/时间层材质区分。
4. **查叙事卡**：`14-narrative/`，读 2–3 张，记录策略与条件。
5. **查元素卡**：`05-elements/`，把需求拆成色/光/形/线/空间/材质/运动。
6. **查风格卡**：`03-style-dossiers/` + 旧卡；不要只靠一个关键词。
7. **读证据**：参考图 → 至少 1 张分析卡 → 提示词卡。没有图的候选只能算方向。
8. **比较**：`15-comparisons/`，说清与最近邻的差异。
9. **给 3–5 个实质差异方案**：风格名、核心视觉规律、剧情适配、知识卡链接、6–12 张图（资源允许）、示例提示词、优势/局限。

**不得假设唯一正确风格。** 知识不足时明说：
“本库没有经过验证的 X；以下是基于元素卡 Y/Z 的描述性组合。”

## 用户确认风格后

停止重复推荐。读取：

- 风格 dossier / 旧卡七层；
- 相关元素卡；
- 参考图 + 分析卡；
- 提示词卡（完整/纯风格/元素/跨主体/限制）；
- 比较卡（避免滑向近邻）。

然后按需求生成：人物 / 场景 / 道具 / 关键帧 / 分镜 / 视频提示词。
保留核心视觉规律，允许主体/环境/景别/运动变化。

一致性方法见 `VISUAL_CONSISTENCY_METHOD.md`；项目规范存轻量 Markdown，不建项目管理系统。

## 证据纪律

- 区分 **OBSERVED / MEASURED / INFERRED / INTERPRETED / DESIGNED**。
- 没看图，不写“逐图分析”；标 `pending`。
- 不把描述性风格（赛博朋克/梦核/废土）冒充历史流派。
- 不把艺术家/导演/电影名当风格定义；名字只作来源与案例。
- 不把“生成过一次”说成“已验证”；跨主体/去名字测试才算。
- 图片必须有来源、作者、许可、哈希；许可不明只建索引，不下载/不再分发。

## 知识不足时

按 `KNOWLEDGE_UPDATE_METHOD.md`：
缺口 → 可靠来源 → 合法图 → 逐图分析 → 提示词 → 类型化关系 → 质量审计 → 重建索引。
不要因为用户提了一个词就新建未验证卡。

## 更多

- `01-methods/AI_KNOWLEDGE_GUIDE.md` — 总则
- `SCRIPT_ANALYSIS_METHOD.md` — 剧本分析
- `STYLE_RETRIEVAL_METHOD.md` — 风格检索
- `IMAGE_ANALYSIS_METHOD.md` — 图像分析
- `STYLE_COMPARISON_METHOD.md` — 比较
- `STYLE_COMPOSITION_METHOD.md` — 组合
- `PROMPT_WRITING_METHOD.md` — 提示词
- `VISUAL_CONSISTENCY_METHOD.md` — 一致性
- `KNOWLEDGE_UPDATE_METHOD.md` — 更新

旧库入口：`00-guides/流派总览.md`、`00-guides/提示词拆解方法.md`。
