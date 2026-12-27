> **中文汉化版** · 上游：[garrytan/gstack](https://github.com/garrytan/gstack) · 原文件：`review/TODOS-format.md` · License: MIT
> 翻译日期：2026-12-27 · 同步状态：上游 HEAD（2026-12-27 快照）· AI 辅助翻译 + 人工校对
> 术语以 [GLOSSARY.md](../../../../GLOSSARY.md) 为准；代码块、命令与 frontmatter 字段名保持原文。本文件为翻译作品，非上游官方中文版。

# TODOS.md 格式参考

规范 TODOS.md 格式的共享参考。由 `/document-release` 与 `/plan-ceo-review`（TODOS.md 更新一节）引用，以保证 TODO 条目结构一致。

---

## 文件结构

```markdown
# TODOS

## <Skill/Component>     ← e.g., ## Browse, ## Ship, ## Review, ## Infrastructure
<items sorted P0 first, then P1, P2, P3, P4>

## Completed
<finished items with completion annotation>
```

**小节划分：** 按 Skill 或组件组织（`## Browse`、`## Ship`、`## Review`、`## QA`、`## Retro`、`## Infrastructure`）。每个小节内部按优先级排序（P0 在最上）。

---

## TODO 条目格式

每一条都是其所属小节下的一个 H3：

```markdown
### <Title>

**What:** One-line description of the work.

**Why:** The concrete problem it solves or value it unlocks.

**Context:** Enough detail that someone picking this up in 3 months understands the motivation, the current state, and where to start.

**Effort:** S / M / L / XL
**Priority:** P0 / P1 / P2 / P3 / P4
**Depends on:** <prerequisites, or "None">
```

**必填字段：** What、Why、Context、Effort、Priority
**可选字段：** Depends on、Blocked by

---

## 优先级定义

- **P0** — 阻塞（Blocking）：必须在下一次发布之前完成
- **P1** — 关键（Critical）：应当在本周期内完成
- **P2** — 重要（Important）：P0/P1 清楚之后即做
- **P3** — 锦上添花（Nice-to-have）：等采用/使用数据出来后再回看
- **P4** — 有朝一日（Someday）：好点子，但不紧迫

---

## 已完成条目格式

条目完成后，移入 `## Completed` 小节，保留原有内容并追加：

```markdown
**Completed:** vX.Y.Z (YYYY-MM-DD)
```
