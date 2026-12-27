<!-- AUTO-GENERATED from transcript-gate.md.tmpl — do not edit directly -->
<!-- Regenerate: bun run gen:skill-docs -->
> **中文汉化版** · 上游：[garrytan/gstack](https://github.com/garrytan/gstack) · 原文件：`setup-gbrain/sections/transcript-gate.md` · License: MIT
> 翻译日期：2026-12-27 · 同步状态：上游 HEAD（2026-12-27 快照）· AI 辅助翻译 + 人工校对
> 术语以 [GLOSSARY.md](../../../../../GLOSSARY.md) 为准；代码块、命令与 frontmatter 字段名保持原文。本文件为翻译作品，非上游官方中文版。

memory sync 接好之后（Step 7）、Step 8 之前，询问是否允许把本机编码 agent 的会话
transcript 收入 gbrain。精选过的 `~/.gstack/` 制品（learnings、
timeline、plans、designs、retros）无论答案如何都会同步；这个问题只针对
transcript。只有在用户选择 `recent`、`all` 或 `new`（仅从现在开始的会话）之后才会采集
transcript。

先检查用户是否已经选过。闸门以 `has` 为准，因为 `get`
会对从未设置过的键打印默认值 `off`：
```bash
_TIM=$(~/.claude/skills/gstack/bin/gstack-config get transcript_ingest_mode 2>/dev/null || true)
if ~/.claude/skills/gstack/bin/gstack-config has transcript_ingest_mode; then
  _T='[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]t[0-9][0-9]:[0-9][0-9]:[0-9][0-9]z'
  case "$(printf '%s' "$_TIM" | tr -d '[:space:]' | tr '[:upper:]' '[:lower:]')" in
    recent|all|off|recent+repos|all+repos|new@$_T|new@$_T+repos)
      echo "TRANSCRIPT_MODE: $_TIM (repos: $(~/.claude/skills/gstack/bin/gstack-config get transcript_repos 2>/dev/null || true))" ;;
    *) echo "TRANSCRIPT_MODE: ask (stored value '$_TIM' is not recognized by this version)" ;;
  esac
else
  echo "TRANSCRIPT_MODE: ask (not set)"
fi
```

- `TRANSCRIPT_MODE:` 带值（`recent`、`all`、`off`、`new@<time>`，
  或任一值加 `+repos`）：用户已经选过。不要再问；
  直接进入 Step 8。
- `TRANSCRIPT_MODE: ask`：在下面问一次。当 `SESSION_KIND` 为 `spawned` 或
  `headless` 时，不要问，也不要存值。同意绝不能被
  自动代选；让该键保持未设置（transcript 继续跳过），并报告
  下一次交互式 `/sync-gbrain` 会再问。

用两个探测把问题的规模摸清。`--sources transcript` 让探测统计
transcript 数量，尽管尚无任何 transcript 获得同意：
```bash
bun --no-env-file --config=/dev/null --tsconfig-override=/dev/null run ~/.claude/skills/gstack/bin/gstack-memory-ingest.ts --probe --sources transcript
bun --no-env-file --config=/dev/null --tsconfig-override=/dev/null run ~/.claude/skills/gstack/bin/gstack-memory-ingest.ts --probe --sources transcript --all-history
```
读出每个探测的 `Total files in window`、`Total bytes` 与估算值。

**没有发现 transcript**（两个探测都报 0）：改问一个是非题：

> "要在 coding-agent 会话出现时摄取它们吗？"

Yes 存 `recent`（然后问下方的范围问题）；No 存 `off`。

**否则**，带统计数字发 AskUserQuestion。点名全部三个会话来源
以及 Step 4 选定的目标大脑：用户的 Supabase 大脑（Path 1、
2a、2b），或本机上的本地 PGLite 大脑（Path 3）。

> "Found <N_recent> Claude Code, Codex, and Gemini CLI sessions from the last 90 days
> (<N_all> in all history, <bytes>) across the projects on this machine
> that your repo policy allows. Ingest them into your <Supabase | local
> PGLite> brain?
>
> What you get: gstack skills load recent context from your past sessions,
> so the agent finds your prior work without you describing it, and you
> can ask 'what was I doing on day X'. Per-session pages are searchable,
> taggable and deletable. Secret scanning runs before any push.
>
> What stays the same: nothing leaves this machine unless brain sync is
> enabled (Step 7). Per-repo trust policies still apply. The first full
> sync can take a while on a large history (estimate: <est>); skills stay
> usable while it runs.
>
> Multi-machine note: with brain sync enabled, transcript pages sync across
> your machines. Deleting a page later removes it from gbrain, but git
> history keeps it in earlier commits. Use `gstack-transcript-prune` to
> delete in bulk, and `git filter-repo` on the brain remote to remove it
> from history."

选项：
- A) 是，最近 90 天（`recent`）
- B) 是，全部历史（`all`）
- C) 是，只从现在起的新会话（`new`）
- E) 否，绝不摄取 transcript（`off`）

任何一个"是"之后，再问第二个独立的问题："哪些仓库的会话？"
A) repo 策略允许的每个项目仓库，或 B) 仅本仓库（只有当
`git remote get-url origin` 在此成功时才提供 B）。两个答案都确定之前
什么都不存；用户中途取消时什么都不存。
先存范围，再存模式值（绝不存字母；`new` 存
`new@` 加当前 UTC 时间）：
```bash
~/.claude/skills/gstack/bin/gstack-config set transcript_repos "$(git remote get-url origin)"  # only this repo
~/.claude/skills/gstack/bin/gstack-config unset transcript_repos                                 # every repo
~/.claude/skills/gstack/bin/gstack-config set transcript_ingest_mode <recent|all|off|new@$(date -u +%Y-%m-%dT%H:%M:%SZ)>
bun --no-env-file --config=/dev/null --tsconfig-override=/dev/null run ~/.claude/skills/gstack/lib/transcript-consent.ts --describe
```
把 `--describe` 那一行转述给用户：用文字说明将会采集什么。

选了 `recent`、`all` 或 `new@…`，现在就跑第一轮同步：
```bash
bun --no-env-file --config=/dev/null --tsconfig-override=/dev/null run ~/.claude/skills/gstack/bin/gstack-gbrain-sync.ts --full --no-brain-sync
```
（用 `--no-brain-sync` 是因为 Step 7 已经接好那条路径；这条命令运行
代码导入与 memory 采集两个阶段，`all` 会走完整历史。）
选了 `off`，这里什么都不跑；其他 memory 仍会在下一次
`/sync-gbrain` 时同步。

新 transcript 在下一次 `/sync-gbrain` 运行时采集。skill 启动时
没有任何步骤会采集它们。

给用户的参考文档：`setup-gbrain/memory.md#transcripts`。
