> **中文汉化版** · 上游：[garrytan/gstack](https://github.com/garrytan/gstack) · 原文件：`USING_GBRAIN_WITH_GSTACK.md` · License: MIT
> 翻译日期：2026-12-27 · 同步状态：上游 HEAD（2026-12-27 快照）· AI 辅助翻译 + 人工校对
> 术语以 [GLOSSARY.md](../../../GLOSSARY.md) 为准；代码块、命令与 frontmatter 字段名保持原文。本文件为翻译作品，非上游官方中文版。

# 在 GStack 中使用 GBrain

你的编码 agent，配上它真正记得住的记忆。

[GBrain](https://github.com/garrytan/gbrain) 是为 AI agent 设计的持久知识库。它存储 agent 学到的东西、你做过的决定、什么有效什么无效，并让 agent 按需搜索这一切。GStack 给你一条从零到"gbrain 已运行、我的 agent 能调用它"的单命令路径—本地试用、团队共享以及两者之间的每一种形态都有对应路径。

这是完全版：每个场景、每个 flag、每个 helper bin、每个排障步骤。快速介绍见 [docs 索引的 GBrain 小节](docs/README.md#gbrain--persistent-knowledge-for-your-coding-agent)。错误码与同步专属问题见 [docs/gbrain-sync.md](docs/gbrain-sync.md)。

---

## 一条命令的安装

```bash
/setup-gbrain
```

就这样。skill 检测你的当前状态，至多问三个问题，带你走完安装、init、为 Claude Code 与 Codex 注册 MCP、以及 per-repo 信任策略。在一台什么都没装的干净 Mac 上，5 分钟内完成。在已经设置过一些东西的 Mac 上只要几秒（它检测既有状态并跳过已完成的工作）。

## 设置之后你得到什么

`/setup-gbrain` 结束后，你的编码 agent 多出两个此前没有的检索面：

- **跨本仓库的语义代码搜索。** `gbrain search "browser security canary"` 返回按相关性排序的文件区域，而不是精确匹配的 grep 命中。`gbrain code-def`、`code-refs`、`code-callers`、`code-callees` 按符号遍历调用图—当你不知道哪个文件放着实现、但知道它做什么时很有用。问题是语义性时 agent 优先用它们而非 Grep；CLAUDE.md（以及 Codex 读取的 AGENTS.md）会得到一个教它路由规则的 `## GBrain Search Guidance` 块。
- **跨会话记忆。** 过去会话的计划、retro、决策与学习记录都在 `~/.gstack/`，并且（如果你选择加入 artifacts 同步）被推到一个 gbrain 可索引的私有 git 仓库。`gbrain search "what did we decide about auth?"` 真的能找到先前的 CEO 计划，而不是你每个会话重新描述一遍上下文。

如果你还启用了远程 MCP（下文 Path 4），brain 查询会路由到一台其他机器也能写入的共享 brain 服务器—你的笔记本、台式机与队友的机器看到同一份记忆。

## 四条路径

skill 问 "Where should your brain live?" 时由你选一条。

### Path 1：Supabase，你已有连接串

最适合：你（或队友的云 agent）已经开通了一个 Supabase brain，想让这台本地机器使用同一份数据。

**会发生什么：** 粘贴 Session Pooler URL（Settings → Database → Connection Pooler → Session → copy URI，端口 6543）。skill 关回显读取它，向你展示脱敏预览（`aws-0-us-east-1.pooler.supabase.com:6543/postgres`—主机可见，密码打码），经 `GBRAIN_DATABASE_URL` 环境变量交给 `gbrain init`，URL 绝不写入 argv 或你的 shell 历史。

**信任警示：** 粘贴这个 URL 等于让你的本地 Claude Code 对共享 brain 里的每个页面拥有完整读写权。这不是你想要的信任级别时，改选 PGLite local（Path 3），并接受两个 brain 互不相通。

### Path 2a：Supabase，自动开通新项目

最适合：全新的 Supabase 账号，你想要一个零点击的干净新项目。

**会发生什么：** 你粘贴一个 Supabase Personal Access Token（PAT）。skill 先展示范围披露—*该 token 对你 Supabase 账户里的每个项目拥有完整访问权，不只是我们将要创建的那个*。它列出你的组织，问你选哪个组织与哪个区域（默认 `us-east-1`），生成数据库密码，调用 `POST /v1/projects`，每 5 秒轮询 `GET /v1/projects/{ref}` 直到项目 `ACTIVE_HEALTHY`（180 秒超时），取回 pooler URL，交给 `gbrain init`。端到端约 90 秒。

结尾：明确提醒你在 https://supabase.com/dashboard/account/tokens 吊销该 PAT。skill 已把它从内存丢弃。

**开通中途 Ctrl-C：** SIGINT trap 会打印你的 in-flight 项目 ref + 一条恢复命令。你可以在 Supabase dashboard 删除孤儿，或运行 `/setup-gbrain --resume-provision <ref>` 从中断处继续。

### Path 2b：Supabase，手动创建

最适合：你宁愿自己点完 supabase.com 也不想粘 PAT。

**会发生什么：** skill 带你走完四个手工步骤（注册 → 新建项目 → 等约 2 分钟 → 复制 Session Pooler URL），然后从 Path 1 的粘贴步骤接管。安全处理与 Path 1 相同。

### Path 3：PGLite 本地

最适合：先试用，无账号、无云、无共享。或一台与任何云 agent 隔离的专用"这台 Mac 的 brain"。

**会发生什么：** `gbrain init --pglite`。brain 位于 `~/.gbrain/brain.pglite`。init 本身不做网络调用。30 秒完成。

**Embedding 模型。** 设置了 `VOYAGE_API_KEY` 时，gstack 以 `voyage-code-3`（1024 维）初始化 PGLite—Voyage 的代码专用 embedding 模型，在本代码库的符号查询上正面对胜其通用 `voyage-4-large` 与 OpenAI `text-embedding-3-large`。没有 `VOYAGE_API_KEY` 时，gbrain 自动选择（有 `OPENAI_API_KEY` 时为 OpenAI 1536 维，否则沿其提供方链下探）。无论哪种，sync 期间 embedding 都会调用所选提供方的 API—运行 `/sync-gbrain` 之前先设好你想要的提供方的 key。

如果只想在投入云之前感受 gbrain，这是最好的第一选择。之后随时可用 `/setup-gbrain --switch` 迁移。

### Path 4：远程 gbrain MCP（分体引擎）

最适合：你的 brain 跑在你控制的另一台机器上（Tailscale、ngrok、内网 LAN）或队友的服务器。你想要跨机器记忆的好处，又不想架一个本地数据库，同时还要在这台 Mac 上有符号感知的代码搜索。

**会发生什么：** 你粘贴一个 MCP URL（如 `https://wintermute.tail554574.ts.net:3131/mcp`）和一个 bearer token。skill 在线校验 URL，把 gbrain 以 HTTP MCP、user scope 注册进 `~/.claude.json`（Codex 已安装时再用 `codex mcp add gbrain --url <URL> --bearer-token-env-var GBRAIN_MCP_TOKEN`，Codex 启动时从 `GBRAIN_MCP_TOKEN` 读 token，绝不存进文件），并提供顺手架一个小型本地 PGLite 做代码搜索（约 30 秒，约 120 MB 磁盘）。

接受本地 PGLite 时，你进入**分体引擎模式**：

- **Brain/上下文查询**（`mcp__gbrain__search`、`mcp__gbrain__query`、`mcp__gbrain__get_page`）路由到远程 MCP。计划、retro、学习记录、跨机器记忆—全在共享服务器上。
- **代码查询**（`gbrain code-def`、`code-refs`、`code-callers`、`code-callees`，以及针对代码的 `gbrain search`）经每个 worktree 里的 `.gbrain-source` 钉扎路由到本地 PGLite。本地索引、快、绝不离开本机。

本机 loopback 地址（`localhost`、`127.0.0.1`、`::1`）上经本机自己的 Postgres brain 跑 `gbrain serve --http` 不算 Path 4。那是 gbrain 对 Postgres brain 上本地 agent 的推荐形态（`gbrain bootstrap harness`），gstack 把它当作本地 brain：transcript 在这里经 `gbrain import` 走。gstack 只凭 URL 与本地 gbrain 配置判断这一点，且只有带 Postgres `database_url` 的配置才算数。本地 PGLite 旁的 loopback URL 仍是 Path 4，因此上面的分体引擎设置在你经 SSH 隧道或 loopback 端口转发触达远程 brain 时照常工作。

两个引擎相互独立。清掉本地 PGLite 不触碰远程 brain；轮换远程 MCP bearer 不影响本地代码搜索。远程 brain 管理员不能（或不该）索引每个开发者的 checkout 时，这也是正确的配置—本地代码留在本地。

## 为 Claude Code 与 Codex 注册 MCP

默认 skill 会问 "Give Claude Code / Codex a typed tool surface for gbrain?"，点名它找到的已安装者。你答 yes 时，在 macOS 与 Linux 上它让 gbrain 写入该条目：

```bash
gbrain setup claude-code --no-hooks   # when claude is installed
gbrain setup codex --no-hooks         # when codex is installed
```

这会以 user scope 注册 gbrain 的 stdio MCP 服务器，并把该条目记录为 gbrain 自己的，于是之后 `gbrain setup claude-code --capture` 认定其为当前状态，而不是以 `setup_owner_conflict` 拒绝。`--no-hooks` 不安装会话 hook；gbrain 确实会向 Claude Code 的用户级指令文件加一段简短的 brain-first 提示。旧版 `/setup-gbrain` 用 `claude mcp add` 写的条目会被替换一次；gbrain 仍写不了该条目，或你的 gbrain 没有 `gbrain setup` 时，skill 退回 `claude mcp add` / `codex mcp add gbrain -- gbrain serve`。Windows 上 Claude Code 保持 `claude mcp add` 形式。此后 `gbrain search`、`gbrain put`、`gbrain get` 等在每个会话里作为一等工具出现，而不是 bash shell 外调。

**`claude` 与 `codex` 都不在 PATH 时，** skill 优雅跳过 MCP 注册并附手工注册提示。CLI 解析器仍可被任何 shell 到 `gbrain` 的 skill 使用—MCP 是升级，不是前置。

**其他本地 agent**（Cursor 等）需要自己的 MCP 注册：在其自己的 MCP 配置里手工注册 `gbrain serve`。

### 需要削减 MCP 服务器吗？

就准确性而言，至多约 300 个工具都不需要，只要 Claude Code 的 tool search 保持开启。我们测试的版本默认开启，所以要避免的唯一一件事是用 `ENABLE_TOOL_SEARCH=false` 关掉它。

数字来自我们 2026 年 11 月跨五个 agent harness 的 MCP-at-scale 基准。agent 连接到 30 个真实开源 MCP 服务器的假副本，工具数约 30、75、150 与 300，在每个规模下给同样的短请求，按是否调对工具计分，共 21,392 次试验。细节因 agent 而异：

- **开启 tool search 的 Claude Code**（Opus 5.5）在 30 工具时 94.6% 的请求调对工具，300 时 92.9%。关掉 tool search 后在 300 工具时跌到 85.4%，且每请求成本约翻倍（$0.240 对 $0.117）。
- **Codex**（GPT-6.2 Sol）从 30 工具的 97.5% 到 300 的 95.4%，**OpenClaw**（Opus 5.5）从 98.3% 到 98.8%。但两者都极少使用服务器在会话中途解锁的工具。当 gbrain 以较小工具集启动、让 agent 用 `request_tools` 解锁更多时，在需要某个已解锁工具的请求上，Codex 131 次试验只调用对 13 次，OpenClaw 131 次 0 次。报告没有说明原因。把 gbrain 与 Codex 或 OpenClaw 搭配使用时，注册其完整工具集（`gbrain serve --surface full`），不要 `starter` 或 `verbs` 集。
- **Hermes 与 Pi**（Opus 5.5 与 particle-1）从 30 到 300 工具也撑住了。

测试用的是单条短请求，因此长会话与超过 300 工具未测。

出于其他原因削减服务器仍然值得：

- **成本。** 连接的工具越多，每请求越贵。同一测试中，开 tool search 的 Claude Code 在 30 工具时每请求 $0.076，300 时 $0.117。
- **安全。** 每个 MCP 服务器都能看到 agent 发给它的东西，并能以你授予的任何权限行动。移除你不用或不信任的服务器。

## Per-remote 信任策略（三元组）

你机器上的每个仓库都会得到一次策略决策：**read-write**、**read-only** 或 **deny**。

- **read-write** — 你的 agent 能以本仓库上下文 `gbrain search`，并且能向 brain 写新页面。你自己的项目用这个默认。
- **read-only** — 你的 agent 能搜索 brain，但绝不从本仓库的会话写新页面。多客户顾问的理想选择：搜索共享 brain，但在客户 B 的仓库里时不让客户 A 的代码洞见混进去。
- **deny** — 完全不与 gbrain 交互。该仓库对 gbrain 工具链不可见。

首次在某个仓库运行 gstack skill 时，skill 每仓库问一次。此后决策粘住—同一 git remote 的每个 worktree + 分支共享同一策略，所以设一次就跟定你。

SSH 与 HTTPS remote 变体折叠为同一个键：`https://github.com/foo/bar.git` 与 `git@github.com:foo/bar.git` 是同一个仓库。

**改一个策略：**

```bash
/setup-gbrain --repo      # re-prompt for this repo only

# Or directly:
~/.claude/skills/gstack/bin/gstack-gbrain-repo-policy set "github.com/foo/bar" read-only
```

**看所有策略：**

```bash
~/.claude/skills/gstack/bin/gstack-gbrain-repo-policy list
```

存储：`~/.gstack/gbrain-repo-policy.json`，mode 0600，带 schema 版本，未来迁移保持确定性。

## 用 `/sync-gbrain` 让 brain 保持新鲜

`/setup-gbrain` 是一次性入门。`/sync-gbrain` 是你每次想让 gbrain 看到本仓库代码新变化时运行的动词。

```bash
/sync-gbrain                # incremental: mtime fast-path, ~seconds on a clean tree
/sync-gbrain --full         # full reindex (~25-35 minutes on a big Mac)
/sync-gbrain --code-only    # only the code stage; skip memory + brain-sync
/sync-gbrain --dry-run      # preview what would sync; no writes
/sync-gbrain --embed        # after sync, embed stale pages (corpus-wide) when >0 changed; off by default
```

skill 独立运行三个阶段—code、memory、brain-sync。一个失败不阻塞其他。状态持久化到 `~/.gstack/.gbrain-sync-state.json`，重跑能干净续起。

会把数据送离本机的阶段（代码同步进可能是远程的 gbrain DB、memory 摄取、brain-sync 推送）各自在发送之前向 egress 台账（`~/.gstack/security/egress.jsonl`）写一张防篡改回执，fail-closed：回执写不了时，该阶段以 `EGRESS_RECEIPT_FAILED` 拒绝，绝不未记录就同步。修法通常是 `mkdir -p ~/.gstack/security && chmod -R u+w ~/.gstack/security` 然后重跑。用 `gstack-egress list` 查看回执。

**在全新 worktree 上它做什么：**

1. **预检。** 检查 `gbrain_local_status`（本地引擎健康度）。引擎为 `broken-db` 或 `broken-config` 时，skill 以修复菜单 STOP—它拒绝静默降级。本地引擎缺失且你在 remote-MCP 模式（Path 4）时，代码阶段干净 SKIP，只有 brain-sync 运行。
2. **代码阶段。** 经 `gbrain sources add` 把 cwd 注册为联邦源，在仓库根写一个 `.gbrain-source` 钉扎文件（kubectl 式上下文—每个 worktree 一个自己的钉扎，Conductor 的兄弟 worktree 不会相撞），已安装 gbrain 支持时用 `gbrain sources set-strategy <id> code` 记录该源策略（于是之后托管式 `gbrain sync --all` 不会重复本仓库的 Markdown 页面），并运行 `gbrain sync --strategy code`。这个 checkout 已在某个已注册 source 之内时，复用那个 source 而不是添加重叠的。
3. **memory 阶段。** 暂存你的 `~/.gstack/` transcript + 精选 memory。local-stdio MCP 模式下摄取进本地引擎。remote-http MCP 模式下，把暂存 markdown 持久化到 `~/.gstack/transcripts/run-<pid>-<ts>/`，供远程 brain 管理员的拉取管线使用。摄取超时默认 30 分钟；大 brain 用 `GSTACK_INGEST_TIMEOUT_MS` 调高（接受 1 分钟–24 小时）。超时时 gbrain import 检查点被保留，下一次 `/sync-gbrain` 续跑而不是重来。
4. **brain-sync 阶段。** 配置了私有 artifacts 仓库时，把精选制品（plans、designs、retros）推上去。
5. **CLAUDE.md 指引。** 检查本仓库索引能否应答一次读取。能，就向项目 CLAUDE.md 加一行关于 `gbrain search`、`code-def` 与 `code-callers` 的内容，AGENTS.md 存在或你在 Codex 中运行时也加一行，并把旧版本写的长小节缩短。检查失败时，两个文件都不改。

**水位线。** 同步状态按 commit hash 推进。gbrain 碰到无法索引的文件（每文件 5 MB 硬上限，或文件在同步中途消失）时，水位线原地不动，后续同步重试。确认一次修不好的失败并越过它：

```bash
gbrain sync --source <source-id> --skip-failed
```

可重复运行、幂等、同机多终端并发安全（在 `~/.gstack/.sync-gbrain.lock` 上加锁）。

## 之后切换引擎

选了 PGLite，现在想加入团队 brain？一条命令：

```bash
/setup-gbrain --switch
```

skill 运行包在 `timeout 180s` 里的 `gbrain migrate --to supabase --url "$URL"`。迁移双向（Supabase → PGLite 也行）且无损—页面、chunk、embedding、链接、标签与 timeline 全部复制。原 brain 保留为备份。

**迁移卡住：** 可能另一个 gstack 会话握着源 brain 的锁。超时在 3 分钟触发并给出可执行的消息。关掉其他工作区再重跑。

## GStack memory 同步（另一件事）

这与 gbrain 本身不同。你的 gstack 状态（`~/.gstack/`—学习记录、计划、retro、timeline、开发者画像）默认是机器本地的。"GStack memory sync" 可选地把一个精选、扫过秘密的子集推到私有 git 仓库，让记忆跨机器跟随你—而且如果你在跑 gbrain，那个 git 仓库在那里也可索引。

开启：

```bash
gstack-artifacts-init
```

你会得到一次性隐私提问：**everything allowlisted** / **artifacts only**（plans、designs、retros、learnings—跳过 timeline 之类行为数据）/ **off**。每次 skill 运行在开始与结束时同步队列—无 daemon、无后台进程。

形似秘密的内容（AWS key、GitHub token、PEM 块、JWT、bearer token）在离开你机器之前被拦下。

**新机器上：** 把 `~/.gstack-artifacts-remote.txt` 拷过去（旧名
`~/.gstack-brain-remote.txt` 仍可用），运行 `gstack-brain-restore`，昨天的学习记录就出现在今天的笔记本上。

完整指南：[docs/gbrain-sync.md](docs/gbrain-sync.md)。错误索引：[docs/gbrain-sync-errors.md](docs/gbrain-sync-errors.md)。

`/setup-gbrain` 会在初始设置结尾提议帮你接好它—多一次 AskUserQuestion 而已，且接入同一套私有仓库基础设施。

## 清理孤儿项目

如果你开通中途 Ctrl-C 过、换过三个名字才定下来、或以其他方式攒下了不用的 gbrain 形态 Supabase 项目，有子命令管这个：

```bash
/setup-gbrain --cleanup-orphans
```

skill 重新收集一次 PAT（一次性，之后丢弃），列出你 Supabase 账户里每个名字以 `gbrain` 开头、ref 与你活跃的 `~/.gbrain/config.json` pooler URL 不匹配的项目。对每个孤儿逐项目问：*"Delete orphan project `<ref>` (`<name>`, created `<date>`)"*—不批量，没有"全删"快捷方式。活跃 brain 绝不被提供删除。

## 命令 + flag 参考

### `/setup-gbrain` 入口模式

| 调用 | 作用 |
|---|---|
| `/setup-gbrain` | 完整流程：检测状态、选路径、安装、init、MCP、策略、可选 memory-sync |
| `/setup-gbrain --repo` | 仅翻转当前仓库的 per-remote 信任策略 |
| `/setup-gbrain --switch` | 迁移引擎（PGLite ↔ Supabase），不重跑其他步骤 |
| `/setup-gbrain --resume-provision <ref>` | 恢复一次轮询期间被打断的 path-2a 自动开通 |
| `/setup-gbrain --cleanup-orphans` | 列出 + 逐项目删除孤儿 Supabase 项目 |

### Bin helper（供脚本使用）

| Bin | 用途 |
|---|---|
| `gstack-gbrain-detect` | 以 JSON 输出当前状态：PATH 上的 gbrain、版本、配置引擎、doctor 状态、同步模式。`--doctor` 运行 `/setup-gbrain` Step 5 用的完整 brain 健康闸门（`gbrain doctor --json --scope=brain`）；打印 `brain_ok`、`brain_failures` 与 `skill_failures`，仅当 `brain_ok` 为 true 才 exit 0。失败的 skill 检查（gbrain 给别的 agent 的 skills 目录评分）绝不决定 `brain_ok`。 |
| `gstack-gbrain-install` | 先检测的安装器（探测 `~/git/gbrain`、`~/gbrain`，再全新克隆）。带 `--dry-run` 与 `--validate-only` flag。PATH 遮蔽检查 exit 3 并附修复菜单。 |
| `gstack-gbrain-lib.sh` | source 而非执行。提供 `read_secret_to_env VARNAME "prompt" [--echo-redacted "<sed-expr>"]` |
| `gstack-gbrain-supabase-verify` | URL 结构检查。以 exit 3 拒绝直连 URL（`db.*.supabase.co:5432`） |
| `gstack-gbrain-supabase-provision` | Management API 包装。子命令：`list-orgs`、`create`、`wait`、`pooler-url`、`list-orphans`、`delete-project`。全部要求环境里有 `SUPABASE_ACCESS_TOKEN`。`create` 与 `pooler-url` 还要求 `DB_PASS`。每个子命令都有 `--json` 模式。 |
| `gstack-gbrain-repo-policy` | per-remote 信任三元组。子命令：`get`、`set`、`list`、`normalize` |
| `gstack-gbrain-source-wireup` | 经 `gbrain sources add` + `git worktree` 把你的 `~/.gstack/` brain 仓库注册为 gbrain 联邦源，再跑一次初始 `gbrain sync`。幂等。取代 v1.12.x 已死的 `consumers.json + /ingest-repo` HTTP 接线。Flags：`--strict`、`--source-id <id>`、`--no-pull`、`--uninstall`、`--probe`、`--advance-only`（加 `--sync` 在推进后运行 `gbrain sync`），以及 `--check-target`（只读：对"更早一次设了 `GBRAIN_HOME` 的运行是否可能用错了 brain"报告 `TARGET: MATCH` 或 `TARGET: MISMATCH`；绝不打印数据库 URL）。 |
| `gstack-gbrain-home.sh` | source 而非执行。提供 `gstack_gbrain_config_path`，打印 gbrain 自己读的 config.json（`$GBRAIN_HOME/.gbrain/config.json`，否则 `~/.gbrain/config.json`），对 gbrain 拒绝的 `GBRAIN_HOME`（相对路径，或含 `..` 段）不打印任何东西。供 source 接线与 skill 启动使用。 |

### gbrain CLI（上游工具）

gbrain 自带这些，gstack 包装它们：

| 命令 | 用途 |
|---|---|
| `gbrain init --pglite` | 初始化本地 PGLite brain |
| `gbrain init --non-interactive` | 经环境变量初始化（`GBRAIN_DATABASE_URL` 或 `DATABASE_URL`）。绝不把 URL 作为 argv 传—会泄进 shell 历史。 |
| `gbrain doctor --json` | 健康检查。返回 `{status: "healthy"|"warnings"|"unhealthy" (older gbrain: "ok"), health_score: 0-100, checks: [...]}`。`--scope=brain`（gbrain v0.41.20+）跳过 skill 检查。 |
| `gbrain migrate --to supabase --url ...` | 把 PGLite brain 搬到 Supabase（无损，保留原样为备份） |
| `gbrain migrate --to pglite` | 反向迁移 |
| `gbrain search "query"` | 搜索 brain |
| `gbrain put "<slug>" --content "<markdown-with-frontmatter>"` | 写一个页面（title/tags 放在 `--content` 内的 YAML frontmatter） |
| `gbrain get "<slug>"` | 取一个页面 |
| `gbrain serve` | 启动 MCP stdio 服务器（Claude Code 与 Codex 的 MCP 条目运行的就是它） |

### 配置文件 + 状态

| 路径 | 里面有什么 |
|---|---|
| `~/.gbrain/config.json` | 引擎（pglite/postgres）、数据库 URL 或路径、API key。mode 0600。由 `gbrain init` 写。设置了 `GBRAIN_HOME` 时，gbrain 与 gstack 的 helper 改读 `$GBRAIN_HOME/.gbrain/config.json`。 |
| `~/.gstack/gbrain-repo-policy.json` | per-remote 信任三元组。Schema v2。mode 0600。 |
| `~/.gstack/.setup-gbrain.lock.d` | 并发运行锁：一个目录，其 `pid` 文件以 O_EXCL 创建（`gstack_lock_take`、`bin/gstack-lock.sh`），因此在 `mkdir` 误报竞态的地方也握得住。正常退出 + SIGINT 时释放。 |
| `~/.gstack/.brain-queue.d/` | gstack memory 同步的待同步记录—maildir 式 spool，一记录一文件。旧版的 `.brain-queue.jsonl` 在下一次排空时自动迁移。 |
| `~/.gstack/.brain-last-push` | 上次同步推送的时间戳（供 `/health` 计分） |
| `~/.gstack-artifacts-remote.txt` | 你的 gstack memory 同步远程的 URL（可跨机器复制；旧名 `~/.gstack-brain-remote.txt` 仍会读） |
| `~/.gstack/.setup-gbrain-inflight.json` | 为未来 `--resume-provision` 持久化状态预留 |

### 环境变量

| 变量 | 何处读取 | 作用 |
|---|---|---|
| `SUPABASE_ACCESS_TOKEN` | `gstack-gbrain-supabase-provision` | Management API 调用用的 PAT。每次设置运行后丢弃。 |
| `DB_PASS` | `gstack-gbrain-supabase-provision`（create、pooler-url） | 生成的 DB 密码。绝不进 argv。 |
| `GBRAIN_DATABASE_URL` | `gbrain init`、`gbrain doctor` 等 | Postgres 连接串（对我们是 Supabase pooler URL）。环境变量优先于 `~/.gbrain/config.json`。 |
| `DATABASE_URL` | `gbrain init`（后备） | 与 `GBRAIN_DATABASE_URL` 同语义；第二顺位检查。 |
| `SUPABASE_API_BASE` | `gstack-gbrain-supabase-provision` | 覆盖 Management API 主机。测试用它指向 mock 服务器。 |
| `GBRAIN_INSTALL_DIR` | `gstack-gbrain-install` | 覆盖默认安装路径（`~/gbrain`） |
| `GSTACK_HOME` | 每个 bin helper | 覆盖 `~/.gstack` 状态目录。重度测试用。 |
| `VOYAGE_API_KEY` | `gbrain embed` 子进程；gstack PGLite init | 设置时，gstack 以 `voyage-code-3`（1024 维）初始化 PGLite—Voyage 的代码专用 embedding 模型。在本代码库的符号查询上正面对胜 `voyage-4-large` 与 OpenAI `text-embedding-3-large`。A/B 数字见 CHANGELOG v1.43.1.0。 |
| `OPENAI_API_KEY` | `gbrain embed` 子进程 | 未设 `VOYAGE_API_KEY` 时，`gbrain sync` / `/sync-gbrain` 期间的 embedding 用它（gbrain 自动选择的后备，`text-embedding-3-large` 1536 维）。两个 key 都没有时，页面以结构方式导入（符号表、chunk）但语义搜索降级—你会在同步日志看到 `[gbrain] embedding failed for code file ...`。 |
| `ANTHROPIC_API_KEY` | `claude-agent-sdk`、付费 eval | 付费 eval（`bun run eval:bg:pr`）与任何对 Claude 的直接 `query()` 调用需要它。 |
| `GSTACK_OPENAI_API_KEY` | `lib/conductor-env-shim.ts` | Conductor 注入的后备。规范名为空时晋升为 `OPENAI_API_KEY`。 |
| `GSTACK_ANTHROPIC_API_KEY` | `lib/conductor-env-shim.ts` | Anthropic 侧同样模式。 |

## Conductor + GSTACK_* 环境变量

如果你在 [Conductor](https://conductor.build) 工作区里运行 gstack，**Conductor 会显式从工作区环境剥离 `ANTHROPIC_API_KEY` 与 `OPENAI_API_KEY`。** 在 `~/.zshrc` 或 `.env` 里设置没用—剥离发生在环境继承之后。要把可用的 API key 送进工作区，改为在 Conductor 的工作区环境配置里设 `GSTACK_ANTHROPIC_API_KEY` 与 `GSTACK_OPENAI_API_KEY`。Conductor 原样透传它们。

`lib/conductor-env-shim.ts` 在 gstack 侧架桥：作为副作用导入时（`import "../lib/conductor-env-shim";`），它把 `GSTACK_FOO_API_KEY` 晋升为 `FOO_API_KEY`，给任何看不见规范名的子进程。该 shim 已接进：

- `bin/gstack-gbrain-sync.ts` — 让 `/sync-gbrain` 拿到 OpenAI 做 embedding
- `bin/gstack-model-benchmark` — 让 `--judge` 运行无需手工环境映射
- `scripts/preflight-agent-sdk.ts` — 让付费 eval 的认证探测可用
- `test/helpers/e2e-helpers.ts` — 让付费 eval 找到 Anthropic

新增会打付费 API 或需要 gbrain embedding 的 TS 入口时，在顶部加同一行导入。贡献者清单见 [CONTRIBUTING.md "Conductor workspaces"](CONTRIBUTING.md#conductor-workspaces)。

`bin/gstack-codex-probe` 是 bash，不直接读这些—它依赖 Codex CLI 管理的 `~/.codex/` 认证。

## 安全模型

本 skill 触碰的每个秘密一条规则：**只用环境变量，绝不 argv，绝不记日志，绝不由我们写盘。** 唯一的持久存储是 gbrain 自己的 `~/.gbrain/config.json`，mode 0600—那是 gbrain 的纪律，不是我们的。

**代码强制：**

- `test/skill-validation.test.ts` 的 CI grep 测试在 `$SUPABASE_ACCESS_TOKEN` 或 `$GBRAIN_DATABASE_URL` 出现在 argv 位置时使构建失败
- CI grep 测试在 `bin/gstack-gbrain-supabase-provision` 出现 `--insecure`、`-k` 或 `NODE_TLS_REJECT_UNAUTHORIZED=0` 时失败
- provision helper 顶部的 `set +x` 防止调试追踪泄露 PAT
- Telemetry 载荷只含枚举的分类值（scenario、安装结果、MCP 选择加入、信任档）—绝无可能含秘密的自由格式字符串

**测试强制：**

- `test/secret-sink-harness.test.ts` 用一粒种子秘密运行每个处理秘密的 bin，断言种子绝不出现在任何捕获通道（stdout、stderr、`$HOME` 下的文件、telemetry JSONL）。每粒种子四条匹配规则：精确、URL 解码、前 12 字符前缀、base64。
- 同一测试文件里的阳性对照故意在每个覆盖通道泄漏种子，并断言 harness 抓住每一次。没有阳性对照，一个静默少报的 harness 会与正常 harness 无法区分。

**你仍可能泄露的**（v1 的诚实边界）：

- 把秘密粘进 `read -s` 之外的普通聊天消息，它就在会话 transcript 与任何宿主侧日志里
- 泄露 harness 不转储子进程环境—一个做 `env >> ~/.log` 的 bin 能逃过检测（v1 没有bin 这么做；grep 测试阻止它）
- 你的 shell 自己的 `HISTFILE` 行为归你的 shell，不归我们—我们从不把秘密传给 argv 所以它们不会经我们的代码落进去，但没人拦你把一个粘进裸 `curl` 命令

## 排障（Troubleshooting）

### 安装期间 "PATH SHADOWING DETECTED"

另一个 `gbrain` 二进制在 PATH 中排在了安装器刚链接的那个前面。安装器的版本检查抓住了它。任选其一修复：

- 不需要另一个就 `rm $(which gbrain)`
- 在 shell rc 里把 `~/.bun/bin` 前置到 PATH，让链接的胜出
- 把 `GBRAIN_INSTALL_DIR` 设为遮蔽二进制的安装目录并重跑

然后重跑 `/setup-gbrain`。

### "rejected direct-connection URL"

你粘了 `db.<ref>.supabase.co:5432` URL。那些是 IPv6-only，多数环境失败。改用 Session Pooler URL：Supabase dashboard → Settings → Database → Connection Pooler → **Session** → copy URI（端口 6543）。

### 自动开通 180 秒超时

Supabase 项目还在初始化。你的 ref 已打印在退出消息里。等一分钟，然后：

```bash
/setup-gbrain --resume-provision <ref>
```

skill 重新收集 PAT，跳过建项目，继续轮询。

### "Another `/setup-gbrain` instance is running"

你有一个过期锁目录。确信没有其他实例真的在跑：

```bash
rm -rf ~/.gstack/.setup-gbrain.lock.d
```

然后重跑。

### 策略文件上 "No cross-model tension"

你手工编辑过 `~/.gstack/gbrain-repo-policy.json`，留了旧式 `allow` 值？没关系。下一次读取时，gstack 自动迁移 `allow` → `read-write` 并加 `_schema_version: 2`。stderr 一行日志，幂等，确定。

### `gbrain doctor` 说 "warnings"

`/health` 把它当黄不当红。看 `gbrain doctor --json | jq .checks` 确认哪些子检查在警告。典型原因：resolver MECE 重叠（skill 名相撞）或 DB 连接尚未配置。

### `/sync-gbrain` 报 `OK` 但 `gbrain search` 搜不出语义结果

多半是导入期间 embedding 失败了。符号查询（`code-def`、`code-refs`）仍可用，因为它们不需要 embedding，但 `gbrain search "<terms>"` 落到降级的 BM25 路径。在同步输出里找这样的行：

```
[gbrain] embedding failed for code file <name>: OpenAI embedding requires OPENAI_API_KEY
```

修法是重跑前把一个提供方 API key 放进进程环境。代码优先 `VOYAGE_API_KEY`（设置时 gstack 默认 PGLite 用 `voyage-code-3`）；否则 `OPENAI_API_KEY` 后备到 `text-embedding-3-large`。裸 Mac shell 上，调用前从 `~/.zshrc` source key。Conductor 里，`lib/conductor-env-shim.ts` shim 自动把 `GSTACK_ANTHROPIC_API_KEY` / `GSTACK_OPENAI_API_KEY` 晋升为规范名；`VOYAGE_API_KEY` 则直接在你的 Conductor 工作区环境里设。重跑 `/sync-gbrain --code-only` 为已导入页面回填 embedding。

### `gbrain sync` 卡在一个 commit hash — `FILE_TOO_LARGE`

你树里的某个文件超过 gbrain 的 5 MB 硬上限（`gbrain/src/core/import-file.ts` 的 `MAX_FILE_SIZE`）。常见元凶：响应重放缓存、截屏、大 JSON fixture。gbrain 对代码同步不理 `.gitignore` 式排除清单；唯一的旋钮是确认该失败：

```bash
gbrain sync --source <source-id> --skip-failed
```

水位线越过问题 commit。同一文件再变就再失败；发生了就再 skip 一次。

### ZeroEntropy embedding 在 2026 年 9 月 4 日后停摆

ZeroEntropy 被 Notion 收购，其托管 API 于 **2026 年 9 月 4 日**停服（新注册已禁用）。配置了 `zeroentropyai` embedding 配方的 gbrain 在那之后仍继续导入页面，但 embedding 静默失败—页面以结构方式落地，没有语义搜索。你的 `~/.gbrain/config.json` 点名该配方时，接线 helper 会警告；在截止日之前迁移到另一提供方（经 `VOYAGE_API_KEY` 的 Voyage，或经 `OPENAI_API_KEY` 的 OpenAI）。细节、自托管注意事项与迁移讨论：[garrytan/gstack#2365](https://github.com/garrytan/gstack/issues/2365)。

### PGLite → Supabase 切换卡住

兄弟 Conductor 工作区里的另一个 gstack 会话可能经其前导的 `gstack-brain-sync` 调用握着你本地 PGLite 文件的锁。关掉其他工作区，重跑 `/setup-gbrain --switch`。超时以 180 秒为界，你绝不会真的永远等下去。

## 为什么这样设计

**为什么用 per-remote 信任三元组而不是二值 allow/deny？** 多客户顾问需要不带写回的搜索。上午做客户 A、下午做客户 B 的自由开发者，不能让 A 的代码洞见泄进 B 可搜索的 brain。read-only 干净地解决了它。

**为什么不把 gbrain 打包进 gstack？** gbrain 是一个独立的、活跃开发的项目，有自己的发布节奏、schema 迁移与 MCP 面。打包意味着 gstack 必须给 gbrain 更新设闸，拖慢 gbrain 改进到达用户。分开但集成让各自按自己的节奏发布。

**为什么 `gbrain init --non-interactive` 经环境变量而不是 flag？** 连接串含数据库密码。作为 argv 传会把密码落进 `ps`、shell 历史与进程列表。环境变量交接把秘密留在进程内存里。gbrain 同时支持 `GBRAIN_DATABASE_URL` 与 `DATABASE_URL`；我们用前者避免与非 gbrain 工具相撞。

**为什么 PATH 遮蔽要硬失败而不是警告继续？** 被遮蔽的 `gbrain` 意味着之后每条命令调用的都是我们刚装的那个以外的二进制。那是静默的版本漂移 bug，数周后以神秘的功能缺口浮出。设置 skill 只有一件事—装好一个能用的环境。拒绝装进坏环境才是设置 skill 的正确行为。

**为什么不自动导入每个仓库？** 隐私 + 噪音。摄取你碰到的每个仓库的自动导入前导 hook 会：(a) 未经同意把工作代码泄进共享 brain，(b) 用一次性仓库塞满搜索。per-remote 策略把摄取变成显式的、逐仓库的决策。`/setup-gbrain` 今天不安装任何自动导入 hook—但策略库对将来加一个是向前兼容的。

## 相关 skill + 下一步

- `/health` — 在其 0-10 综合分里含一个 GBrain 维度（doctor 状态、同步队列深度、上次推送时长）。gbrain 未安装时省略该维度；在非 gbrain 机器上运行 `/health` 不会惩罚这个选择。
- `/gstack-upgrade` — 保持 gstack 自身最新。不独立升级 gbrain。gbrain 默认装最新 HEAD；要刷新，在你的 gbrain 克隆（默认 `~/gbrain`）里 `git pull` 并重跑 `/setup-gbrain`。需要可复现时用 `gstack-gbrain-install --pinned-commit <sha>` 钉住特定 commit。低于最低已测版本的安装被拒绝。
- `/retro` — memory 同步开启时，每周回顾从 gbrain 拉学习记录与计划，让 retro 引用跨机器历史。

运行 `/setup-gbrain`，看看哪些能站住。
