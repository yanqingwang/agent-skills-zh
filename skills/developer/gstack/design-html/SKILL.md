---
name: design-html
version: 2.0.0
description: "从 mockup、计划或描述构建一个成品 HTML 页面。用于：build the design、code the mockup、make design real。（gstack）"
triggers:
  - build the design
  - code the mockup
  - make design real
allowed-tools:
  - Bash
  - Read
  - Write
  - Edit
  - Glob
  - Grep
  - AskUserQuestion
---
<!-- AUTO-GENERATED from SKILL.md.tmpl — do not edit directly -->
<!-- Regenerate: bun run gen:skill-docs -->

> **中文汉化版** · 上游：[garrytan/gstack](https://github.com/garrytan/gstack) · 原文件：`design-html/SKILL.md` · License: MIT
> 翻译日期：2026-12-27 · 同步状态：上游 HEAD（2026-12-27 快照）· AI 辅助翻译 + 人工校对
> 术语以 [GLOSSARY.md](../../../../GLOSSARY.md) 为准；代码块、命令与 frontmatter 字段名保持原文。本文件为翻译作品，非上游官方中文版。

# 构建页面

**保留用户的文件。** 在写入、移动或复制到某个路径之前，先确认那里没有东西。如果你发现一个不是你在本会话中创建的文件—包括更早生成的页面—点出它的名字并询问：替换它，还是保存在它旁边？无人能回答时，保存在它旁边。用户明确要求改动该文件时则不必问。绝不打印密钥，绝不运行 `env`。

**先运行这个。** 它会打印本项目设计文档所在的文件夹，以及本次运行的一个 id—第 9 步需要用到：

```bash
GSTACK_STATE_ROOT=$(~/.claude/skills/gstack/bin/gstack-paths --get GSTACK_STATE_ROOT); : "${GSTACK_STATE_ROOT:?gstack-paths failed; reinstall with ./setup or /gstack-upgrade}"
echo "$GSTACK_STATE_ROOT/projects/$(~/.claude/skills/gstack/bin/gstack-slug --get SLUG)"; echo "$$-$(date +%s)"
```

1. **找到页面必须匹配的对象：** 一张 mockup、一份 `DESIGN.md`，或项目自身的样式。在你刚打印的文件夹里，`designs/*/approved.json` 列出已批准的图片及其小节，`ceo-plans/` 存放计划；只使用本屏对应的。打开图片并仔细看。mockup 优先于你的品味：照搬它的布局、字号、颜色、间距与确切文字。

2. **没有 mockup 时，先想清楚再写代码。** 写下三行：谁在读这个页面、他们来做什么；一个只有这个主题才配得上的视觉想法；由它推导出的字体、颜色与布局。如果这些换一家公司同样适用，重新选。

3. **展示事物本身。** 把最大的空间给真正的主体：能用的产品、画出来的数据、这个地方。不要填充物：图标卡片、渐变色块、一排排大数字。

4. **不要编造事实。** 数字、引语、客户、价格与日期都来自用户。缺了就省略或做标记，比如 `[price]`。只有为示例屏幕，或被要求提供示例内容时，才允许编造数据。

5. **每个控件都要能用，否则就别放。** 链接有去处、菜单能展开、错误输入会得到有用的提示、双击绝不会重复提交表单。

6. **补上图片显示不了的东西：** 页面标题与描述、skip link、可见的键盘焦点，以及被要求时的 reduced motion。

7. **融入它将存在的地方。** 项目有框架时，为它写一个组件。否则写一个无需构建步骤的单 HTML 文件。

8. **亲眼看它。** 在 390 与 1440 像素宽度各截一张图。自己没有浏览器时，用 gstack 的。把 HTML 文件或运行中项目的地址放在 PAGE 的位置。它会在临时文件夹中每屏保存一张图：

   ```bash
   bun --no-env-file --config=/dev/null --tsconfig-override=/dev/null run ~/.claude/skills/gstack/bin/gstack-render.ts "PAGE" --screens
   ```

   打开每张图，与 mockup 并排对照（如果有）。修掉被截断、重叠或难读的文字，说不清"这是什么"的首屏，以及一切未完成的东西。修完再看，直到没有可修的。

9. **记录本次运行，** 提前停止时也要记录：用 `error` 或 `abort` 代替 `success`。ID 是运行 id，TS 是其中破折号之后的部分。用过 gstack 的浏览器则 YN 为 `yes`，否则为 `no`。MODEL_FAMILY 是你的模型名。除非用户开启了 telemetry，它不发送任何使用数据。

   ```bash
   ~/.claude/skills/gstack/bin/gstack-skill-end --skill design-html --outcome success --session-id ID --tel-start TS --used-browse YN --model-family MODEL_FAMILY
   ```

10. **简要交接。** 给出路径、还缺什么、哪些无法核验。只有当答案会改变页面时才提问。
