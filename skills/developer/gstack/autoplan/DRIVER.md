<!-- AUTO-GENERATED from autoplan/DRIVER.md.tmpl — do not edit directly -->
<!-- Regenerate: bun run gen:skill-docs -->
> **中文汉化版** · 上游：[garrytan/gstack](https://github.com/garrytan/gstack) · 原文件：`autoplan/DRIVER.md` · License: MIT
> 翻译日期：2026-12-27 · 同步状态：上游 HEAD（2026-12-27 快照）· AI 辅助翻译 + 人工校对
> 术语以 [GLOSSARY.md](../../../../GLOSSARY.md) 为准；代码块、命令与 frontmatter 字段名保持原文。本文件为翻译作品，非上游官方中文版。

# /autoplan 驱动文件：由父 agent 把一份计划一路跑到其审批步骤

当你是（任何宿主上的）父 agent，要通过保存状态的 `gstack-autoplan` 驱动一次无人值守 /autoplan 运行时，读本文件而不是 `autoplan/SKILL.md`。默认情况下你一次写成计划，另一家族的一个顶级模型读它一次，所有者批准它。命令位于 `<root>/bin/`，`<root>` 是持有这个 `autoplan/` 目录的文件夹；`gstack-autoplan --help` 与第一次 `next` 会打印 `DRIVER: <root>/autoplan/DRIVER.md`。
每条命令都带着安装器打印的 `GSTACK_LAUNCH` 赋值运行：在运行命令的 shell 里 `. <它打印的 GSTACK_LAUNCH_FILE>`，绝不在工具围栏里用 `export $(...)`、`env`、`printenv` 或裸 `set`（裸 `export` 会打印每个变量，凭证在内）。只读打印的行与文件，绝不读散文：每个工作流命令都以 `GSTACK_RESULT: skill=autoplan status=<s> run=<dir>` 结尾，每条错误行以 `(<CODE>)` 结尾。

## 先做研究

在你设计一个可能已存在的东西之前，先找它。写一份点名请求及其触及文件的草稿，然后运行 `gstack-autoplan classify --plan <draft>`。它的 `PRIOR_ART:` 行说明这次变更需要多少研究，无论有没有界面：`skip`（bug 修复、docs、小的可逆或机械编辑）不需要；`standard`（新功能，或超过 5 个文件）需要下面五个答案，各一行；`deep`（auth、存储数据、金钱、无法撤回的外部效果、多个子系统、公共 API）需要完整版，含两张表。研究由你来做。审批步骤会向所有者告知工具发现的每一个缺口。

1. **计数。** `gstack-autoplan prior-art init --out <dir> --plan <draft>`，`<dir>` 与你将给 `next` 的相同。每次搜索或抓取之后，失败的也算：`prior-art record --out <dir> --kind search|verification|substantive --ok|--failed [--http-status <n>] [--source-id <name>] [--decision-changing]`（`substantive` 是你读过的一个来源；`verification` 核实关于它的一个主张）。每轮之后：`prior-art pass --out <dir> --would-flip yes|no --rationale "<why>"`，遇到第一个 `no` 即停。限额（`standard`：6 个来源、10 次调用、3 次搜索、5 分钟、3 轮；`deep`：12、20、5、10、5）是上限，绝不是目标。触到限额时命令 exit 3：停下，仍悬而未决的用 `--open-fork "<question>"` 记录。审批步骤会逐一向所有者请教。
2. **先看这里：** 本仓库，然后内部与共享库、官方规格与文档，再开源仓库及其 issue 与 changelog。社交帖子是线索，绝不是来源。**声称之前先核实：** 没打开过的搜索结果是 `snippet_only`；失败或超时的页面是 `failed_fetch`，仍留在表中；对 pull request 或 issue，从 API 读 `state`、`merged`、`draft` 与 `closed_at`，把已关闭、是草稿或未合并的称为 `unmerged_proposal`，绝不称规格；对 license，读仓库自己默认分支上的 `license.spdx_id`。
3. **写下来**，放在 `## Implementation plan` 之内的 `### Prior art & build-vs-reuse` 下。**Q1：** 这里与外部已经存在什么？**Q2：** 对每个严肃候选给 `reuse`、`adapt`、`build` 或 `skip`，附其 license、维护负担、安全与运维契合度。**Q3：** 反对你所选方向的最强证据。**Q4：** 研究改变了什么，做成表 `| Decision | Changed (yes/no) | Origin | Note |`：Origin 为 `brief/baseline`、`internal peer/code audit`、`engineering judgment` 或 `external primary source`；没改变任何东西的行以 `Unchanged (justified): <why>` 作 Note；`External decision shifts: <n>` 等于来自外部一手来源的已改变行数；设计早已写好时加 `Overlay on existing design: yes`。**Q5：** 你停在哪里：轮数、调用（search、verification、substantive、failed）、改变了决策的来源与只确认了决策的来源，以及每轮的 `Invariance check: would another pass flip a disposition, license constraint or architectural fork? <yes|no>, because <why>.`
4. **列出你核查过的东西**（`deep` 总是列；`standard` 在外部候选严肃时列）：`| Candidate | Kind | Claim Status | URL | HTTP | Cited As Spec | API Fields |`。Kind 为 `pr_or_issue`、`repo_license`、`search_snippet` 或 `spec_or_doc`；Claim Status 为 `verified_live`、`failed_fetch`、`unmerged_proposal`、`snippet_only` 或 `unverified`；API Fields 为 `key=value` 对（`state=closed merged=true draft=false default_branch=main license.spdx_id=MIT`）。然后 `gstack-autoplan prior-art check --plan <plan.md>` 点名每一行夸大其词的地方。修行或修主张：`deep` 计划上 `next` 与 `revise` 会在写入任何东西之前拒绝它（`PRIOR_ART_CHECK_FAILED`）。

## 默认运行

1. **写计划，一次。** 先研究（如上）。然后自己想透，不用子代理。这是正确的问题吗，已经存在什么？往远想：什么结果对这个人的价值大 10 倍，代价是什么？把最好的那个放在 `## Big decisions` 下，写成 `Bigger outcome (recommended off): <what, what it takes>`，或说明没有值得的。然后规划满足他们要求的那个最小版本。什么会失败，哪些测试证明它，人们或开发者会看到什么？它携带 `## ELI5`（5 到 10 句平实的话）、`## Before → after`、`## Why it matters`、`## What caused this work`、`## Big decisions`、一个 `## Implementation plan`、一个 `## Review record`，以及这四个小节—审批步骤总会展示它们：

```markdown
### Alternatives
<each other way you considered, and why this one>
### Trade-offs
<what this choice costs>
### What can't be undone
<"Nothing: <why>", or what stays done after a revert: data lost for good, private data exposed, access widened, money spent, a message sent, a release published>
### What's still uncertain
<what you do not know yet, or "Nothing: <why>">
```
   缺任何一节的计划在写入任何东西之前被拒绝（`PLAN_DISCLOSURES_MISSING`）。在 "What can't be undone" 下，判断计划错了会发生什么，而不是代码能否 revert。
2. **`gstack-autoplan next --out <dir> --plan <plan.md> --native-model <the model you are>`.** 另一家族的一个顶级模型读整份计划，一次。它打印 `ATTEMPT: <id> phase=plan voice=outside prompt=<file> result=<file> model=<id>`：把那个 prompt 交给该模型上的一个子代理，或你能启动的、家族不同于你的最新顶级模型上的子代理。本回合内等待它，然后 `submit --out <dir> --phase plan --voice outside --result <file> --model <its model> --attempt <id>`。无法启动这种子代理的宿主，用带同样 flags 的 `run` 代替 `next`：它经其 CLI 或 API key 触达模型并替你提交。两者都不能跑时，`submit … --unavailable "<why>"` 然后继续：审批步骤会说明没有其他模型读过计划及原因。绝不为它等待，也绝不把自己家族作为读者提交。`REVIEW: none` 表示所有者的设置或本次运行的 flags 关掉了这次读取。bug 修复不需要计划：`next --kind fix` 以 `status=skipped run=-` 结束，PR 仍带上该 bug 的证明。
3. **逐条回应 `POINT:`，然后转发请示。** 你同意的修进计划文件，并在 `## Review record` 下每点一行：`- F1: fixed: <what changed>` 或 `- F2: kept: <why>`。运行打印出的 `revise`：你保留的严肃论点变成带双方观点的所有者选择题，且不会启动第二次读取。然后发送打印出的 `RELAY: gstack-owner-brief render --captain` 输出（不在 Capy 上则发送该命令的输出）。它会点名读了计划的模型以及因此改了什么。绝不声称比它说的更多。在 Capy 上，先把每个带字母的选择写成审批卡片（`capy/skill/gstack/captain.md`，The approval card），其余原样发送。
4. **闸门，无人值守。** 绝不凭自己的判断批准它：没有所有者回复，运行停在 `status=gate_pending`。记录一个转发给你自己的所有者回复，绝不把命令塞给他们本人：`gstack-autoplan answer --out <dir> --gate-rev <n> --reply "<reply>" --by agent:<id> --owner-reply-file <file of their words>`。`--by human` 表示 token 是所有者亲手输入、无需原话文件；不带 `--by` 的无人值守运行拒绝（`ANSWER_BY_REQUIRED`）。在那份答案之前什么都不构建。
5. **变更。** `APPLY: <id> <title> -> <change>` 行是所有者接受的变更：编辑计划，然后 `revise --incorporates <ids>` 应用它并批准。所有者要别的：编辑计划，`revise --out <dir> --plan <plan v2>`，再转发新闸门。任何编辑都不会再启动一次读取。
6. **`export`**，然后 `gstack-artifact validate <dir>/run.json`，然后构建。该读取不写任何 review 行，因此之后没有任何东西会把它当作代码审查。

**首个版本**（有 `### Day one` 小节或 `--first-version`）：计划在 `### Owner's words` 下引用所有者，每人一条、每条一句，`- <who>, <when>: "<words>" → does it | choice[; size: <n>][; leave out: <reason>] | ruled out <date>: "<ruling>"`（`<date>` 以其 id 引用唯一记录在案的所有者回复，时间格式 `YYYY-MM-DD HH:MMZ`，或当天他只有那一条回复时用日期；该裁定只有在那条回复确实持有它时才对审查者成立，否则闸门问他，并推荐它）；闸门给本版本没有完全做到的每条引文与每一处裁剪各一个字母，五个 day-one 行引用 `owner words <n>`，交付的构建在请所有者试用之前先经 `gstack-first-use` 从他将使用的安装链接过关，完成一个真实任务且没有本地副本顶替（[docs/first-use-check.md](../docs/first-use-check.md)）；全新应用先以至多 $250 与 3 线程证明一段可工作的切片，再上大的多线程构建。**任何计划上**，把所有者要求而计划未做的写成 `### What it won't do yet` 下的 `- Asked for: <what>[; size: <n>][; leave out: <reason>]`（或在裁剪处引用 `owner words <n>`）：闸门把它变成自己的带字母选择，除非该行给了理由，否则推荐构建，captain brief 会拒绝漏掉任何一条的闸门。

## 当有人要求更多审查者

在第一次 `next` 上加 `--full`（适用的每个阶段，native 与 outside 声音都有）、`--ceo-only` 或 `--crossfire 1|2|3`。绝不自行添加。运行保持它启动时的模式，旧版 gstack 启动的运行保留其审查者并同样方式收尾。

顺序：ceo → design → eng。design 只在有 UI 范围时运行，eng 总是运行且最后。
第一次 `next` 上的范围 flags：`--ui`、`--no-ui`、`--docs-only`、`--first-version`。
第一次 `next` 打印 `SCOPE: ui=… (terms; visual; files) docs_only=yes|no (<s>) source=ui:<s>`（`<s>` 为 `flag`、`marker` 或 `detected`）。Docs-only（`--docs-only`，或每条 Implementation-plan 路径都是 README*、CHANGELOG*、TODOS*、docs/** 但非 docs/*-policy.md，或 skill 目录之外的其他 markdown）只以 native 声音跑 CEO，然后 eng。UI 需要一个已渲染的文件路径（含持有带标签 `html`、`css` 或 `svg` 模板的具名非测试 `.ts`/`.js` 文件，如 Lit 或 htm），或 Implementation plan 里视觉名词旁的 UI 术语。想让后续对同一计划的运行保留这些 flags，自己把打印的 `SCOPE_PIN:` 标记（`<!-- gstack-autoplan-scope: … -->`）加为计划的第一行；gstack 绝不写计划。

1. `classify` 与第一次 `next` 打印 `CROSSFIRE_PLAN:`（1 席小的可逆变更，2 并列不同家族的 standard/large 窄议并防范围蔓延，3 并列不同家族的不可逆风险前置，不论 diff 大小；`--ambition` 正交）加上 `PRIOR_ART:` 行（"先做研究"）；每个审查者的 prompt 都带上计划研究说了什么、缺在哪里。`next` 为每个声音打印一条 `ATTEMPT: <id> phase=<p> voice=native|outside|seat-2 prompt=<file> result=<file>`。把 native prompt 派给你模型上的子代理，把 outside prompt 派给另一模型家族（打印了 `seat-2` 时再派给第三个不同家族），并行—绝不在 Crossfire 之上再叠一层独立的 Outside Voice pass。各自写入 `result=`。第一次 `next` 还打印 `REVIEW_ESTIMATE:`。**Outside 声音，无人值守。** 已存的 `codex_reviews: enabled` 是所有者对把每个阶段的审查输入发给外部模型的长期同意（`next` 打印 `OUTSIDE_CONSENT: given by codex_reviews=enabled`），所以运行该 outside 尝试：前导的无人值守同意规则不覆盖它，你也绝不以同意或数据离机为由把它 `--unavailable` 关掉。运行器自身会强制 `disabled` 或不可读配置（`OUTSIDE: <phase> not_run reason=consent_missing`，无 outside 尝试）；未设置的 `codex_reviews` 保持既有处理。在本回合内前台运行该声音：`gstack-outside-voice run ... --timeout-ms 540000`，工具自身超时设得更高（Claude Code Bash `timeout: 600000`），或一个你等待的子代理。绝不 `run_in_background`，绝不监控器，绝不为等它结束本回合：无人值守会话随其回合结束。声音失败时，`submit --voice outside --unavailable "<line>"` 带匹配行，同回合继续，native 声音照常计数：**认证失败：** stderr 含 "auth"、"login"、"unauthorized" 或 "API key" 时："Codex authentication failed. Run `codex login` to authenticate." **超时：** "Codex timed out after 9 minutes and was terminated; this pass produced NO findings." 超时的 pass 是 MISSING COVERAGE，不是无瑕通行—明确说出来，而不是当作 Codex 已审查继续。**空响应：** "Codex returned no response. Stderr: <paste relevant error>."
2. 每席恰好提交一次（`BOUND:`、`--voice` 或 `--seat`）。全部计划席位终结即关闭阶段（`PHASE_CLOSED:` + `CROSSFIRE_COVERAGE:`；已核实证据压过未核实异议；缺席席位诚实警告，绝不伪造共识）。
3. 重复 `next` 直到 `status=gate_pending`（`GATE: gate_rev=<n>`）；用 `gstack-gate render <dir>/gate.json --all` 渲染它，并随 `GATE:` 下打印的两条成本行转发每一页：`GATE_SPEND:`（已花、最坏情形、上限、余量、尝试次数；宿主子代理尝试按 unknown 计价并在其预留时计数，所以从宿主的成本视图引用其真实数字）与 `GATE_REC_COST:`（`rec` 可重开的阶段及其估算，上界；`--json` 中的 `gate_cost`）。
   把 `rec`（每条推荐，含计划变更）作为默认提供。`GATE_WILL_REOPEN_REVIEW: yes` 表示回答会重开审查，现在转发可能让所有者答两次：把不需要所有者的修复折进第 2 稿，在闸门 pending 期间运行 `revise --out <dir> --plan <draft 2>`，循环 `next`，再转发那个闸门。提前转发（`gstack-owner-brief render --captain --allow-reopen`）只用于真正的产品分叉（让这一轮白做），或该 revise 打印 `reopened=none` 或没有需要所有者的东西时。
4. 像默认运行那样回答闸门。`APPLY: <id> <title> -> <change>` 行是已接受的计划变更（状态 `amend_pending`）：编辑计划，然后 `revise`（打印的 `NEXT:` 点名它），或该行说不需要改计划时 `revise --settle <id>`。在那之前 `next` 以 `PLAN_AMEND_PENDING` 拒绝，`export` 不会把运行标记为完成。
5. `REOPENED: <phases>` 意味着再循环 `next`（eng 最后）。`APPROVED:` 意味着 `export`（`DISPATCHES: <n> est_input_tokens=<k>`，相对值）。
6. 轮数：无限制；变更过的计划还有 High 或 Critical 发现未决时，再跑一轮。决策全部落在 High 以下的 `revise` 打印 `APPLIED: <ids> without re-review (below High)`。只有用户亲手输入的 `--max-rounds` 且 High 未决时，`ESCALATE: evidence sufficient, decision needed`：转发它。
7. Carry-forward（[docs/unattended.md#carry-forward](../docs/unattended.md#carry-forward)；第一次 `next` 上 `--no-carry-forward` 退出）：之后不再问新东西的闸门沿用其前一闸门记录的所有者原话（先 `CARRIED:`，再 `APPROVED:`）；只加平实 ELI5 行的计划编辑按 K1 的 `autoplan-regate` 不停（`NO_STOP:`；/gstack-ship 之前运行 `gstack-no-stop import --from <dir>/no-stop.json`）；`CARRY: no (<why>)` 留给所有者；`CARRY_CHECK:` 意为另一模型家族的一位审查者读打印出的 delta prompt，然后 `check --out <dir> --attempt <id> --result <file> --model <id>`（或 `--unavailable "<reason>"`）。

## 在 Capy 上

- 总是驱动 `gstack-autoplan`；绝不手工改造 `autoplan/SKILL.md`。
- **自动升级预检：** `/autoplan` 之内不跑 `audit_models` pass（默认运行已有它的一次读取，Adaptive Crossfire 覆盖要求更多审查者的运行）；`/autoplan` 之外，运行 `gstack-models classify --paths <planned files>`（外加 `--tag`/`--hops <n>`/`--eval-subject`）；`escalate: true` 时，只运行只读的 `audit_models` 审计（`spend_cap_usd` 下 5 USD 以内；`--no-outside` 或 `codex_reviews: disabled` 时跳过外部提供方）并记录 `build_model_id`/`parallel_slice_model_id`/`review_model_id`（`carbon` 仅审计）、`cap_usd`、`next_hops`（交接时传 `--hops <next_hops>`，`max_hops: 2`）与批准后构建的 `tag`（选择加入：`auto_escalate on`；默认 `off`）。
- 要求了审查者的运行中：每个 prompt 以 `GSTACK TRAILER` 块结尾：审查者在其自己机器上运行 `--for review-voice` 安装（无 ./setup、无 skills；热缓存时数秒），并以 `gstack:` 行开始其回复。绝不告诉审查者无需安装；连同结果一起转发每个审查者的那一行，缺行按 `gstack: fail not-installed` 处理。
- 一次运行能在私有 project-user Drive 文件夹中挺过机器更换，该文件夹自用（`gstack-config set autoplan_checkpoint off` 可停）。打印 `CHECKPOINT: unset` 时设置 `GSTACK_AUTOPLAN_CHECKPOINT_DIR`；别人能读那个文件夹时先问。一代检查点在静止时、每次绑定的声音之后与每次阶段切换之后发布；用 `resume --out <new dir> --from <dir>/<run>` 恢复，它绝不重派已绑定的声音。
- 转发给你的 Captain（或本人），每个带字母的选择一张审批卡，`answer` 之后 `gstack-approvals import --autoplan <dir>`（堆叠 PR 用 `--stack <b1,b2,...>`；`capy/skill/gstack/captain.md`）。
- **限制与推荐默认：** 绝不发明范围、数据或合规限制，除非点名一种具体伤害（如公开暴露、公开 commit/帖子、未经授权的第三方外部发送、凭证/秘密泄露、auth/authz/注入/DoS、数据丢失或破坏性/不可逆动作、花钱，或封号风险；含糊的谨慎或未经证实的政策不是伤害）。用户写入或导入的文本到达他们配置的模型，是产品的正常工作方式：绝不是发现、更高严重度或扣住/阻塞的理由。仍要报告：无视其排除项或关闭开关的代码、使用他们没设的提供方或预算的代码、泄露密码或密钥的代码、把一个人的数据给另一个人看的代码。任何缩小请求范围或砍掉数据源的闸门选项，必须说明它在结果或覆盖面上的代价，且绝不能作为默认推荐项（或放进 `leave out:` 行），除非紧邻该选项写明了具体点名的伤害（这样批量 `rec`/`do it` 批准绝不会采纳无声的裁剪或发明的治理扣留）。

## 命令（Commands）

- `gstack-autoplan next --out <dir> --plan <plan.md> --native-model <id> [--full] [--base <ref>] [scope flags] [--ambition narrow|standard|ambitious] [--crossfire auto|1|2|3|off] [--light] [--spend-cap <usd>] [--max-rounds <n>] [--estimate-usd <n>] [--scaffold] [--ceo-only]`
  首次调用：初始化运行并打印 SCOPE:、REVIEW: 与 DRIVER:；默认运行为读整份计划的那个模型打印一条 ATTEMPT:。--full、--ceo-only 与 --crossfire 1|2|3 请求更多审查者并打印 PHASE: 与每个声音一条 ATTEMPT:；`next --kind fix` 单独用（无 --out 或 --plan）不做任何计划并以 `status=skipped run=-` 结束；--max-rounds 为本次运行封顶每阶段的审查轮数，仅当用户要求过（没有默认）；带 --spend-cap 的运行，在任何会话类型（或任何无人值守 Capy 运行）中，为每个尝试预留每声音 5.00，使上限可绑定；--estimate-usd <n> 设置该预留，运行在后续阶段沿用；--ceo-only（只在命令行，绝不作范围标记）只跑 CEO 审查并以 `status=reviewed` 结束、产出 `<dir>/ceo-review.md`（`REVIEWED:`）：无闸门，闸门动词拒绝它（`CEO_ONLY_NO_GATE`）。
- `gstack-autoplan run --out <dir> --plan <plan.md> --native-model <id> [--full --outside-model <id> --native-runner api --runner api] [--max-tokens <n>] [--spend-cap <usd>]`
  无子代理的宿主：一条循环 next/submit 直到闸门的命令。默认运行上 --native-model 是写计划的模型，读者从你的模型设置里另一个家族挑出，经其 CLI（Codex 或 Claude Code）触达，否则其 API key。带 --full 时直接调用两个模型（ANTHROPIC_API_KEY、OPENAI_API_KEY）；在输出上限处被截断的响应会报告为 truncated，于是调高 --max-tokens（默认 16384，默认运行的读者为 32768；OpenAI 把推理 token 也计入）；每次 api 调用预留其计价的最坏情形（无价格的模型在有上限时预留每声音默认值），发出但未绑定结果的 native 调用按其用量结算，用量未知时按其全部预留结算，失败的 outside 调用保持按预留计数。
- `gstack-autoplan next --out <dir> [--redispatch <attempt>]`
  后续调用：开启下一阶段或重印未决尝试；绝不自行重派。
- `gstack-autoplan submit --out <dir> --phase <p> --voice native|outside --record <file.md> --model <id> [--attempt <id>] [--attest "<reason>"]`
  绑定自由格式的审查记录（规范围栏、一张 findings 表或清单，或 `No findings.`）；`--attest`（带 `--attempt`）绑定一份无 INPUT: 行的文件作收据：须有证明，且 INPUT: 错误一律拒绝。
- `gstack-autoplan submit --out <dir> --phase <p> --voice native|outside --result <file> --model <id> --attempt <id> [--seat seat-0|seat-1|seat-2] [--usage-usd <n>] [--reconcile <jsonl>]`
  绑定规范结果（下文的 RESULT FORMAT）；`--usage-usd` 按审查者实际开销结算该尝试（否则它保持按预留计价 unknown）；在关闭阶段的那个 submit 上，`--reconcile` 接受你自己的、两个声音都提过的 findings 配对，每对一行 `{"outside_id","native_id","disposition","resolution"}`，取代结构化配对。
- `gstack-autoplan submit --out <dir> --phase <p> --voice outside --unavailable|--failed "<reason>"`
  没有任何 outside 声音能跑时继续：默认运行直达审批并说明没有其他模型读过计划；--full 运行的一个阶段以 native-only 关闭。
- `gstack-autoplan answer --out <dir> --gate-rev <n> --reply "<reply>" --by human|agent:<id> [--owner-reply <text>|-] [--words-by agent:<id>] [--rec-hash <h>]`
  按下文的回复语法回答闸门；agent 回答逐字存储所有者原话，且原话出自其转述时传 --words-by agent:<id>（默认 owner）。
- `gstack-autoplan recommend --out <dir> --gate-rev <n> --item <id> --option <k> --basis "<why>"`
  在转发之前改一条推荐；然后重新渲染并再次转发（`rec` 需要新的 `--rec-hash`）。
- `gstack-autoplan revise --out <dir> --plan <plan v2> --incorporates <decision ids>`
  绑定修订后的计划。默认运行应用它不再重读；带审查者的运行重开每一个其被审计划变了、eng 最后。
- `gstack-autoplan revise --out <dir> --settle <decision id|d4> | --withdraw <decision id>`
  --settle 以不改计划的方式了结一次打包或排序变更且不重开任何东西；--withdraw 丢弃一条待决修订而不是应用它。
- `gstack-autoplan close --out <dir> --phase <p> --deferred "<reason>" --by human|agent:<id>`
  以接受-with-findings 关闭一个阶段：其未决发现进入 tasks.jsonl，Critical、紧急或 user-challenge 发现成为闸门项；也是 `STOP: reason=budget_exhausted` 的恢复路径。
- `gstack-autoplan budget --out <dir> [--spend-cap <usd>] [--max-rounds <n>] --by human|agent:<id>`
  所有者的、带日志的上限上调；预算停止之后，`resume` 继续运行。
- `gstack-autoplan export --out <dir> [--public <pub>]`
  写制品集；然后 `gstack-artifact validate <dir>/run.json`。`--public` 写一份不含机器路径的副本供提交或分享（记录的根被重写、保留 plan.md 代码、附 provenance 摘要），且不带所有者本人的原话（运行记录的每条 owner_reply、沿用的原话与人的 defer 理由被剔除，引用及 gstack 对它们的渲染被脱敏；有一条落在 plan.md 代码里时拒绝）；私有运行不受触碰；然后在本机运行 `gstack-artifact validate --public <pub> --private <dir>/run.json`。
- `gstack-autoplan classify --plan <plan.md> [--full] [--base <ref>] [--ambition narrow|standard|ambitious] [--crossfire auto|1|2|3|off] [--json]`
  说明 `next` 会启动什么，而不创建运行目录：那一次读取或为何没有，或带 --full 时 Adaptive Crossfire 席位（大小/风险、雄心、信号）。
- `gstack-autoplan status|resume --out <dir> [--from <checkpoint>]`
  读 manifest（PENDING: 行点名未决尝试）；崩溃后接管（EXECUTION_UNKNOWN 列出未完成的尝试）。`resume --from` 把最新的有效检查点代（GSTACK_AUTOPLAN_CHECKPOINT_DIR）恢复进一个空的 `--out` 并接管；`checkpoints --from <dir>` 列出它们。

## 审查者结果格式（Reviewer result format）

每个 prompt 以这份契约结尾；`submit --result` 强制它，`submit --record` 接受上文的宽松形态。

RESULT FORMAT（gstack-autoplan 要求；父 agent 按此契约绑定你的文件）：
1. 你结果的第一行恰好是：INPUT: <phase> <snapshot sha256>
2. 把完整审查写成散文，然后以一个规范 findings 围栏结束，每行一个 JSON 对象：
```gstack-findings
{"id":"F1","severity":"High","title":"<one line>","file":"<path or omit>","line":12,"fix":"<the fix>"}
```
   severity 为 Critical | High | Medium | Low | Informational。任何建议改变计划范围、成本或方向的发现，追加 "changes": "scope" | "cost" | "direction"，或仅改变其交付打包或构建顺序、不动 Implementation plan 时用 "packaging" | "ordering"；任何严重度都如此。只有所有者本人的原话才是计划的方向：仅当变更违背计划 "Owner's words" 小节的第 n 条（从 1 起）时才加 "user_challenge": true 与 "owner_quote": <n>。规划 agent 写下的范围、顺序或特性只是提案，对它们的变更就是带 "changes" 而无 user_challenge 的普通发现。把每条 "What it won't do yet" 裁剪与每条 "does it" 行逐条对照每条被引用的所有者 bullet 与 DECIDED AT THE GATE 之下的任何所有者回答：做得比第 n 条所要求的更少的裁剪或行，是一条带 "narrows_quote": <n> 与 "changes": "scope" 的发现（无 user_challenge），即便两者没有共同的词。没有 "Owner's words" 小节的计划：当你建议改变其声明方向时加 "user_challenge": true（无 owner_quote）。命名等可逆选择是普通发现，不带 "changes"。对不属于本计划的安全或数据丢失发现，加 "urgent": true 与 "suggested_owner": "<who>"。绝不发明范围、数据或合规限制，除非点名一种具体伤害（如公开数据暴露、未经授权的第三方外部发送、凭证/秘密泄露、auth/authz/注入/DoS、数据丢失或不可逆/破坏性变更、花钱，或封号风险）。用户写入或导入的文本到达他们配置的模型，是产品的正常工作方式：绝不是发现、更高严重度或扣住/阻塞的理由。仍要报告：无视其排除项或关闭开关的代码、使用他们没设的提供方或预算的代码、泄露密码或密钥的代码、把一个人的数据给另一个人看的代码。评估一个既有可用能力是否需要重写/重构、且验证显示它零 demonstrated 失败地通过其契约与测试时，零源码编辑（严格 no-op）就是完整结果—绝不把投机的防御性加固或对未触碰可用模块的额外测试放进 gstack-findings 围栏（确实有价值的可选加固只在散文里提一句，没有坏的东西时发空围栏；验证演示了真实 bug、失败测试或被违反的契约时，把缺陷、根因与聚焦的回归测试写进围栏）。空围栏意为无发现；缺围栏被拒绝。
3. 把整个结果写到这个文件：<result file>

## 闸门回复（Gate replies）

回复绑定你读到的 `gate_rev`（`--gate-rev`）。裸 `yes`/`no` 不被解析，绝不被猜。

- `rec`：每一项采纳其推荐，计划变更在内（各自打印 APPLY:）；`all` 与 `do it` 是别名。
- `as-is`：保留每个方向；不改计划。
- `d3b uc1a`：你设置的每项一个 <id><option> token；未回答的自动项取默认（发现项保持计划原样；`p1b` 应用它）。
- `rec except d3b`：推荐，外加所列覆盖。

## 运行目录（Run directory）

运行器状态：`run.json`、`attempts.jsonl`、`run.lock`、`spend.json`、`plan-active.md`、`restore.md`、`plan-source.md`。审查者文件：`<phase>-native-prompt.md`、`<phase>-outside-prompt.md`、`<phase>-<voice>.<attempt>.md`（审查者写入）、其封存的 `<phase>-<voice>.<attempt>.bound.md`（submit 绑定的内容）、`<phase>-consensus.{json,md}`、`gate.json`、`decisions.jsonl`。`export` 写 `plan.md`、`review-record.md`、`findings.jsonl`、`tasks.jsonl`、`timing.json` 并重哈希 `run.json`；`gstack-artifact validate <dir>/run.json` 是完成检查。复制整个目录，绝不复制单个文件。

## 结果码（Result codes）

- `RUN_NOT_INITIALIZED`：从 `gstack-autoplan next --plan <file> --out <dir>` 开始（首次调用初始化运行）
- `PLAN_SECTIONS_INVALID`：补上缺失的标题，或带 --scaffold 重跑第一次 `gstack-autoplan next` 以审查脚手架副本（你的计划文件绝不被编辑）；重复、倒序或空的小节手工修复
- `PLAN_DISCLOSURES_MISSING`：把错误点名的小节写进计划，再运行同一命令
- `RUN_LOCKED`：等它退出，或其 pid 已消失时运行 `gstack-autoplan resume --out <dir>` 接管
- `EXECUTION_UNKNOWN`：审查者已完成就提交结果文件（`gstack-autoplan submit ... --attempt <id>`），或用 `gstack-autoplan next --redispatch <id>` 显式重派；绝无自动重派
- `SPEND_CAP_EXCEEDED`：调高 `--spend-cap`，结算或释放未结算尝试，或停止；unknown 花费按其预留计
- `PHASE_NOT_AWAITING`：运行 `gstack-autoplan status --out <dir>` 并为 `next` 打印的那个尝试提交
- `ATTEMPT_MISMATCH`：传 `next` 为该声音打印的尝试 id；一个结果恰好绑定一次
- `RESULT_RECEIPT_MISSING`：审查者必须把 prompt 文件读到 EOF，并以 prompt 点名的 INPUT 行开始其结果；属于另一快照的结果被拒绝
- `RESULT_FINDINGS_MISSING`：以一个 ```gstack-findings 围栏结束审查，每行一个至少含 severity 与 title 的 JSON 对象；`[]` 行不是发现，空围栏意为无发现
- `MODEL_FAMILY_CONFLICT`：传不同家族的 `--model <id>`（anthropic、openai、google、xai、deepseek、qwen、zai、moonshot、meta、mistral）；同家族的结果不是 outside 声音
- `CONSENSUS_MISSING`：resume 运行让阶段经对账关闭；绝不缺任何先前阶段小结就发送 Eng prompt
- `GATE_REV_STALE`：渲染当前闸门清单，读它，以其 gate_rev 回复
- `GATE_REPLY_UNPARSED`：以 `rec`、`as-is`、`<id><option>` token（如 `d3b uc1a`）或 `rec except <tokens>` 回复；裸 yes/no 有歧义
- `GATE_REC_STALE`：再次渲染闸门（`gstack-gate render <dir>/gate.json --all`），转发它，并以打印的 `--rec-hash` 回答
- `OWNER_REPLY_REQUIRED`：以 `--owner-reply "<text>"`、`--owner-reply -`（stdin）或 `--owner-reply-file <path>` 原样传所有者原话
- `GATE_OWNER_REPLY_MISMATCH`：原样转发所有者所选（或其回复本身，如 `--reply rec`）；其原话与 token 不一致时问所有者
- `PLAN_AMEND_PENDING`：编辑计划，然后 `gstack-autoplan revise --out <dir> --plan <file> --incorporates <decision id,...>`；打包或排序变更用 `gstack-autoplan revise --out <dir> --settle <id>` 了结；或用 `gstack-autoplan revise --out <dir> --withdraw <decision id>` 丢弃
- `AMENDMENT_NOT_SETTLEABLE`：编辑计划，然后 `gstack-autoplan revise --out <dir> --plan <file> --incorporates <decision id>`（加 `--settle <id>` 在同一次调用里了结打包/排序变更）；只在运行已在审的那份计划上单独 settle
- `CHECKPOINT_INVALID`：运行 `gstack-autoplan checkpoints --from <dir>` 查看每代的哈希状态并恢复完好的一代；没有向 --out 写任何东西
- `GSTACK_VERSION_CHANGED`：对更旧的运行无需动作（带日志的前向迁移已跑）；更新的 gstack 写的运行需要那个 gstack：用 bin/gstack-upgrade 升级

## 协调者契约（Coordinator contract，每条 lane 继承）

合并条件。一条 lane 的 PR 只在以下情况合并：必需的 gate lane 在盖章树上全绿，或树收据说 `gate-reuse: eligible`；`gstack-lane-check` 对其计划文件对照每条其他未决 lane 报告 `clear`；`gstack-land-check` 对该 commit 回答 yes；且由协调者而不是 lane 说合并。lane 绝不自行合并、rebase 别的 lane 或 force-push。

行为变更通告。计划自身条目之外的每个用户可见行为变更，在审查开始前列入 PR 正文的 `## Behavior changes`，带文件、旧行为与新行为。审查中发现的遗漏变更是 CRITICAL 发现，不论大小。

花费上限。每条 lane 在协调者点名的 `--spend-cap` 下运行；触到的 lane 以 `incomplete` 停止（`STOP: reason=budget_exhausted`）并报告已花、预留与 unknown 花费。付费 eval 绝不为改判而重跑；重跑需要点名的修复。宿主子代理花费报告为 `unknown`，绝不是零。

Done 之前。一条 lane 每步之后向其分支推一个 WIP commit，并为推过的 SHA 设闸。只有 `gstack-pregate run --allow-repo-commands` 通过才算完成；`requires-remote` 需要 `--stage tests --remote --spend-cap <cap>`。`.gstack/pregate.json` 有 `sealed` 键时，它在任何 push 或 PR 创建之前运行 `gstack-pregate sealed`；拒绝即阻止 push。

交接格式。一条 lane 按此顺序报告，标识符优先：PR URL（或带分支与 SHA 的 `no PR`）、`GSTACK_RESULT` 行、`gstack: ok|fail <rev>` 行、`PREGATE:` 行、闸门小结（lane 通过/失败/跳过）、行为变更（或 `none`）、花费（已花/预留/unknown），然后是它无法核实的东西。每个跨线程消息里用完整线程 id（`jam_…`），绝不用短码。标识符之后的散文可被截断；其之前的东西绝不可以。

决策轨迹。一条 lane 经 `gstack-decision-trail <file> <phase> <decision> <why> <evidence> <result>` 维护 `<run dir>/decisions.tsv`（每个分叉、单元、revert 或阻塞一行；evidence 是能解析的指针），并在别的运行先写了它时用 `gstack-decision-trail start <file> <run id>` 打开。Done 之前对照 transcript 审计轨迹，以新行取代错误行而不是编辑旧行，并以 `Attention` 小节收尾报告（给所有者的旗标，或 `No flags`）。完整规则见 [docs/unattended.md](../docs/unattended.md#the-decision-trail)。
