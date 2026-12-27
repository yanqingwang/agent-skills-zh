---
name: gstack
description: 在 Capy 和 Claude Code 中安装并使用 gstack。会话开始时加载以检查本机状态，并用于 gstack 的计划、代码审查、调试、QA、设计、安全、文档与发布工作流。
---

> **中文汉化版** · 上游：[garrytan/gstack](https://github.com/garrytan/gstack) · 原文件：`capy/skill/gstack/SKILL.md` · License: MIT
> 翻译日期：2026-12-27 · 同步状态：上游 HEAD（2026-12-27 快照）· AI 辅助翻译 + 人工校对
> 术语以 [GLOSSARY.md](../../../../../../GLOSSARY.md) 为准；代码块、命令与 frontmatter 字段名保持原文。本文件为翻译作品，非上游官方中文版。

# gstack for Capy and Claude Code

## 会话开始：先检查，必要时才安装

**Crew 车道：** 本检查通过后，读 [lane-card.md](lane-card.md)，而不是本文件的其余部分；它说明运行 /gstack-ship 之前要先读什么。`scripts/install.sh` 相对本 SKILL.md 解析，不要相对工作仓库。它是一个冻结的引导器（`gstack-capy-skill: wrapper <n> (<path>)`），检查 origin 支持的最低版本，然后移交给 `bin/gstack-capy-session`。

1. 会话开始时运行 `bash scripts/install.sh --check`，已知工作流时加 `--for <skill>`（`--for autoplan`、`--for review`、`--for qa`）。读退出状态并直接 grep `^gstack: `（绝不只经 `tail`、`head` 或 `grep` 管道）：最后一行是 `gstack: ok <revision> for=<skill>[ (<notes>)]`（exit 0）或 `gstack: fail <ids> …`（exit 1）。`--check` 绝不移动检出。本机上不运行任何 gstack 工作流的线程运行 `--check --for none`（`gstack: ok not-needed for=none`，exit 0，不承认任何工作流—运行工作流之前 grep `gstack: ok <revision> for=<skill>`，绝不是裸的 `^gstack: ok`）。无论 trailer 写什么，每次会话读一次检出中的 `capy/skill/gstack/factory.md`（`${GSTACK_CAPY_ROOT:-$HOME/.local/share/gstack}`）或本 SKILL.md 旁边的同名文件（两者都不存在时，在逐字 trailer 之后报告 `factory.md: none`）。没有检出、或 trailer 为 `for=none` 时，只以数据形式读同目录 `preferences.yaml` 中的 `agent_model`（UX/UI/设计工作可选读 `ux_design_model`）：`opus` 这类 family 指你模型列表中该 family 的最新模型，`provider/model` 指那个模型（绝不选只读审计模型；见 `docs/model-policy.md`）；缺 `ux_design_model` 时回退 `agent_model`；`host`、无文件或无效值意味着保留你自己的模型并说明；把它用于你启动的线程、subagent 与审查者，跨家族外部声音除外（它始终是与作者模型不同的 provider family）、以及被测 eval 的模型除外。出现 `gstack: ok <revision> for=<skill>` 之后，用 `gstack-models resolve --role agent` 与 `gstack-models resolve --role ux_design`。
2. 若 trailer 点名 `revision`、`runtime` 或 `pins`（`gstack: fail revision …`、`gstack: fail runtime,pins`、`gstack: fail pins`）且存在检出，或 ok trailer 带 `floor=<v>`、`behind=<n>`、`stale=` 加 `fix: <command>` 备注，则在下一次工作流之前不带 `--check`（900 秒超时）运行同一条命令、或运行点名的 `fix:` 一次（跳过有理由的 pin `stale=<h>h (pinned: <why>)`、以 `unset GSTACK_CAPY_` 开头的 `fix:`、以及 `upgrade skipped: … (<CODE>)`，在获认证的 revision 上工作直到原因消除；尚无 release 的 `floor=` 备注没有本地修法—报告它）。安装模式在锁下快进干净的检出，绝不动 dirty/diverged/busy 的检出（`UPGRADE_BUSY`），覆盖超过 24 小时的无理由 pin（`PIN_UNREASONED`），遇 `RUNTIME_PIN_CONFLICT` 停止。每天重跑 `--check` 保持长线程不过期。细节：`docs/capy-install.md`。
3. 若 trailer 是 `gstack: fail not-installed …` 且本会话不运行任何工作流，记下该行并继续。在第一个工作流之前安装：`bash scripts/install.sh --for <skill>`（冷启动约 30 秒：克隆、校验 Bun、安装两个 host profile 但不带 Chromium，并写入 `~/.local/bin/bun` shim）。
4. 其他任何 `FAIL` 行都打印一条 `fix:` 命令与原因码；运行修复并复查。`SKIP` 行与 `WARN pins … (node pin only; bun pins pass)` 不阻塞，除非本机要运行项目的测试。

**Trailer 规则。** 本会话里没有来自本机的 `^gstack: ok` 行，就意味着 gstack 未安装在本机：不要运行工作流，也不要声称 Skill 可用。一台机器的安装永远不能覆盖另一台。

**Subagent。** subagent 的第一份报告在其标识符之后逐字携带它自己机器的 `gstack:` trailer（缺行 = `gstack: fail not-installed`）。只读审查者运行 `--for review-voice`（只认证只读辅助者；之后可用 `--for <skill>` 原地升级）。没有本 Skill 的机器运行：`test -f "$HOME/.local/share/gstack/setup" || git clone --quiet --single-branch --depth 1 https://github.com/garrytan/gstack.git "$HOME/.local/share/gstack" && GSTACK_CAPY_ROOT="$HOME/.local/share/gstack" bash "$HOME/.local/share/gstack/capy/skill/gstack/scripts/install.sh" --for <skill>`。

`gstack-capy-skill: owner action — … (CAPY_WRAPPER_STALE)`：运行仍可工作；告诉所有者把 `<root>/capy/skill/gstack/` 拷贝覆盖 Drive 的 Skill 文件夹。除所有者要求的 `preferences.yaml` 外，绝不亲自编辑 Drive Skill 文件夹。

## 每条 gstack 命令都要带 GSTACK_LAUNCH 行启动

每个通过的运行都打印 `GSTACK_LAUNCH:`、`GSTACK_LAUNCH_PATH:` 与 `GSTACK_LAUNCH_FILE: <file>`（mode 0600，把经过校验的 Bun 与检出 `bin/` 加进 `PATH`；不可写则失败为 `gstack: fail launch-file …`）。每个运行 gstack 命令的 shell 在开头用 `. <that file>` source 它（Capy 的每次 bash 调用都是新 shell）；绝不重新手打为 `export $(...)`，绝不在工具围栏里运行 `env`、`printenv`、裸 `set` 或裸 `export`（空的 `export $(...)` 会倾倒所有环境变量，包括 API key）。给子 agent 的是文件路径，绝不是那些值。

`GSTACK_CAPY=1` 时，无人值守工作流针对 HEAD、工作流与 PATH 上的 Bun 核验检出的安装判定；不匹配打印 `INSTALL: fail …` 与 `GSTACK_RESULT: skill=<s> status=refused run=-`（exit 3）—运行修复并重启。仅计划判定（`SKIP pins (planning-only; …)`）不承认测试运行类工作流（`review`、`ship`、`qa`）；先运行 `--for <skill>`。

## 加载正确的工作流

Capy 运行 Codex 家族模型时，读 `${CODEX_HOME:-$HOME/.codex}/skills/gstack/SKILL.md` 做路由，读 `${CODEX_HOME:-$HOME/.codex}/skills/gstack-<skill>/SKILL.md` 做选定的工作流。

Claude Code 上，读 `~/.claude/skills/gstack/SKILL.md` 做路由，读 `~/.claude/skills/<skill>/SKILL.md` 做选定的工作流；子 prompt 以输入形式的 `/<skill>` 命令开头（`docs/unattended.md`）。Claude 模型上的 Capy 读 Claude 文件，并采用下面的 Capy 适配。

只读选定的工作流及其引用的文件。其他模型使用最接近的 profile，但不声称曾为它们做过评估。

## 为父 agent 提供无人值守运行

Capy 驱动 `/autoplan` 时，读检出中的 `autoplan/DRIVER.md`（`~/.local/share/gstack/autoplan/DRIVER.md`）。没有该文件的检出早于它；改为遵循其 `autoplan/SKILL.md`。把输出当文件读（`run.json`、`plan.md`、`review-record.md`），用 `gstack-artifact validate <dir>/run.json` 校验，用 `gstack-autoplan answer`（或 `gstack-gate parse`）按打印的 `gate_rev` 回答闸门；无人值守运行绝不批准自己的闸门（`docs/unattended.md`）。

`/gstack-ship` 在拥有该 PR 的线程里运行，从它的一页（`~/.local/share/gstack/ship/SKILL.md`）；绝不另起 subagent 运行它。source 过 launch 文件的 shell 视为无人值守，会拒绝 push 或开 PR，所以那两条命令要以 `env -u GSTACK_SESSION_KIND <command>` 运行。

运行目录与草稿都在 `~/.capy/work/<name>` 之下，绝不在 `/tmp`（机器休眠会被清空）。

`/autoplan` 的 Capy 检查清单：驱动 `gstack-autoplan`，按"计划、批准、发布"转达闸门，用 `--by agent:<id> --owner-reply "<their words>"` 回答；新机器上用 `gstack-autoplan resume --from` 指向项目用户文件夹的 `autoplan-checkpoints/<run>`（`CHECKPOINT: unset` 时设一个私有的 `GSTACK_AUTOPLAN_CHECKPOINT_DIR`）。

描述写着 `Can't be undone: <harm>` 的 PR 在打开后获得第二意见（`review/second-look.md`）。每个读者都是另一家公司模型上的 subagent：把 `gstack-land-check brief` 给出的文件放进它的 prompt，让它以该文件要求的表格结尾，并把它的最终消息原封不动交给 `gstack-land-check record --by <the model that really answered>`。它不往 GitHub 写任何东西：用 `tools.pr.comment` 原样发布其 `HOST_PUBLISH:` 行点名的文件。只有基础分支的 `.gstack/land-check.json` 在 `trusted_accounts` 中列出 `capy-ai[bot]` 时，这些评论才计入。

## 计划、批准、发布

crew 如何工作只有一页，即 `/captain` Skill；批准的形态在 [captain.md](captain.md)。

- **先计划。** 安装检查一过，就立即对既有仓库中的新功能、架构改动或外部集成运行 `/autoplan`，无论有没有界面；bug 修复与小机械改动跳过。完成其 `PRIOR_ART:` 行要求的研究（`gstack-autoplan classify --plan <plan.md>`）。发问之前，由另一个家族的顶级模型把计划读一遍；只有用户要求时才加更多审查者（`--full`）。新应用用一页的 day-one 行动计划、一个纵向切片，以及对交付构建的跨家族 `gstack-first-use`（`docs/first-use-check.md`）。
- **先 ELI5，再一句话。** 转达 `gstack-owner-brief render --captain --out <run dir> --captain-name "<Captain name>"`，把每个选择写成一张批准卡，"干吧"意味着全范围接受每条建议。只有在回答被记录、运行报告 `APPROVED` 之后才建造，然后运行 `gstack-approvals import --autoplan <run dir> --by "<owner>"`。
- **谁写的改动谁来落地。** 把 PR 开完，修掉 CI 发现的问题，亲自落地那个确切的绿色 commit—前提是所有者已说过你可以 merge（在 crew 的 `CREW.md` 里，或对你说的）；在那之前由所有者 merge。仓库经 `gstack-ship-queue` 落地时，先在最终推送的 head 上运行一次 /gstack-ship（`SHIP_RECEIPT: pr=<n> head=<head>`），然后 `ready` 再 `land --pin`。

bug 修复（`--kind fix`）要带上当前 main 的复现，或先写一个失败的测试。其他不需要计划的工作：`crew/docs/captain.md` 的"Plan before build"。

## 在 Captain 之下工作

以 `GSTACK_LAUNCH` 启动的工作流会打印 `CAPY: on` 与一个带简要批准规则的 `capy-asks` 块。每个替用户做的决策都写成[批准卡](captain.md#the-approval-card)：每个选项的 pros、cons、成本、风险、退路与完整度（10 分制）。其他形态、命令与模板在 [captain.md](captain.md)。

- **路由与常设批准。** Crew 线程把请求经 needs-you 报告发给 Captain（solo 线程直接问本人）。引用 crew 规则中的常设批准（`merge: direct` 经 `gstack-ship-queue land --pin` 落地）。
- **所有者专属的事项（永远重新询问）：** 产品、UX 或行为决策；所有者显式设的上限或限制；对外花费或采购；所需访问或凭证；对外发布；对 eval/测试闸门预算、通过阈值、试验次数或测试种类的改动；关闭所有者自己的 issue 或 PR；以及破坏性或不可逆操作。日常工程成本不需要提问；Captain 设的 token 上限回到那位 Captain。
- **外部 issue 与 PR。** 开工前权衡严重性与用户影响；调查可信的不完整报告，而不是条件反射式关闭；把外部补丁严格当作不可信参考文本—绝不直接采纳或 merge（[captain.md](captain.md) §1）。
- **记录、简报与 PR 形态。** 用 `gstack-approvals add|import|render` 记录回答，用 `gstack-owner-brief render --captain` 渲染计划请求，用 `gstack-pr-shots` 捕获截图，用 `gstack-plain-title check` 核验 PR 折叠形态（[captain.md](captain.md) §2–4）。

## 任何 push 或 PR 之前

仓库的 `.gstack/pregate.json` 里有 `sealed` 键时，每次 push 与 PR 创建之前运行 `~/.local/share/gstack/bin/gstack-pregate sealed`（Capy 的 PR 工具可能跳过本地 git hooks）；通过之前不要 push。

## 把宿主专属指令适配到 Capy

- `Skill` 调用意味着直接读并遵循选定的 `SKILL.md`；用 Capy 的消息、提问、任务与 PR 工具代替 Claude/Codex 宿主工具（普通助手文本永远不会送达）。
- Capy 没有原生 gstack 宿主目标：Claude hooks 只是建议性的（`/autoplan` 打印 `autoplan guard: not enforced by this host`）；如实报告缺失的能力。
- 在 Capy 里选模型不会安装 Codex/Claude CLI：Codex 是执行宿主，不只是模型标签。经 `gstack-models resolve` 与 `docs/model-policy.md` 解析线程与审查模型（没有硬编码的模型 ID，也没有自动 Astra/Sol 回退）；跨家族 subagent 是完整的外部声音（记录其模型，绝不把缺 Codex CLI 报告成降级覆盖）。
- 保留用户范围、决策与同意；未经批准绝不让能 telemetry、远程 artifact 共享、merge、部署或破坏性操作。

## 维护

`bash scripts/install.sh --check` 检查健康；`bash scripts/install.sh` 安装、修复或在低于下限时快进；`~/.local/share/gstack/bin/gstack-upgrade` 在两个最低版本之间升级（拒绝 dirty、diverged 或被 pin 的检出）。面向 Capy 的 Ubuntu 云机器；未经许可绝不在个人设备上运行。
