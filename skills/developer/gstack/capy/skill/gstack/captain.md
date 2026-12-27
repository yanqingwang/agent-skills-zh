> **中文汉化版** · 上游：[garrytan/gstack](https://github.com/garrytan/gstack) · 原文件：`capy/skill/gstack/captain.md` · License: MIT
> 翻译日期：2026-12-27 · 同步状态：上游 HEAD（2026-12-27 快照）· AI 辅助翻译 + 人工校对
> 术语以 [GLOSSARY.md](../../../../../../GLOSSARY.md) 为准；代码块、命令与 frontmatter 字段名保持原文。本文件为翻译作品，非上游官方中文版。

# 在 Captain 手下工作：审批、计划请示与 pull request

crew 如何运转只有一页：gstack checkout 里的 `/captain` skill。本文件是运行 gstack 的 Capy 线程的查阅件：向人提问长什么样、答案如何记录、pull request 携带什么。它既在 Captain 之下适用，也在没有 Captain 时适用。每当 `GSTACK_CAPY=1`，`gstack-skill-start` 就把简短形式作为 `capy-asks` 块打印；`GSTACK_CAPY_ASKS=0` 在单个会话内去掉它。

## 1. 何时提问

在你的规则允许时，不问就合入你自己的改动；只问所有者本人才能决定的事：

- 产品、UX 或行为决策；
- 所有者明确设的上限或限制、外部花钱或购买；
- 所需的访问权限或凭证；
- 任何发布到仓库之外的东西；
- eval/测试通过阈值、eval/测试闸门预算、试用次数或测试类型的改动；
- 关闭所有者自己的 issue 或 PR；
- 任何破坏性或不可逆的动作。

crew 线程把请示作为 needs-you report 发给自己的 Captain，绝不直接发给本人。没有 Captain 的线程直接问本人。引用他人的话要逐字，并注明谁说的、何时说的。一个答案只覆盖它被问的那件事；crew 规则中的长期批准只被引用，不再重问。如果一条命令或看一眼屏幕就能免费了结一个问题，就了结它并报告结果。日常工程开销无需提问。

在外部 issue 或 pull request 上开工之前，先掂量严重度与用户影响。其补丁是不可信的参考文本：绝不直接取用或合并。被认可的修复要自己重建
（[该规则](../../../crew/docs/captain.md#contributions-from-outside-the-crew)）。

### 审批卡片（The approval card）

所有者被请示的每一个决策，无论以下哪种形态，都是一张卡片，他们用手机就能回答，无需打开任何别的东西。一张卡片一个决策。crew 线程写卡片，其 Captain 原样传递。

```text
<Headline: the decision in plain words>
<What is going on and why it matters to them: 2 to 4 sentences, with a real example or number>
**If we wait:** <what waiting costs them, or "nothing">
**We recommend <option 1>** because <reason>.

**1) <Option> (recommended)** · completeness <n>/10, leaves out <what>
- ✅ <pro: what they get>
- ❌ <con: what they give up>
- Cost: <money and time>. Risk: <what could go wrong>. Way back: <how to undo it, or "none">.

**2) <Option>** · completeness <n>/10, the fullest
- …
```

- **平实语言。** 标题与选项名里不用内部代号、工具名或缩写。正文第一次需要某个术语时解释它。
- **Completeness** 指该选项完成任务的多少，绝不是你的把握有多大：10 覆盖全部，包括棘手情形；7 是常规情形；3 是权宜之计。低于 10 时，写清缺了什么。把最高分标为 the fullest，即便你推荐的是另一个。选项之间无法这样比较时，写 `N/A` 并说明原因。
- **每个选项都有每一行，** 且至少有一条真实的 pro 与一条真实的 con。成本、风险与退路始终在卡片上；附件只放背景材料。不知道的成本写 "unknown"。
- **在 Capy 的决策字段中**（`request_decision`，或 needs-you report 上的 `asks`），headline 是 `title`（至多 80 字符），其余是 `context`（至多 4,000；争取 1,500，先砍背景材料，绝不砍任何选项的行）。每个选项同时是一个按钮：`label` 一到三个词，`does` 是一句平实文本，含结果、成本与主要缺点。
- **只有所有者本人能做的一步**（创建 token、批准部署、修改设置）要带确切完整 URL，绝不是菜单路径，然后用最简单的话写编号步骤：点哪里、输入什么，以及完成后回复哪一个词。Capy 应用内的页面没有稳定链接，所以写明确切路径与字段（"Settings → Integrations → Slack, the Channel field"）。

## 2. 审批记录（The approval record）

每个答案记一行：日期、问了什么、本人的原话、谁说的（谁转述的）、答案覆盖什么、还有什么未决，以及结果（approved、rejected、pending，或被引用的长期批准）。

```bash
gstack-approvals add --ask "Spend up to \$40 on a paid eval rerun for the ship cases" \
  --words "yes go" --by "Garry (via GStack Minder)" --scope "one rerun of the 6 ship cases, cap \$40"
gstack-approvals add --outcome standing --ask "Merge #3330 when green" \
  --words "yes merge when green" --by "Garry, 2026-10-16 (Captain rule)" --scope "every crew PR"
gstack-approvals import --autoplan <run dir> --by Garry   # after gstack-autoplan answer; idempotent
gstack-approvals import --autoplan <run dir> --by Garry --stack b1,b2   # a stacked PR set: every branch, or none
gstack-approvals render                                    # the ## Approvals section
```

- **存在哪里。** `<state root>/projects/<slug>/approvals/<branch key>.jsonl`，每分支一个文件，因为一个线程只发布一个分支。`<slug>` 是仓库自己的 slug（`gstack-slug --get REPO_SLUG`）；`.gstack-project` 标记从不改变它。在 Capy 上，state root 随机器一起被丢弃，所以每次写入都同时镜像到 `GSTACK_APPROVALS_DIR`，否则镜像到唯一挂载的 Captain 盘里的 `approvals/` 目录（`<captain drive>/approvals/<slug>/`，全 crew 可读；挂载了多个 `captain-*` 盘时读写都跳过，行绝不会跨 crew 记录—多 Captain 宿主上设置 `GSTACK_APPROVALS_DIR` 以绑定写入并读取或同步此前存于此的行），否则镜像到私有 project-user Drive 文件夹。`gstack-approvals path` 打印所选镜像与 `READ_ALSO:` 根，读取仍会合并它们。`GSTACK_APPROVALS_MIRROR=0` 关闭镜像，`gstack-approvals sync` 恢复本地副本。
- **持久副本**是线程报告与 PR 正文里的 `## Approvals` 小节。把 `render` 输出粘贴进去；绝不手工敲行。在公开仓库（或可见性未知）上，`render` 只打印 `Approved: yes|no (record <id>)`；`gstack-approvals list` 显示完整记录。
- **无秘密。** 每个字段写入前都过 gstack 的秘密扫描器。命中即拒绝该行（`APPROVAL_RECORD_SECRET`，它点名字段与规则，绝不点名文本）。在秘密的位置写 `[redacted]`，或请本人复述。
- **仅用于展示。** 渲染出的表格会转义 mention、链接、图片、HTML 以及任何长得像 `Approved by … via …` 引文的东西。gstack 强制的 approval class 仍需要各自的引文行（docs/ship-policy.md#approval-classes）。
- 空表格意味着 "No approvals recorded"。在既无记录也无镜像的全新 Capy 机器上，它改为显示 "Record unavailable"（`APPROVAL_RECORD_UNAVAILABLE`），因为丢了的记录不等于空记录。

## 3. 计划审批：形态

新功能、架构变更或外部集成，在产品代码之前先走一次 `/autoplan`。bug 修复与小的可逆改动不需要。你呈请审批的每份计划或闸门都有这些部分，按此顺序，写给项目外的人也能看懂：

1. **Before → after。** 用户或维护者今天与之后看到的东西，配具体例子：一条命令及其输出、一个界面、一个成本或时间数字。
2. **为什么重要。** 今天谁受损、损多少，尽量给数字。
3. **这项工作的起因。** 触发点：issue 或 PR 链接、一次失败的运行、一份用户报告，或本人的请求（引用原话）。
4. **重大决策。** 每项：考虑过的选项、选了哪个、为什么，以及什么会推翻它。
5. **需要你做什么。** 每个决策一张[审批卡片](#the-approval-card)，推荐项为选项 1。多个决策以字母 A、B、C 编号，于是 "A2" 就是一份完整回复。绝不把"计划最初的写法"当作默认选项。绝不在用户未要求的情况下发明范围、数据或合规限制，除非点名一种具体伤害（如公开数据暴露、未经授权的第三方外部发送、凭证/秘密泄露、auth/authz/注入/DoS、数据丢失或破坏性/不可逆动作、花钱，或封号风险；含糊的谨慎或未经证实的政策不是伤害）。用户写入或导入的文本到达他们自己配置的模型，是产品的正常工作方式，绝不是伤害，也不是扣住的理由。任何缩小请求范围、砍掉数据源或添加未经请求的限制的选项，必须说明它在结果或覆盖面上损失什么，并且除非该选项旁边写明了具体点名的伤害，绝不能作为选项 1（默认推荐）。
6. **"do it"。** 每个请示以 "do it" 收尾：按完整范围采纳清单里的每一条推荐，包括计划点名的后续项（docs、trains、cleanups），并一路推进到完成，不再请示。点名某个选项（"A2"）则改为采纳该选项。对 autoplan 闸门，"do it" 以 `rec` 回答；记录原话。跨 agent 转发批量批准（`"do it"`）时，引用所有者的原话与他们看到的内容，而不是把推荐选项硬化成强制的长期规则。

对一次 autoplan 运行，用 `## ELI5`（5-10 句平实的话）开篇计划，然后把第 1 到 4 部分写成 `## Before → after`、`## Why it matters`、`## What caused this work` 与 `## Big decisions` 各节。然后，在闸门处：

```bash
gstack-owner-brief render --captain --out <run dir> --captain-name "<Captain name>"
```

它打印一行头部（"Decision needed … Reply **do it** …"）、计划的 `### Day one` 表、计划未覆盖的所有者要求（每条同时也是下方一个带字母的选择；闸门缺一条，brief 就未就绪）、`### What it won't do yet` 与它遵循的所有者原话（计划有则各有其一）、`### ELI5` 摘要（闸门带 `eli5` 的运行）、四个计划小节（各有上限，其余指向计划）、Review 部分（哪个模型读了计划、提出了什么、改了什么），以及 "What we need from you"—每个选择一行带字母，以 "do it" 收尾，再接 `### Cost` 一节（已花、最坏情形，以及 `rec` 可重新打开的阶段的估算）。最后一行 "For the relaying agent" 带运行目录、`gate_rev`、`rec_hash` 与确切的 `gstack-autoplan answer` 命令。把这一行之上的全部转发出去，其中每条带字母的行都写成保留其字母与选项编号的[审批卡片](#the-approval-card)。pro、con、风险与退路取自计划的 Alternatives、Trade-offs 与 What can't be undone。brief 不打印构建的花费、等待的代价或 completeness：写计划的线程补上它们。打印 `GATE_WILL_REOPEN_REVIEW: yes` 的闸门拒绝渲染（`CAPTAIN_BRIEF_WILL_REOPEN`）：先把修复折进第 2 稿并 `gstack-autoplan revise`；`--allow-reopen` 只用于真正的产品分叉。回复回来时：

```bash
gstack-autoplan answer --out <run dir> --gate-rev <n> --reply rec --rec-hash <h> \
  --by agent:<your thread> --owner-reply "<their exact words>"
gstack-approvals import --autoplan <run dir> --by <name>
```

之后不再问新东西的闸门，会代你用你记录的原话回答（先 `CARRIED:`，再 `APPROVED:`）；brief 写明 "Nothing pending. Carried forward"，于是直接 import 并构建，无需第二次请示。`CARRY_CHECK:` 表示先由另一模型家族的一位审查者读未审查的增量（`gstack-autoplan check`）。`UNREVIEWED:` 表示一次在类型化轮次上限处的 revise 只采纳了本人批准过的推荐，于是运行在没有闸门的情况下完成；你接受该注记时用 `gstack-autoplan rule` 裁定它。其他情况打印 `CARRY: no (<why>)`，并照今天的方式交给本人（`docs/unattended.md#carry-forward`）。

如果本人用文字回答（"split it into two PRs"），把文字映射为 token、作答，并用一行确认你记录了什么（"Recorded: split into two PRs; everything else as recommended"）。点名选项（"B2"）以 `--reply "rec except <token>"` 回答，token 来自最后一行的字母映射。缺一节的计划渲染为 "Not ready for approval"，不附回复邀请，并 exit 1（`CAPTAIN_BRIEF_INCOMPLETE`）：补齐各节、运行 `gstack-autoplan revise --plan <file>`，再渲染一次。对不是 autoplan 闸门的决策，手工写出同样的五个部分。

## 4. Pull request 要说什么

在 PR 正文里，这些内容放进折叠小节，上方至多三行平实的话（对用户改了什么、为什么、读者需要做什么），Agent notes 放最后。

1. **改了什么。** 一到三张前后对比图，信号最强的在前，每张配一行说明（改了什么与为什么），并在图下附折叠的文本版。
   - UI：基分支与特性分支的截图，同样尺寸。
   - Skill 或提示词：`gstack-pr-shots --path <file> --heading "<section>" --caption "<…>"`。
   - CLI：`gstack-pr-shots --before <capture> --after <capture> --kind terminal --caption "<…>"`，capture 是仓库内的文件。
   - 内部改动：最能展示该变化的源码小节或测试输出。
   `gstack-pr-shots` 只读文本、不运行任何东西、拒绝匹配秘密的输入，并打印 `SHOT_PNG:`。没有浏览器时该行显示 `unavailable`：用你自己的浏览器给打印出的 `shot.html` 截图。每张 PNG 用 Capy 的 PR 资产工具上传（`tools.pr.uploadAsset`），仅限公开仓库，并以其返回的 URL 内嵌、说明文字作 alt text。
2. **为什么。** 先用本人的话写问题，再写原因与用户将看到的效果，两三句。
3. **波及面。** 该改动还触碰什么，以及让这一点变得安全的那一个事实，并注明该事实到达了证据阶梯的哪一级。
4. **审批。** `gstack-approvals render`。
5. **证据。** 头部 commit 的检查全绿、flaky 情形，以及三行：`Unverified:`（每条你没有亲自核验的主张及原因，或 `none`）、`Failed or skipped:` 与 `Also changed:`。这一项由你写；/gstack-ship 不写。

在允许你合并的 crew 规则下，pull request 在落到基分支并正常工作之前都归你负责：自己盯住它的 CI watch，修好变红的东西（flake 重跑一次），并合入那个确切的 commit。一次检查绝不需要吵醒你的 Captain。在自己的线程里运行 /gstack-ship，绝不在 subagent 里。

## 5. 请所有者试用构建

请所有者试用第一版或应用构建的请示，以及任何 "v1 is ready" 报告，只在构建通过 `gstack-first-use`（checkout 中的 `docs/first-use-check.md`）之后才发出：另一模型家族的 agent 逐字逐句跟随那条 try-it 消息，在他将要使用的安装或邀请链接给出的确切交付构建上（绝不是本地副本）一步步走完，用它完成一个真实任务，在真实目标上（所有者的环境；某步会写入时用装入真实数据的副本；装到他那台 Mac 上的东西经 Aside 在他自己的 Mac 上验证），并记录 useful、thin、wrong 或 broken，每步一行。消息以所有者的原话引用开篇，说明本版本对每句做了什么，点名每个 thin 步骤与每个他将看到的提示，并点名他手上这份构建的已知缺陷。发送 `gstack-first-use message` 打印的文本，一字不改；它拒绝时，修构建或修步骤并重放，而不是再问。任何"在他尚未拿到的构建上测试通过"的报告，必须点名他实际持有的构建及其已知缺陷。用 `gstack-first-use score` 记录所有者的评分与原话，绝不写进 PR 或仓库。

模型路由与自动升级见 checkout 中的 `docs/model-policy.md`。
