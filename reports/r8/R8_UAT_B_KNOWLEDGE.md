---
type: UAT指令
组别: B（知识增强）
日期: 2026-11-28
状态: 待真实用户执行
---

# B 组 · 知识增强 AI

## 可用入口

- `python3 .repo/kb.py search "<关键词>"`
- `python3 .repo/kb.py show <id>`
- `50-knowledge-base/00-navigation/R8第一阶段10风格.md`
- `reports/r8/R8_PHASE1_KNOWLEDGE_MAP.md`
- 10 张风格卡、203 refs、172 prompts。

禁止读取 A 组输出；不自行编写测试剧本。

## 流程

1. 用户给真实剧本；
2. 先做剧本/视觉需求，不先推风格；
3. 用 `kb.py` 实际检索，记录 ID；
4. 4 个方案，每个附真实 Reference ID、Analysis ID、风格 ID、证据等级；
5. 私人 low-key 帧只可本地调用，不输出帧；
6. 用户确认后，生成视觉规范/资产/15s 视频提示词；
7. 标注 `L3/L1`、`S6_SELF_REVIEW`、`S7 BLOCKED`、`S8 NOT_RUN`。

## 输出结构

与 A 组相同；额外要求：

- 每方案“知识依据”列出实际读取 ID；
- 每参考图写权利（CC0/CC BY-SA/NC/PRIVATE）；
- 明确哪些是已验证视觉知识、哪些是理论/复合设计；
- 不把 L1 卡说成 L3；
- 不把 COMPOSITE_DESIGNED 说成生成验证。

## 记录
保存检索命令/输出；保存失败检索；不预填通过。
