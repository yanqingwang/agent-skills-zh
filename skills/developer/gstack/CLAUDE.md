> **中文汉化版** · 上游：[garrytan/gstack](https://github.com/garrytan/gstack) · 原文件：`CLAUDE.md` · License: MIT
> 翻译日期：2026-12-27 · 同步状态：上游 HEAD（2026-12-27 快照）· AI 辅助翻译 + 人工校对
> 术语以 [GLOSSARY.md](../../../GLOSSARY.md) 为准；代码块、命令与 frontmatter 字段名保持原文。本文件为翻译作品，非上游官方中文版。

@AGENTS.md

## 仅限 Claude Code

- 用 `bun run eval:bg:pr` 启动付费 eval。以后台 Bash 任务启动的长命令，会在你的回合结束时被终止。
- 如果 `.claude/skills/gstack` 是指向本文件夹的链接，你编辑的同时每个打开的 Claude Code 会话都在使用这些 Skill。大规模重写之前先移除该链接。
- 网页一律用 `/browse`，绝不用 `mcp__claude-in-chrome__*` 工具。
