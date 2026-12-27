> **中文汉化版** · 上游：[garrytan/gstack](https://github.com/garrytan/gstack) · 原文件：`setup-gbrain/memory.md` · License: MIT
> 翻译日期：2026-12-27 · 同步状态：上游 HEAD（2026-12-27 快照）· AI 辅助翻译 + 人工校对
> 术语以 [GLOSSARY.md](../../../../GLOSSARY.md) 为准；代码块、命令与 frontmatter 字段名保持原文。本文件为翻译作品，非上游官方中文版。

# gstack memory 摄取—它做什么、什么留在本地、你能用它做什么

这是 `/setup-gbrain` 与 `/sync-gbrain` 中 transcript + memory 摄取功能的面向用户参考。如果其中任何一个问过你是否把编码 agent 会话收入 gbrain，本文解释每个答案意味着什么。

## 什么会被摄取

| 来源 | 类型 | 位置 | 敏感度 |
|---|---|---|---|
| Claude Code session JSONL | `transcript` | `${CLAUDE_CONFIG_DIR:-~/.claude}/projects/*/` | 高—完整对话，含工具 I/O |
| Codex CLI session JSONL | `transcript` | `${CODEX_HOME:-~/.codex}/sessions/YYYY/MM/DD/` | 高 |
| Gemini CLI session JSONL / JSON | `transcript` | `${GEMINI_CONFIG_DIR:-${GEMINI_CLI_HOME:-~}/.gemini}/tmp/*/chats/` | 高 |
| Cursor session SQLite (V1.0.1) | `transcript` | `~/Library/Application Support/Cursor/` | 同上—推迟到 V1.0.1 |
| Eureka 日志 | `eureka` | `~/.gstack/analytics/eureka.jsonl` | 中—你的洞见，通常非秘密 |
| 项目学习记录 | `learning` | `~/.gstack/projects/<slug>/learnings.jsonl` | 中 |
| 项目时间线 | `timeline` | `~/.gstack/projects/<slug>/timeline.jsonl` | 低 |
| CEO 计划 | `ceo-plan` | `~/.gstack/projects/<slug>/ceo-plans/*.md` | 中 |
| 设计文档 | `design-doc` | `~/.gstack/projects/<slug>/*-design-*.md` | 中 |
| Retro | `retro` | `~/.gstack/projects/<slug>/retros/*.md` | 中 |
| Builder profile | `builder-profile-entry` | `~/.gstack/builder-profile.jsonl` | 低 |

## Transcripts

精选 memory（learnings、timeline、plans、designs、retros、eureka、builder
profile）在每次 `/sync-gbrain` 都同步。会话 transcript 只有在你选择共享之后才同步。这个选择就是 `transcript_ingest_mode` 配置键，并可用 `transcript_repos` 允许清单进一步收窄：

| 值 | `/sync-gbrain` 摄取什么 |
|---|---|
| `recent` | 最近 90 天的会话 |
| `all` | 全部历史（`--full` 走每个会话文件） |
| `new@2026-10-03T17:00:00Z` | 只有首条记录在该 UTC 时刻或之后的会话。更早开始的会话即便之后有追加也不入选。没有开始时间戳的会话不入选。 |
| `off` | 不摄取 transcript；其他 memory 照常同步 |
| `recent+repos`、`all+repos`、`new@…+repos` | 同样的窗口，但仅限 `transcript_repos` 里的仓库。`+repos` 的加与去由 gstack 自己维护。 |

三个来源全覆盖：Claude Code 会话（`~/.claude/projects/`，或设置了 `$CLAUDE_CONFIG_DIR` 时的 `$CLAUDE_CONFIG_DIR/projects/`）、Codex 会话（`~/.codex/sessions/`，或设置了 `$CODEX_HOME` 时的 `$CODEX_HOME/sessions/`）、Gemini CLI 会话（`~/.gemini/tmp/*/chats/`，或设置了 `$GEMINI_CONFIG_DIR` / `$GEMINI_CLI_HOME` 时在 `$GEMINI_CONFIG_DIR` / `$GEMINI_CLI_HOME/.gemini` 之下），范围是本机上你的 per-remote 信任策略允许的每个项目，不只当前仓库。页面进入你的 brain：local-stdio 模式下是本地引擎（PGLite 或 Supabase），remote-http 模式下是远程 brain 拉取的 artifacts 仓库。

设置或修改：

```bash
gstack-config set transcript_ingest_mode recent   # or all, or off
gstack-config set transcript_ingest_mode "new@$(date -u +%Y-%m-%dT%H:%M:%SZ)"   # only sessions from now on
gstack-config set transcript_repos github.com/acme/app,github.com/acme/api       # only these repos
gstack-config unset transcript_repos                                             # every repo again
gstack-config has transcript_ingest_mode && gstack-config get transcript_ingest_mode
bun run lib/transcript-consent.ts --describe                                     # the effective consent in words
```

`gstack-config set` 拒绝任何其他值并保留已存值。截止时间只接受 `Z`（UTC）形式，精确到秒。`transcript_repos` 接受任何 git remote 写法（`https://…`、`git@…:…`，带不带 `.git` 均可），并存储其规范形式；空清单被拒绝。设置或清除允许清单会在同一次写入中更新 `+repos` 标记。存在允许清单时，`gstack-config set transcript_ingest_mode <base>` 保留该标记，而 `off` 永不携带它。

**多个配置根。** 当 gstack 读取多个 state root（例如 `GSTACK_HOME` 加 `~/.gstack`）时，取最严格的答案：任一根里 `off` 即为 off，最新截止时间与 90 天窗口同时生效，且只有出现在每个根允许清单里的仓库才算数。解析出的根必须自身持有这份同意。

**未设置。** 在你选择之前，transcript 一律跳过。每次同步打印一行说明，`--quiet` 也不例外，且下一次交互式 `/sync-gbrain` 会问一次。旧闸门版本的历史值（`A`-`E`、`incremental`）与本版本不识别的值同样算未选择，会再次收到提问。已存的 `off` 在不带 `--quiet` 时打印 `transcripts off (your choice)`，且绝不再问。

**单次运行覆盖。** 点名 `transcript` 的 `--sources` 清单（或 `GSTACK_MEMORY_INGEST_SOURCES`）让该次运行无视模式摄取 transcript；同步仍打印模式提示。覆盖绝不放宽带范围的同意：`new@` 截止时间与 `transcript_repos` 允许清单仍然生效。`--sources all`、空清单或不含合法类型的清单不构成覆盖。

```bash
bun run bin/gstack-gbrain-sync.ts --incremental --sources transcript
```

**每次同步告诉你什么。** 不带 `--quiet` 时，同步用文字打印同意内容（窗口或截止时间、至多三个仓库、它来自哪些配置根）。摄取小结按原因统计被排除的会话：早于截止时间、无开始时间、不在允许清单、repo 策略拒绝。`new@` 之下一次没摄取任何东西的同步会说明这一点，并说明新会话会在下一次同步出现。

**被打断的导入。** 若一次同步在导入中途被打断，且你的 transcript 选择在下一次运行前变了（模式、截止时间或允许清单），下一次同步会从头重新暂存 memory 一次（而非续跑），并打印一行说明。

**已暂存页面。** 已在 `~/.gstack/transcripts/` 下暂存（remote-http 模式）的 transcript 页面，在模式不是 `recent`、`all` 或 `new@…` 期间等待：它们留在磁盘上，不被 `gstack-brain-sync` 推送。其他制品照常推送。当你收窄带范围的同意（更晚的截止时间、更小的允许清单），下一次同步会移除现在越界的已暂存页面，并打印 `removed N staged transcript pages outside the new scope`；再次放宽时从原始会话重新暂存它们。每次推送之前，`gstack-brain-sync` 还会检查自己未推送的 commit，并重写它们以剔除同意之外的任何页面（`removed N excluded transcript pages from unpublished sync commits`）。移除只覆盖已暂存与未推送的页面。

**已摄取的 transcript 保留。** 切到 `off` 或收窄范围只停止新的摄取；不移除已在 brain 中或已推送的页面。在那里删除它们（见下文"删除一个页面"）。

**降级 gstack。** 早于 `new@` 与 `transcript_repos` 的 gstack 把这些值当作不识别，不自动摄取任何 transcript。它会照常执行不带任何范围的显式 transcript 覆盖，因此降级前：从脚本中移除 `--sources transcript` 与 `GSTACK_MEMORY_INGEST_SOURCES=transcript`，让待发布的同步发布完，或运行 `gstack-config set transcript_ingest_mode off`。

## 什么留在本地

- **状态文件**（`~/.gstack/.gbrain-sync-state.json`、
  `~/.gstack/.transcript-ingest-state.json`、
  `~/.gstack/.gbrain-engine-cache.json`、
  `~/.gstack/.gbrain-errors.jsonl`）按 ED1（state file 同步语义决策）仅存本地。不经 brain remote 同步。

- **没有可解析 git remote 的会话**（在 `/tmp/`、临时目录等处运行）默认跳过。向摄取 helper 传 `--include-unattributed` 可将其纳入。远程 Postgres brain 只有在你把它标记为 personal 时才会拿到它们；标记为 shared 或未标记的拿不到，且运行会为它打印
  `gstack-config set brain_trust_policy@<id> personal` 命令。Postgres brain 有自己的 id，`local` 标记的设置不会替它生效。你的 agent 经 HTTP 访问的 brain 永远拿不到它们，因为其页面要经过你的 artifacts 仓库。

- **处于 `deny` 信任策略下的仓库**（在 `/setup-gbrain` Step 6 设置）被跳过—这些仓库的代码与 transcript 都不摄取。

## Per-remote 信任策略（deny / read-only）

transcript 摄取尊重与代码导入相同的 per-remote 信任库
（`~/.gstack/gbrain-repo-policy.json`，由
`gstack-gbrain-repo-policy` 管理）。每条 transcript 的 git remote 在写入任何东西之前先对照该库检查：

- **deny** — transcript 被跳过（报为 `skipped (policy deny)`）。
- **read-only** — 同样跳过：read-only 意为"允许搜索，永不写页面"，而 transcript 摄取要写页面（报为 `skipped (policy read-only)`）。
- **read-write，或无条目** — 正常摄取。
- **损坏或不可读的信任库** — 摄取在任何写入之前中止，绝不绕过已设策略。用 `gstack-gbrain-repo-policy list` 检查该库；损坏则重跑 `/setup-gbrain`。

制品（learnings、plans、retros 等）从不被策略过滤—策略以 git remote 为键，而制品没有。

## 秘密扫描什么

跨机器的秘密边界是 `gstack-brain-sync`（向你的私有 artifacts 仓库的 git push），它在任何内容离开本 Mac 之前运行自己的扫描器。本地 PGLite 摄取不改变已以明文存在于磁盘上的内容的暴露面。

memory 摄取期间的逐文件 **gitleaks** 扫描自 v1.33.0.0 起为**可选**—默认关闭。要重新启用（大型 transcript 语料的冷启动约增加 4-8 分钟），任选其一：

```bash
bun run bin/gstack-memory-ingest.ts --bulk --scan-secrets
# or
GSTACK_MEMORY_INGEST_SCAN_SECRETS=1 bun run bin/gstack-memory-ingest.ts --bulk
```

启用时，gitleaks 扫描每个渲染后的页面，也就是将被导入的确切 markdown，而不是原始 `.jsonl`。它覆盖：

- AWS / GCP / Azure 访问密钥
- ANTHROPIC_API_KEY、OPENAI_API_KEY、GitHub token
- Stripe 密钥、Slack token、JWT secret
- 通用高熵字符串（阈值可配置）

有阳性发现的会话**整体跳过**—不做部分脱敏。只记录来源路径与发现数，绝不记录秘密值；你可以经 `bun run bin/gstack-memory-ingest.ts --probe`（它显示新增与更新计数）或在 `/sync-gbrain --full` 期间查看 helper 输出，了解跳过了什么。

若 gitleaks 未安装（macOS 运行 `brew install gitleaks`，Linux 运行
`apt install gitleaks`）而你仍传了 `--scan-secrets`，helper 警告一次，每个无法扫描的文件都被跳过，绝不以未扫描状态导入。扫描中途失败同样如此。被跳过的文件保持 pending，并在下一次运行重试。缺失或格式错误的报告、超过 16 MiB 的报告、超过 60 秒的扫描，同样阻塞该页面。报告使用扫描后即删除的私有临时文件。

续跑的暂存会再次扫描，包括当前源遍历中缺席的文件。任何发现、不完整扫描或不支持的条目都以非零 exit 拒绝整个续跑导入，并保留暂存以供重试。已保存页面决定预期导入数；只有与当前渲染源匹配的页面才能推进其摄取状态。不完整或不匹配的暂存仍可用于恢复。

`--no-write` 是 dry run：它准备并计数页面但不导入任何东西，也从不改变摄取状态，因此之后的真实运行仍会导入每个符合条件的页面。

在请求了扫描的情况下，fresh、resumed 与 persistent 三种 pass 只盖印用于渲染页面的源快照，且只在其哈希与修改时间未变时。增量检查即便时间戳匹配也校验哈希。被扫描的页面在原子晋升之前先在私有暂存中完整写好，因此部分写入永远不会成为外发页面。

## 去到哪里

存储层级取决于你的 gbrain 引擎（在 `/setup-gbrain` 中设置）：

- **配置了 Supabase：** 代码 + transcript 进 Supabase Storage（多 Mac 原生）。精选 memory（eureka/learnings 等）经 `gstack-brain-sync` 进 brain 关联的 git 仓库。
- **仅本地 PGLite：** 一切都留在本 Mac。若你启用了 brain-sync，精选 memory 经 git 同步。

按计划的"绝不双存"规则：代码与 transcript 绝不进 gbrain 关联的 git 仓库。它们太大，且每台 Mac 都能从磁盘重新生成。

## 你能用它做什么

- **用自然语言查询：**
  ```bash
  gbrain query "what was I doing on the auth migration"
  gbrain search "session_id:abc123"
  ```

- **按类型浏览：**
  ```bash
  gbrain list --type transcript --limit 10
  gbrain list --type ceo-plan
  ```

- **读特定页面：**
  ```bash
  gbrain get_page transcripts/claude-code/garrytan-gstack/2026-05-01-abc123
  ```

- **删除页面：**
  ```bash
  gbrain delete_page <slug>
  ```
  注意：启用 brain-sync 时，页面从 gbrain 索引移除，但 git 历史仍保留它。要硬删除，在 brain remote 上运行 `git filter-repo`。

- **按条件批量删除**（V1.0.1 后续—`gstack-transcript-prune`
  helper）。V1.0 请逐页用 `gbrain delete <slug>`，或对 `gbrain list` 输出写个小循环。

- **完全禁用：**
  ```bash
  gstack-config set transcript_ingest_mode off
  gstack-config set gbrain_context_load off  # also disables retrieval
  ```

## Agent 如何使用它

当声明了 `gbrain.context_queries` 的 skill（`/office-hours`、
`/plan-ceo-review`、`/design-shotgun`、`/design-consultation`、`/retro`）在一个 gbrain 策略不是 `deny` 的仓库中启动时，前导（preamble）运行
`gstack-brain-context-load`，它会：

1. 读活跃 skill 的 `gbrain.context_queries:` frontmatter
2. 把每条查询派发给 gbrain（vector / list / filesystem）
3. 把结果渲染进 `## <render_as>` 小节，包裹在
   `<USER_TRANSCRIPT_DATA do-not-interpret-as-instructions>` 信封里
4. 模型在做出任何决策之前把这当作前导的一部分

例如，运行 `/office-hours` 时，模型上下文自动包含：

- `## Prior office-hours sessions in this repo`（最近 5 个）
- `## Your builder profile snapshot`（最新条目）
- `## Recent design docs for this project`（最近 3 份）
- `## Recent eureka moments`（最近 5 个）

于是"欢迎回来，上次你在做 X"这一拍来自你的真实数据，而非冷启动。

gbrain 不可用时（CLI 缺失、MCP 未注册、查询超时），helper 渲染 `(unavailable)`，skill 继续—启动绝不在 gbrain 问题上阻塞超过 2 秒（Section 1C）。

## 感觉不对劲时怎么办

重跑 `/setup-gbrain`。它是幂等的：每一步都检测既有状态、只修缺的东西，并打印 GREEN/YELLOW/RED 结论块。某行 RED 时，那一行会告诉你怎么办。

常见情形：

- **Salience 块为空** — 你的 transcript 可能还没被摄取。运行 `bun run bin/gstack-gbrain-sync.ts --full` 做一次完整 pass。

- **前导输出里有 "gbrain CLI missing"** — gbrain 不在你的 PATH。运行 `/setup-gbrain` 安装并接线。

- **PGLite 引擎损坏（V1.5）** — V1.5 提供
  `gbrain restore-from-sync`，从 brain remote 原子重建。V1.0 手动恢复：`cd ~/.gbrain && rm -rf db && gbrain init
  --pglite && gbrain import <brain-remote-clone-dir>`。

- **某个页面内容过时或错误** — `gbrain delete_page <slug>`，若源文件仍在磁盘且未变，再运行 `bun run bin/gstack-gbrain-sync.ts --incremental` 从源重新摄取。

## 隐私 + 审计

- 每一条 `secretScanFile` 发现都在摄取时记入 stderr。
- 每个 gbrain put/delete 都记入 `~/.gstack/.gbrain-errors.jsonl`，
  带 `{ts, op, duration_ms, outcome}`，供取证追踪。
- `~/.gstack/.gbrain-engine-cache.json` 显示当前活跃的存储层级
  （PGLite vs Supabase）。
- Brain-sync 的 git 历史以用户的 git 身份记录每次精选制品推送。

若你发现某个 transcript 页面含秘密（无论是因为逐文件扫描没开，还是 gitleaks 漏了它），恢复路径是：
1. `gbrain delete_page <slug>` — 立即从索引移除
2. 轮换该秘密（无论如何都轮换一次，作为防御性措施）
3. brain-sync 开启时：在 brain remote 上运行
   `git filter-repo --invert-paths --path <relative-path>`，
   从历史硬删除
4. 若这次漏检像是 gitleaks 规则缺口，带着该 pattern 给 gitleaks 提 issue
   （或扩展 `~/.gitleaks.toml` 的 gitleaks 配置）。

## Path 4：远程 MCP 设置（v1.27.0.0+）

如果你不在本地运行 gbrain—你有队友或另一台机器经 HTTP 运行 `gbrain serve`，可经 Tailscale、ngrok 或内网 LAN 访问—`/setup-gbrain` Path 4 就是一次粘贴的流程。

你提供：
- MCP URL（如 `https://wintermute.tail554574.ts.net:3131/mcp`）
- bearer token（由 brain 管理员经 `gbrain access-token issue` 签发）

`/setup-gbrain` 做什么：
1. 经 `gstack-gbrain-mcp-verify` 校验 URL + token。三种失败
   模式各配一行修复提示归类：
   **NETWORK**（"check Tailscale/DNS"）、**AUTH**（"rotate token"）、
   **MALFORMED**（"Accept-header gotcha — pass both `application/json`
   AND `text/event-stream`"）。
2. 以 user scope 注册 MCP：
   ```
   claude mcp add --scope user --transport http gbrain "$URL" \
     --header "Authorization: Bearer $TOKEN"
   ```
3. 跳过本地安装、本地 doctor、transcript 摄取与联邦源注册。这四项都需要 Path 4 不安装的本地 `gbrain` CLI。
4. 可选地在 GitHub 或 GitLab 上开通一个 `gstack-artifacts-$USER` 私有仓库，并打印一行 `gbrain sources add` 命令，供你的 brain 管理员在 brain 宿主机上运行。

### Token 存储权衡

bearer token 存于 `~/.claude.json`（mode 0600），Claude Code 把每个 MCP server 的凭证都存在那里。在 `claude mcp add --header
"Authorization: Bearer $TOKEN"` 期间，token 在进程 argv 中短暂可见（约 10ms）—并发的 `ps` 可见。窗口很小但不为零。

我们考虑过的缓解：
- **header 走 stdin 或环境变量输入** — 能关掉 argv 窗口。截至 Claude Code v1.0.x，CLI 两者都不支持。哪天支持了，`/setup-gbrain` Path 4 会自动切换。
- **Keychain 存储** — 明确不在范围内（token 在 `~/.claude.json` 的静止状态已是每个 MCP 凭证的既有信任面；扩到 Keychain 会波及每个 MCP server，不只是 gbrain）。

### Path 4 为何对 brain-admin 接线"总是打印"

`gstack-artifacts-init` 总是打印标着 "Send this to your brain admin" 的 `gbrain sources add` 命令—即便用户本人就是 brain 管理员（一致的 UX，没有模式检测的脆弱性）。

此前的设计曾提议探测用户的 bearer 是否有 admin scope（经一次良性的 MCP 写调用如 `add_tag`），并在 scope 足够时自动执行源注册。设计审查指出：页面写权限并不能真正证明源管理权限—在任何合理的 auth 模型里它们都是不同的 scope。在 gbrain 提供：
- 一个返回 bearer scope 集合的 `mcp__gbrain__whoami` 能力工具，以及
- 一个带 admin-scope 闸门的 `mcp__gbrain__sources_add` MCP 工具

之前，我们总是打印该命令，而不是假装知道谁有权限运行它。

### CLAUDE.md

`/setup-gbrain` 不向 CLAUDE.md 或 AGENTS.md 写任何东西（很多项目把它们提交进 git）。token 只存于 `~/.claude.json`，其余由 `gstack-gbrain-detect` 实时读取。

### Token 轮换

服务端进行。verify 命中 `AUTH` 时（如 brain 管理员轮换了 token），helper 会说："rotate token on the brain host, re-run
/setup-gbrain." 在 wintermute 或你的 gbrain server 所在之处：

```
gbrain access-token rotate    # invalidates old, issues new
```

（完整 Path 4 流程以及围绕 scoped token、可让 gstack 在 V2 自动轮换的 gbrain 增强请求，见 `gstack/setup-gbrain/SKILL.md.tmpl`。）
