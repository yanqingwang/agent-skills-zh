> **中文汉化版** · 上游：[garrytan/gstack](https://github.com/garrytan/gstack) · 原文件：`TODOS.md` · License: MIT
> 翻译日期：2026-12-27 · 同步状态：上游 HEAD（2026-12-27 快照）· AI 辅助翻译 + 人工校对
> 术语以 [GLOSSARY.md](../../../GLOSSARY.md) 为准；代码块、命令与 frontmatter 字段名保持原文。本文件为翻译作品，非上游官方中文版。

> **中文汉化版** · 上游：[garrytan/gstack](https://github.com/garrytan/gstack) · 原文件：`TODOS.md` · License: MIT
> 翻译日期：2026-12-27 · 同步状态：上游 HEAD（2026-12-27 快照）· AI 辅助翻译 + 人工校对
> 术语以 [GLOSSARY.md](../../../GLOSSARY.md) 为准；代码块、命令与 frontmatter 字段名保持原文。本文件为翻译作品，非上游官方中文版。

# TODOS

## 下一步优先事项

### P3: `/eval-plan` 尚未构建的想法（2026-12-26 从该 skill 的指令移入此处）

等 P7 采用后再做：
- 生成世界审计：检查重复 ID、似词代码、泛用短语；双向变异测试。
- 稳态：快照时刻后台队列为空，队列深度设闸。
- 密封路径：在计划中声明；拒绝引用、自检 n-gram、输出 provenance 行。
- 离机同步：`gstack-detach --sync-cmd <cmd> --sync-every <min>`。
- Memory 预检：并发数 × 每进程内存，超过 70% RAM 拒绝。
- 功效表：引用已提交的功效输出 + 规则替代敏感度表。
- QA 浸泡：多小时混合摄取，带 `CPU pinned, no progress` 看门狗。

### P3: `/plan-eng-review` 回归后续（2026-11-15 记录，GST-2726）

- **决定 `plan-eng-multi-finding-batching` 是否重返周度车道。** 独立 skill 的裁撤（GST-1698）经 `PERIODIC_CI_EXCLUDE` 把它移了出去，因为 /autoplan Phase 3 会自动裁决 findings。独立 `/plan-eng-review` 已回归（GST-2726）并对每条 eng finding 再问一个问题，所以该用例能到达已发布条目。每周运行是付费开销，所以这个决定属于 GST-1966 的度量计划。随裁撤一起删除的独立付费用例（`plan-eng-plan-mode`、`plan-eng-finding-floor`、`plan-eng-review-artifact-full`）也不恢复。**Effort:** S. **Priority:** P3.

### P3: clarity-judge 移除后续事项（2026-11-04 记录，GST-1371）

- **删除四个孤儿化的 judge 校准语料。** skill 散文清晰度评审器移除后，`test/fixtures/judge-calibration/{qa-workflow,qa-health-rubric,workflow-default,cookie-workflow}/` 已不服务任何配置；在移除 PR 里顺手删除会让 diff 超出 /ship 审查上限。等 main 解冻后单独删（或在 `review_exclude_paths` 合入后删），若不再想保留记录，就一并从 README 的结果表删掉对应行。**Effort:** S. **Priority:** P3.
- **刷新因移除而过期的 judge 计数。** `docs/TESTING_INTERNALS.md` 的全绿概率表按 24 个 PR 闸门评审器计数，`crew/scripts/gate-cost-replay.ts` 的头部说明完整闸门运行持有 24 个；现在一个也没有（GST-1403 移除了最后三个）。基于当前比率重算该表，而不是只改数字。**Effort:** S. **Priority:** P3.
- **退役空置的独立评审器车道（GST-1403）。** `LLM_JUDGE_TOUCHFILES` 已为空，`test/skill-llm-eval.test.ts` 已删除，但付费 planner、report、rerun、train gate、ship-measure 与 gate-cost 代码仍保留以该文件为键的 judge 分支（`JUDGE_FILE`、`selection.judges`、`evals-periodic.yml` 中的 `--skip-judges`、`afterRepairCommand` 的 judge 形式）。把该分支与 `selection.judges` manifest 字段一起移除，同时保持旧 manifest 可解析；或把这条车道写成文档、保留为未来独立评审器的归宿。**Effort:** M. **Priority:** P3.

### P3: screen 结论复用的回看窗口（2026-11-02 记录，GST-1027）

- **screen 复用只能看到最新的 50 个 evals.yml 派发。** `listGateRuns`（`crew/scripts/recover-receipts.ts`）把派发的 screen 列为一页未过滤的清单（`event=workflow_dispatch`、`per_page=50`），与每个 PR 的 screen 及每个 train 共享。按 week-B 流量（2026-10-25 至 11-02 共 220 次派发，每天约 27 次）那是不到两天，且没有任何东西说明某个 PR 更早的 screen 何时掉出该页：`gate-reuse find` 打印 "no earlier executed gate on this PR bound a verdict"，然后完整 screen 重跑。尚无漏检：week-B 复 screen 中最长间隔 44 次派发（#3607）。翻页直到运行早于该 PR 最老的候选 head（或按 `created>=` 过滤），并在最后一页满时打印截断行。一次漏检只损失一次 screen，绝不产生错误结论。**Effort:** S. **Priority:** P3.

### P3: gstack-clean 后续事项（2026-10-31 记录，GSTA-226 E2，#2627）

- **Codex 模板删除自己的 scratch。** `/codex` 的 review、challenge 与 consult 块在 `TMP_ROOT`（回退到 `.gstack/tmp`）下留下 `codex-err-*`、`codex-resp-*`、`codex-out-*` 与 `codex-prompt-*` mktemp 文件，并在 `.gstack/tmp` 留下 `codex-prompt.*` 与 `codex-focus.*` 自由文本文件；`gstack-clean` 7 天后才清。改为在每个块的结尾删除各自文件。面向每个用户的 skill 散文，需要独立审查。**Effort:** S. **Priority:** P3.
- **Codex scratch 落在 git 顶层。** `TMPDIR` 与 `TMP` 都未设时，`bin/gstack-paths` 回退到相对的 `.gstack/tmp`，于是从子目录发起的 /codex 运行把 scratch 留在 `<subfolder>/.gstack/tmp`，`gstack-clean` 不看那里。把回退改为 `$(git rev-parse --show-toplevel 2>/dev/null || pwd)/.gstack/tmp`。**Effort:** S. **Priority:** P3.
- **`gstack-clean` 回收 `browse-daemon.log.1`。** browse CLI 在超过 10 MB 时把 `browse-daemon.log` 改名为 `.1`，没有任何东西删除那份拷贝。加进 browse 组（超过一小时且 daemon 未运行时移除）。**Effort:** S. **Priority:** P3.
- **`.gstack/tmp` 过大时 browse 提示 `gstack-clean`。** `.gstack/tmp` 或 browse 日志超过大小阈值时，在 daemon 启动时打印一行，点名 `gstack-clean`。**Effort:** S. **Priority:** P3.

### P2/P3: Gemini 设计提供方后续事项（2026-10-31 记录，来自 #990 构建）

- **有 key 后跑一次实况 Gemini 检查** — `design/src/provider.ts` 里每个 Gemini 请求与响应形态都照 Google 文档与 stub fixture 写；没人向实况 API 发过一次。`GEMINI_API_KEY=... bun run design/scripts/live-gemini-check.ts`（约 $0.04）可以定案图像 body、thinking-image 的挑选与 OpenAI 兼容 vision 端点。JPEG 回答今天会被拒。**Effort:** S. **Priority:** P2.
- **`$D check` 把失败的 vision 调用报成 `pass: true, status: "skipped"`** — 两个提供方都照 main 保留（DX 审查 F2 想要非零 exit 与 `pass: null`）。这也会改变 OpenAI 用户的行为，所以需要单独决策。**Effort:** S. **Priority:** P3.

### P3: GST-421 与 GST-412 后续事项（2026-10-31 记录，来自 PR B 的 /ship 审查）

- **根目录 `.bun/` 的盲区。** `gstack-wtree` 把根 `.bun/` 下所有未跟踪文件排除在指纹之外，那里的编辑永远不会让证据变 STALE。若有东西开始从那里加载代码，把排除收窄到 Bun 的缓存子目录。**Priority:** P3.

### P2/P3: Windows 冒烟后续事项（2026-11-01 记录，来自 GSTA-203 PR 1 的 /ship 审查）
- **在 windows-smoke.yml 之前裁掉的分支仍欠旧的 Windows 车道（P2）** — pregate 从分支自己的 workflows 读车道，所以这类分支保留一笔未清的 `windows-free-tests.yml/windows-free-shard` 义务，而 `ready --dispatch-ci` 在那里跳过 `windows-smoke.yml`。该车道通过把 `windows-free-tests.yml` 传给 `--dispatch-ci`（旧成本）或 main 合并授权来清账。GSTA-203 PR 6 起，`gstack-pregate clear --run-url` 为该车道拒绝 `windows-smoke.yml` 的运行（`workflow_mismatch`），错误 workflow 的清账被挡住。让 skip 说明点名那条路，或代替冒烟派发旧 workflow。skip 还把删除或改名 `windows-smoke.yml` 的分支当作早于它的分支；也检查 merge base。**Effort:** S. **Priority:** P2.
- **nightly 无人负责（P2）** — 没有任何东西读定时 `windows-free-tests.yml` 的结果或其 flake 台账。为 main 上的定时运行加一个 test-health-report 指标，或让每日 flaky pass 读最新的 nightly。**Effort:** S. **Priority:** P2.
- **Smoke /browse 步骤等它的页面服务器（P3）** — `windows-smoke.yml` 在后台启动 `Bun.serve` 后立即调 `browse chain goto`；先轮询端口。**Effort:** XS. **Priority:** P3.
- **Smoke seed 上限与每周重播（P3）** — Windows seed 里 `test/windows-native-workflows.test.ts` 把每个 smoke 文件限在 5 秒，`free-durations-record.yml` 每周重写它；一次慢的录制会把 seed PR 弄红。在那里报告超时，或在重播时重新挑选文件。**Effort:** S. **Priority:** P3.

### P2/P3: pregate head-policy 后续事项（2026-10-31 记录，来自 GST-419/GST-420 的 /ship 审查）
- **`finish` 后备丢掉 head-policy 车道（P2）** — `lib/ship-release.ts` 在盖章树下按基策略重跑 pregate，所以版本号提升后，分支在 `--policy-from head` 下新增的车道消失，`finish` 报 `PREGATE: fail (rerun on the stamped tree)`。GSTA-194 拥有该文件并带说明。**Effort:** S. **Priority:** P2.
- ~~**3600 秒的 `finish` 包装截止（P3）**~~ — 已完成（GST-4192）：`gstack-ship-release` 的 `finish`、`accept` 与 `push` 像 `gstack-ship-preflight` 一样接受 `--step-timeout <s>`（#4429），仓库用基础 `.gstack/pregate.json` 的 `step_timeout_s` 为四者设默认（否则 3600 秒），触及预算的停止打印 `PREGATE: time limit hit` 与出路（docs/pregate.md#step-timeout）。原注：— 它封顶整个 pregate 重跑，几个各自满足 `timeout_s` 的 runner 仍可能被一起掐断。
- **bootstrap head 策略仍能在无 `--remote` 时自我认证（P3）** — 没有可信策略时，head 文件可设 `remote_gate: null`，或产生一笔 `gstack-pregate clear --receipt` 接受的、来自分支自己闸门的义务。决定 bootstrap `pregate.json` 能认证什么，然后在 `verify` 中按记录的策略标签强制，而不是逐入口点。`--remote` 拒绝还打印通用的 `PREGATE_HEAD_POLICY_LOOSENS` 修法行，在没有可信策略时不适用。**Effort:** S. **Priority:** P3.

### P3: `/codex --effort` 后续事项（2026-10-11 记录，来自 #3146 的 autoplan 审查）

- **展示实际运行的 effort。** Step 0.5 打印一次 `CODEX_EFFORT: <level> (source: /codex --effort)`，但结果页脚不复述 effort，于是它滚出视野。给 review、challenge 与 consult 的结果页脚加一行 `Effort:`。被 `codex/SKILL.md` 的骨架字节阻塞（上限 60,200）。**Effort:** S. **Priority:** P3.
- **高 effort 下的超时。** `xhigh`、`max` 与 `ultra` 可能超出固定的 330 秒 / 540 秒包装，超时文案归咎 prompt 大小或 API 速度。在超时消息里点名 effort 并建议更低的 `--effort`；考虑按 effort 缩放的预算。**Effort:** S. **Priority:** P3.
- **闸门声音的按运行 effort（#2934）。** `/review`、`/ship` 与 plan-review 的外部声音接受 `GSTACK_CODEX_EFFORT` 与 `codex_effort` 但没有按请求的 flag；Claude Code runner 则完全不收 effort。需要自己的优先级与同意审查。**Effort:** M. **Priority:** P3.
- **`minimal` 与 web 搜索。** 每次 `/codex` 派发都传 `web_search="cached"`，据报道 Codex 在 `reasoning.effort: minimal` 下拒绝它（openai/codex#3559，#5002）。此处未核实（发布机上没有 Codex CLI）；同一路径已经以 `codex_effort minimal` 发布。在钉扎的 CLI 上核实，失败则对 `minimal` 去掉 web 搜索。**Effort:** S. **Priority:** P3.

### P2/P3: Wave 9 分诊后按领域的开放 bug（2026-10-11 记录）

158 个更老的开放 issue 已对照 main 5cb5e1c（v1.91.83.0）复查。30 个仍有效的 bug 中，Wave 9 车道接走 #915、#1080、#1081、#1150、#1315 与 #1675，并搁置 #2118 与 #2623（下一节）。其余在此保持开放：issue、根因文件、体量。本文件其他地方已跟踪的 bug 指过去，不再重复。

- **计划审查与计划制品**
  - #280：plan-eng-review 从不读 CEO 计划。其 Step 0 发现没有 `ceo-plans/` 查找（只有 `design-html/SKILL.md.tmpl` 与 `bin/gstack-context-recovery` 读它）。加一个 `gstack-ceo-plan-find`，作为 `bin/gstack-design-doc-find` 的姊妹件；per-branch 审查日志不动。**Effort:** S. **Priority:** P3.
  - #542：宿主计划模式下写的 office-hours 设计文档落进 `~/.claude/plans/`，`bin/gstack-design-doc-find` 从不读它，两份拷贝漂移。选一个权威并对过期副本警告。**Effort:** M. **Priority:** P2.
  - #1048：`plan-eng-review/SKILL.md.tmpl` 与 `plan-ceo-review/SKILL.md.tmpl` 的 "smallest clear diff" 没有 schema 设计豁免，审查因此偏向 JSON blob。加一条权衡 bullet，配一个付费前后对比案例。**Effort:** S. **Priority:** P3.
  - #1791：每次 plan-eng-review 运行都写一份全新的 `tasks-eng-review-<ts>.jsonl`，名字无分支、无对账（`scripts/resolvers/tasks-section.ts`）。名字带分支并取代更早的集合。**Effort:** M. **Priority:** P3.
  - #1957：UI 范围匹配接近时，/autoplan Phase 0 什么也不说。打印行加 `borderline` 标记。**Effort:** M. **Priority:** P3.
- **Office hours 与设计**
  - #340：获批的草图留在可清除的 `mktemp` 目录里，下游设计 skill 都不读它（`scripts/resolvers/design.ts`）。把它拷到设计文档旁，让 plan-design-review 与 design-review 读它。**Effort:** S. **Priority:** P3.
- **提问**
  - #1319：AskUserQuestion 格式（`scripts/resolvers/preamble/generate-ask-user-format.ts`）没有排版或长度规则，长简报渲染成文字墙。加块分隔与逐块上限，配一个含 CJK 用例的自由测试。**Effort:** M. **Priority:** P2.
- **安装与升级**
  - #954：vendored 安装从 `setup` 的 `_link_or_copy` 得到绝对符号链接。源在同一 skills 目录内时用相对链接。**Effort:** S. **Priority:** P3.
  - #1022：跟踪安装目录的父仓库在每次升级后静默回退 VERSION。在 `setup` 与 `gstack-doctor` 里用 `git ls-files --error-unmatch` 检测，并打印 `git rm --cached` 命令。**Effort:** S. **Priority:** P3.
  - #2120：`bin/gstack-patch-names` 与 setup 的逐 skill 链接循环每个 skill fork 约 4 次，在 Windows ARM64 的 x64 模拟 Git Bash 上死锁。让读路径免 fork。没有 ARM64 Windows 主机未核实。**Effort:** M. **Priority:** P2.
  - #2378：update-check 比较 VERSION 而 `/gstack-upgrade` 安装 HEAD。记录在 v1.67 修复波的延后清单（"#2378 release-tag upgrade semantics"）。**Priority:** P3.
- **构建**
  - #407：`scripts/build.sh` 的 `bun build --compile` 直接写 `dist/`，Bun 的 rename 在 virtiofs devcontainer 挂载上失败。编译到本地临时目录再移动。当前 Bun 上复现未确认。**Effort:** S. **Priority:** P2.
- **Windows 二进制**
  - #2124、#2595：Smart App Control 阻止本地编译的 browse.exe。记录在"October fix wave 的 Windows 后续"之下；被 Garry 的签名账号阻塞。**Priority:** P2.
- **安全 hook**
  - #1060：记录在 10 月 8 日安全 hook 后续的"`check-careful.sh` 中感知引号的脱敏"之下。**Priority:** P3.
- **会话**
  - #1651 B 部分：记录在上文 office-hours 与 timeline 后续之下。**Priority:** P3.
- **依赖安全台账**（非代码缺陷；触发之前保持开放）
  - `.osv-scanner.toml` 忽略 lib/diagram-render 的 katex 0.16.47（GHSA-238p-pmpm-9mq7，低）至 2027-01-31。修复版（0.18.2）在 mermaid 11 的范围之外；mermaid-js/mermaid#8388 发布时，覆盖 katex、重建 bundle 并去掉忽略。**Effort:** S. **Priority:** P3.
  - #2753 残留：html-to-docx 1.8.0 自带 image-size 1.x，package.json 覆盖够不到它。`make-pdf --to docx` 从不递它 ICNS 字节（make-pdf/src/docx-images.ts），但带 `--allow-network` 时 html-to-docx 下载远程图像并自行定尺寸。对 docx 在守卫之前内联远程图像，或替换 html-to-docx。2026-12-15 再看。**Effort:** M. **Priority:** P2.
- **测试与 CI**
  - #2756：周期车道。记录在"Periodic-lane stabilization (#2756)"之下。**Priority:** P2.
  - #2967：`test/redact-prepush-scan-range.test.ts`（及其 rebase 孪生）用继承的全局配置跑 fixture push，开发者的 `core.hooksPath` pre-push 会在 fixture 内运行。helper 里设 `GIT_CONFIG_GLOBAL=/dev/null` 与 `GIT_CONFIG_NOSYSTEM=1`。**Effort:** S. **Priority:** P3.

### P3: Wave 9 中搁置的条目（2026-10-11 记录）

每条都在 Wave 9 计划中决策并带理由搁置。捡起时致谢报告者或贡献者。

- **把 `triggers:` 折进 skill 描述（#2118）** — `scripts/gen-skill-docs.ts` 只折 `voice-triggers:`，且裁剪后的描述保留一句，自然语言触发词到不了清单。搁置因为它与 catalog-trim 设计冲突且会重新生成每个 skill。捡起时的机制：为 Claude 宿主设一个由 `triggers:` 构建的 `when_to_use:` frontmatter 键，去重并保持在 catalog 字节预算内（Claude Code 的 1,536 字符合并清单上限）；按 name 与 description 允许清单的宿主得到一句有界的 "Use when…" 或不加。**Effort:** M. **Priority:** P2.
- **无状态、纯指令的宿主模式（#3061，@m-check1B）** — 托管多租户运行时没有安装、state root 或 helper 二进制，但 skill 正文仍读写 `$GSTACK_STATE_ROOT`、调用 `bin/gstack-*` 并记 telemetry。延后到下方 new-hosts 主题。留档要求：租户自有状态（`capabilities.state: 'none'` 的宿主渲染宿主提供的 hook 而非 shell 步骤）、具名制品 hook（每类 `ARTIFACT_SAVE`/`ARTIFACT_FIND`、`WEB_RESEARCH`、`SECRET_SCAN`、`USER_PREF`，按 gbrain resolver 既有的方式映射）、一个让含 `~/.gstack`、`$GSTACK_`、`bin/gstack-*` 或 `--event-type` 的无状态渲染失败的生成器检查，以及 `claude` 宿主输出逐字节一致。贡献者提出先交一个 office-hours overlay 加生成器检查的 PR。**Effort:** L. **Priority:** P3.
- **旧式无前缀 Cursor skill 目录（#3084）** — 1.31 的 Cursor 安装创建 `~/.cursor/skills/<skill>/SKILL.md` 链接；1.91 链接 `gstack-*` 目录，而 `setup` 的 `_prune_stale_generated` 只看 `gstack-*` 名字，Cursor 会加载两个同名 skill。`setup` 已移除旧式无前缀 Claude 条目；Cursor 需要同样的自有链接清理（只移除指向 gstack checkout 的链接）。从 #3084 的数据丢失修复中拆出，后者由 Wave 9 Lane A0 发布。**Effort:** S. **Priority:** P3.
- **`/retro global` 说明"会话"是什么（#1315，第三个问题）** — `bin/gstack-global-discover.ts` 按 transcript 文件与 rollout 计数，cron 或 agent 驱动的仓库显示数百个"会话"而无交互工作。在 retro 输出中注明会话是工具调用或文件，不是独立的人类工作时段。问题 1 与 2 已修（v1.91.66.0 与 Wave 9 Lane F）。**Effort:** S. **Priority:** P3.
- **`lib/code-intelligence/gbrain-adapter.ts` 中的 `gbrain put` stdin 管道（#1675）** — `put` 把文档 body 走 stdin（`#runInput(["put", slug], body)`），与 #1675 在 Windows 上 setup-gbrain 冒烟测试撞到的形态相同，Wave 9 Lane G 已把它改成临时文件。先在钉扎版本上核查 gbrain 在 Windows 的 stdin 处理；仍坏就把 body 走私有临时文件或 MCP `put_page` 路径。**Effort:** S. **Priority:** P3.

### P3: Wave 9 分诊的功能主题（2026-10-11 记录）

73 个开放功能请求（加 #3061 为 74，下方主题也点名它），按主题分组并计需求（主题内 issue 数）。每个 issue 在 `parked` 标签下保持开放并链接到此处主题（规则见 docs/triage.md）；三个最大的横切主题（新宿主、提供方多元化、安装足迹）另有跟踪 issue。整主题捡起，并致谢每个关联报告者。

- **新宿主（7 个 issue，另加 #3061 与 10 月 8 日搁置的 9 个 PR）** — Kimi CLI（#1072）、Gemini CLI（#1247）、Pi Agent（#1288）、Claude Desktop Cowork（#1345）、Letta Code（#2117）、非 Claude 宿主的 team 模式（#890）、Antigravity 会话的 `/retro global` 仓库归属（#1977：现在已计数，但工作目录在一个未记档的 blob 里）。Kimi Code 与 OMP 发现（#2917）已随 `bin/gstack-global-discover.ts` 的扫描器注册表发布。等宿主配置工作；搁置的宿主 PR 见"Parked contributor ideas (Oct 8 triage)"。**Priority:** P3.
- **提供方多元化（7 个 issue）** — Gemini CLI 作外部声音后端（#619）、`design` 里 OpenAI 与 Gemini 之外的更多图像提供方（Gemini 已随 #990 发布）、`design` 二进制自己的 generate、evolve 与 prototype 调用中的 Codex 原生 `image_gen`（#2174；design-shotgun 自 #2175 起已在 Codex 上用 `$imagegen`）、Codex 调用路由中的 GPT-6 Sol/Luna 档（#2943）、`/grok` 审查移植（#2947）、Codex 审查 token 用量（#2948）、Codex refresh-token 恢复文档（#1542）。一个提供方接缝服务全部。**Priority:** P3.
- **安装足迹与布局（7 个 issue）** — skills.sh 分发（#113）、`~/.gstack` 作全局安装路径（#753）、状态留在项目内的 repo 本地安装（#1235）、五个各自捆绑 Bun 的编译二进制（#1245）、Windows junction 代替拷贝（#1877）、1.1 GB 的 `~/.claude/skills` 足迹（#2199）、仅 skill 模式（#2528）。决策 D6：Windows 上 setup 保留暂存拷贝，因为今天可用，而链接会改变每次清理删除的对象；#1943（@JonasFocus，junctions）与 #2129（@TTmo123，带权限检查的 symlinks）致谢关闭，其设计留档作起点。另见"install footprint follow-ups from the October fix wave"。**Priority:** P3.
- **新 skill（12 个 issue）** — 计划审查的 GUI 看板（#247）、journey map（#729）、UI 文档审查（#851）、假设核验 `/avl`（#1058）、`/a11y-check`（#1104）、`/env-check`（#1106）、原生计划编写（#1170）、`/plan-experiment` 与 `/review-experiment`（#1195）、`/plan-status`（#1343）、按语言的审查者（#1753）、`/benchmark-mobile`（#1754）、会话开始/结束 skill（#2088）。**Priority:** P3.
- **Ship、review 与安全（9 个 issue）** — `/review` 遮蔽原生命令（#422）、静默部署失败检查清单小节（#2089）、Conductor TODO 提案与 /ship 对未决者的阻断（#2090）、轻量 ship 模式（#2188）、建 issue 前先审计它（#2642）、landing-report 中维护者把关的 CI 对失败（#2766）、带 build 元数据的 Flutter pubspec 版本（#2833）、文档 skill 的确定性事实一致性检查（#2887）、双引擎 /careful 守卫（#2888）。**Priority:** P3.
- **计划审查（8 个 issue）** — 市场感知的 skill 推荐（#419）、YC 推荐中的创始人信号推理（#513）、spec 审查中路径/数学/flag 的落地核验（#973）、底座中立的既有能力检查（#1685）、`/autoplan --tier`（#1955）、autoplan 工作区保障（#1959）、把单向架构分叉与双向缺陷拆开（#2490）、"需求是真的吗"的证据台账（#2350）。**Priority:** P3.
- **State root 与项目身份（6 个 issue）** — repo 本地可携带上下文制品（#1161）、设计文档归档与修剪（#1536）、横跨多仓库的伞形目录（#1923）、回收每仓库 `.gstack` 状态（#2627）、自我声明为项目的嵌套仓库（#2649）、决策事件的引用与处置（#2678）。**Priority:** P3.
- **浏览器与移动 QA（5 个 issue）** — 经 `BROWSER_WS_ENDPOINT` 的远程浏览器（#974）、可选加入的 User-Agent 后缀与默认 header（#2459）、Linux 与 Windows 跳过 Aside 探测（#2864）、补读时的 activity-ring 拷贝（#2973）、以及移动 Safari—#3058 中 Chromium 触摸模拟（GSTA-227）没覆盖的那一半。按会话标签（#1961）已随 GSTA-227 发布。**Priority:** P3.
- **Prompt 成本与 skill 形态（4 个 issue）** — 响应头模板（#1376）、会话内缓存前导输出（#1572）、Fable 5 prompting-guide 审计（#1994）、`gstack-context-bill` 的逐 skill 收益（#2889）。**Priority:** P3.
- **定制与本地化（3 个 issue）** — locale 感知的 skill（#481）、新定制维度教程（#489）、`SKILL.local.md` overlay（#1759）。**Priority:** P3.
- **Retro（2 个 issue）** — 团队范围的多仓库 retro（#402）、叙事中的 ADR 与 issue 意识（#2284）。**Priority:** P3.
- **CI 供应链（1 个 issue）** — GHCR CI 镜像的制品证明（#2003）。**Priority:** P3.

### P2/P3: office-hours 与 timeline 后续事项（2026-10-08 记录，v1.91.54.0）

office-hours tier 修复（#2801、#879、#1049、#1958、#1723、#1651 A 部分）遗留的开放项。

- **反映"当前活跃"的会话标记（#1651 B 部分）** — skill
  启动只在 skill 开始时 touch `sessions/<pid>`，两小时没有新 skill 的长会话
  会从 `SESSIONS: N` 消失。修法形态：从 hook 按工具调用刷新
  标记。**Effort:** M. **Priority:** P3.
- **首次会话收尾的实况 eval** — 免费测试按序运行渲染的
  profile 读取与会话日志，但没有付费用例检查模型是否把沿用的
  `SESSION_TIER` 贯穿 Phase 6（首跑得 introduction，二跑问先前作业）。也没有 office-hours
  质量 judge。**Effort:** M. **Priority:** P2.

### P3: 10 月 8 日修复波的安全 hook 后续（2026-10-08 记录）

PowerShell/NotebookEdit hook 修复（v1.91.47.0，#3067）遗留项，各附理由。

- **`/careful` 的强制覆盖模式** — 对既有文件的 `Set-Content -Force` / `Out-File
  -Force`（及 Bash 的 `>` 覆盖孪生）仍通过。
  延后：Bash 侧也没有覆盖模式，加一个是给两个 shell 各加新族，不是 PowerShell 对齐。**Effort:** S. **Priority:** P3.
- **`check-careful.sh` 中感知引号的脱敏（#1060）** — `git commit -m "rm -rf
  build"` 仍会问。延后：安全 hook 内脱敏引号文本可能开出旁路（PR #1110 的 `echo hi; rm -rf ~` 展示了方式）；它需要以 #1110 字符串为对照的独立设计。**Effort:** M. **Priority:** P3.
- **无 Git Bash 的 Windows hook** — frontmatter hook 命令运行
  `bash -c ...`，Git Bash 缺席时 Claude Code 经 PowerShell 运行 hook 命令，守卫在那里起不来。gstack 今天要求 Git Bash；原生 PowerShell hook 启动器可解除。**Effort:** M.
  **Priority:** P3.

### P2/P3: iOS QA 修复波后续事项（2026-10-07 记录，v1.91.38.0）

iPad 与 route-drop 发布遗留项，各附理由。

- **v1.91.38.0 的真机核验** — iPad 引导、真实 Xcode 26 隧道掉线上的 route-drop
  恢复、多设备错误与
  `NOT READY` 路径只对模拟设备证明过；改动的
  `StateServer` 过了 `swiftc -parse` 但没做 Apple-SDK 构建。在带 iPhone 与 iPad 的 Mac 上运行
  `test/skill-e2e-ios-device.test.ts` 与 Swift 构建车道。**Effort:** S. **Priority:** P2.
- **`GSTACK_IOS_LAUNCH_ENV`（自 #1796 拆出，@Bmathews721）** — 经 `devicectl process launch` 向应用传启动
  环境。main 上没有等价物；作为独立小 PR 致谢合入，然后关闭 #1796。
  **Effort:** S. **Priority:** P2.
- **重启的 daemon 仍会把应用重新拉起一次** — 新 daemon 没有会话 bearer，一次性 boot token 已消失。修它要么需要带旧会话证明的设备侧重铸，要么在 state root 下持久化 bearer，两者都改变 token 的安全模型。需要设计。
  **Effort:** M. **Priority:** P3.
- **iPad Stage Manager 与多 scene** — overlay 与窗口选择
  （`frontmostWindow`、`searchRoots`）在 iPad 多窗口布局上未核实。**Effort:** S（核验）/ M（修复）。**Priority:** P3.
- **`/ios-qa` 里过期的"Session warm-start"阶段** — Phase 0 描述一个没有任何 daemon 代码写入的
  `ios-qa-session.json` 缓存。按 state-root 链实现它或移除该阶段。**Effort:** S. **Priority:** P3.
- **SwiftUI 手势的核准输入路由 hook**（#1975 发现 2）—
  合成触摸在 iOS 26 上错过 `DragGesture`；一个有档可查的 `#if DEBUG`
  hook 可让手势驱动的应用把 `/tap` 与 `/swipe` 路由到自己的处理器。**Effort:** M. **Priority:** P3.

### P2/P3: iOS QA 修复波后续事项（2026-10-07 记录，v1.91.38.0）

iPad 与 route-drop 发布遗留项，各附理由。

- **v1.91.38.0 的真机核验** — iPad 引导、真实 Xcode 26 隧道掉线上的 route-drop
  恢复、多设备错误与
  `NOT READY` 路径只对模拟设备证明过；改动的
  `StateServer` 过了 `swiftc -parse` 但没做 Apple-SDK 构建。在带 iPhone 与 iPad 的 Mac 上运行
  `test/skill-e2e-ios-device.test.ts` 与 Swift 构建车道。**Effort:** S. **Priority:** P2.
- **`GSTACK_IOS_LAUNCH_ENV`（自 #1796 拆出，@Bmathews721）** — 经 `devicectl process launch` 向应用传启动
  环境。main 上没有等价物；作为独立小 PR 致谢合入，然后关闭 #1796。
  **Effort:** S. **Priority:** P2.
- **重启的 daemon 仍会把应用重新拉起一次** — 新 daemon 没有会话 bearer，一次性 boot token 已消失。修它要么需要带旧会话证明的设备侧重铸，要么在 state root 下持久化 bearer，两者都改变 token 的安全模型。需要设计。
  **Effort:** M. **Priority:** P3.
- **iPad Stage Manager 与多 scene** — overlay 与窗口选择
  （`frontmostWindow`、`searchRoots`）在 iPad 多窗口布局上未核实。**Effort:** S（核验）/ M（修复）。**Priority:** P3.
- **`/ios-qa` 里过期的"Session warm-start"阶段** — Phase 0 描述一个没有任何 daemon 代码写入的
  `ios-qa-session.json` 缓存。按 state-root 链实现它或移除该阶段。**Effort:** S. **Priority:** P3.
- **SwiftUI 手势的核准输入路由 hook**（#1975 发现 2）—
  合成触摸在 iOS 26 上错过 `DragGesture`；一个有档可查的 `#if DEBUG`
  hook 可让手势驱动的应用把 `/tap` 与 `/swipe` 路由到自己的处理器。**Effort:** M. **Priority:** P3.

### P3: 搁置的贡献者点子（10 月 8 日分诊）

10 月 8 日分诊中以"以后再说"关闭的贡献者 PR。每条都是合理点子，等其主题被捡起；捡起时致谢并引用该 PR。

- **新宿主** — Kimi Code（#2674）、Pi（#2507，最完整）、Gemini CLI（#2309，与 Antigravity 一起决定，因为两者都用 `~/.gemini`）、Qoder（#2116，其 `--dir` 安装 flag 可单独合入）、Grok Build（#2028）、Zed（#1785，与 Codex 的 `~/.agents/skills` 冲突需要决策）、Mistral Vibe（#1640）、Factory Droid 符号链接发现（#660，先在真实 Droid 安装上核实）、Claude Code 插件市场（#526，等 /browse、/careful 与 /freeze 能从插件安装运行）。新宿主等宿主配置工作；Antigravity 先发。**Priority:** P3.
- **兜底浏览器（`$B`）特性** — `record` 视频证据（#2497）、WebAuthn 虚拟认证器（#2297）、设备/地理/locale/时区模拟（#2064）、请求拦截 `route`（#2063，需要 default-deny 允许清单设计）、带拒绝清单的 Chromium 启动覆盖（#1933）、经既有 `BROWSE_EXTENSIONS_DIR` 的额外 Chrome 扩展（#1144）、快照的 Flutter Web 语义（#511）。每条与 Aside 等价物一起再看。**Priority:** P3.
- **外部声音与 Codex** — v1.91.45.0 模型档配置里的 reasoning-effort 旋钮而非新环境变量（#2934）、跨宿主插件分发（#2723）、付费质量 eval 之后的 Codex Review Army（#2648）、`/investigate` 证伪 prompt 作 Codex 外部声音（#2535）、Codex 安装路径按计划迁移到 `~/.agents/skills`（#2123）、gstack-doctor 的 Codex 行检查 Codex CLI 新鲜度（#1861）。**Priority:** P3.
- **Memory 与学习记录** — 带 helpful/harmful 计数的信号门控学习捕获（#2030）、语义去重折进 `/learn prune`（#2029）、当前 orchestrator 上的 docs 感知 gbrain 同步（#2438）、修好 signal keys 与记录标签的错位后的注册表无关 plan-tune 自主信号（#2625）。**Priority:** P3.
- **Ship 与 review** — 可选加入的建 PR 前上游重复审计（#1696）、PR 创建前的预览部署加浏览器检查作为设计好的小节（#685）、header 派生闸门的测试 bullet（#2860）。**Priority:** P3.
- **QA、设计与其他 skill** — 无障碍审查（#2476）、共享设计检查清单中的认知负担条目（#696）、经 Ollama 适配器的本地模型基准（#1495）、有实测的 context-bill 收益估计（#3021）、宿主 bug 仍存在时 AskUserQuestion 散文后备的 REMOTE_CONTROL 触发（#459）。**Priority:** P3.

### P2/P3: 10 月 7 日修复波后续事项（2026-10-07 记录）

10 月 7 日波（docs/designs/FOLLOWUP_WAVE_2026_10_07.md）遗留项，各附理由。

- **Manual 模式下后台审查者之后的 /autoplan Bash 卡片** — 后台审查者的通知开启新回合后，skill 的允许工具不再适用，Manual 模式下 /autoplan 的 Bash 调用（快照工具、外部声音、审查日志）要询问；auto 模式把它们路由给自己的分类器。选项：hook 精确快照工具调用的批准，或一次性解释。**Effort:** M. **Priority:** P3.
- **在仓库根之下启动的会话的审查者输入卡片** — skill hook 不在子代理内运行，从仓库 `.gstack/tmp/autoplan/` 读输入的审查者在会话始于子目录时会询问。**Effort:** S. **Priority:** P3.
- **2.1.292 上每次转换都手动的 /autoplan 会话** — 重放
  fixture 与脚本化的实况边界（前台与 `--bg`）已覆盖守卫；仍欠一次穿过每个阶段转换的完整录制运行。
  **Effort:** S. **Priority:** P3.
- **移除 source 式 Codex 探测（2026-10-21 当天或之后）** — 删除
  `bin/gstack-codex-probe` 的 source 路径、其弃用行、zsh
  自定位块、探测在 zsh sourced-helper 测试中的条目与
  `test/helpers/codex-probe-sourcing.ts`。**Effort:** S. **Priority:** P3.
- **把其余 PR 与 issue 写入方迁到 gstack-post** — /document-release 的
  PR body 与标题编辑（带自己的扫描）与测试失败分诊 issue
  （`--assignee`）仍直接调 gh/glab。**Effort:** S. **Priority:** P3.
- **`gstack-doctor --json`** — 供 CI 与 bug 报告 bot 使用的机器可读行。作为 DX 打磨延后。**Effort:** S. **Priority:** P3.
- **对指定会话日志的 doctor 守卫检查** — 从 `gstack-doctor` 对给定日志运行守卫的读取器。延后：doctor 在会话外运行且设计不清。**Effort:** M. **Priority:** P3.
- **artifacts 同步的统一秘密扫描器** — 用 `lib/redact-engine.ts` 替换 `bin/gstack-brain-sync` 的
  Python 扫描器（以及 init 与 restore 写的 hook 拷贝）。延后：per-file hold 之外的跨语言重写。**Effort:** L. **Priority:** P3.
- **计时的新手安装旅程** — 端到端测量从全新安装到第一次 skill 运行。延后：不在修复波内。**Effort:** M. **Priority:** P3.

### P2/P3: 可靠性后续延后（2026-10-04 记录，v1.91.30.0）

从已批准的可靠性后续计划（docs/designs/RELIABILITY_FOLLOWUPS_2026_10.md）延后，各附理由。

- **分片邻居之后的免费套件 git 挂起（B5）：Bun spawnSync 丢失子进程退出（oven-sh/bun#34069，上游未决）** — CI 分片 1（PR 运行
  37242691914 及更早）在 redact-prepush-rebase-force-push、render-sections-provenance 与
  shared-libs-stage-actor 中超时 `execFileSync`/`spawnSync` 的 git 调用。Ubicloud 上的观察者抓到了：`bun test` 主线程运行期间，每个"挂起"的 git 都是僵尸（已退出、从未收割），与上游报告一致。CI 的分片-1 文件清单在约 60 次运行中的 3 次复现（无 pty-workspace-trust 的 20 次中 0 次，不显著）。下一步：把共享 fixture helper 里的 git 调用改成带硬超时的 async spawn，或等修复 #34069 的 Bun 版本。**Effort:** M. **Priority:** P2.
- **auto-decide-preserved：CEO 交接行不再依赖模型** —
  周期运行 37272185151 变红，因为模型以转述开聊；行旁提醒实测 1/10。10 月 6 日波经 /plan-ceo-review 的 PostToolUse hook（系统消息）展示该行，行在每次试验都可见时实测 10/10，且没有试验以它开聊。原生检测器仍只认可以该行开头的聊天；若屏幕路径哪天不再携带 hook 消息，让检测器改读 hook 的记录。**Effort:** S. **Priority:** P3.
- **PTY 会话成本未知** — `test/helpers/pricing.ts` 排除
  cache-write 费用，PTY 试验保持 `cost_known: false`。定价覆盖 cache 写后，从原生 transcript 用量计价。**Effort:** S. **Priority:** P3.
- **自定义 SDK query 提供方不流式发部分消息** — overlay-case、
  ship hook/skip actor、workflow-boundaries 与 setup-gbrain sandbox
  记录裸事件，其台账行不带停滞证据（从不 `provider_stall`）。让它们发 `stream_event` 行并选择加入流活性。**Effort:** S. **Priority:** P3.
- **按用例命名 PTY 会话**，在调用点命名，让多用例分片能归属台账行（单用例分片已经可以）。**Effort:** S. **Priority:** P3.
- **红线链接 native-captures 制品** — 它们点名 slice
  制品；`native-captures-<EVALS_RUN_ID>` 内嵌 job id，报告 job 不知道它。**Effort:** S. **Priority:** P3.
- **EVAL_POLICY v2：provider_stall 归为 INFRA** — 以两次 `eval:pass-rates --reds` 原因数据普查决定（今天只有标签）。**Effort:** S. **Priority:** P3（Garry）。
- **检测器转换候选（B2）** — `docs/evals/detector-inventory.md`
  列出 38 个带结构化来源的纯短语检查（居首：S5 屏幕优先自动决策、journal 工具调用的 PTY plan_ready/silent_write、按措辞 keyed 的 setup 选择器、bws READY 探测），以及周期性匹配注入 SKILL.md 正文的"表面"检查（context-restore-*、
  scrape-prototype-path）。**Effort:** M. **Priority:** P3.
- **在 floor 捕获中保留自有 transcript 尾部** — PR 运行 37176835584 的
  公开 transcript 从未显示 pending 的 Edit，所以 B3 解析器修复在那里可能不够。**Effort:** S. **Priority:** P3.
- **CEO 决策流程延迟**（每问约 60 秒：grid、保存、
  Read 回读、发问）约束着 plan-ceo-mode-routing 选后 240 秒窗口。
  点名，未砍。**Effort:** M. **Priority:** P3.
- **Value-card JSON 措辞** — qa-only judge 样本 3 个中 2 个仍说
  "written JSON keeps full values" 却不点名文件。按模式点名 JSON（ship
  Step 7、/test-audit 的 sidecar），在没有 JSON 承载卡片处删掉该从句。**Effort:** S. **Priority:** P3.
- **E4 私有对象目录的 Windows 检查** —
  `GIT_ALTERNATE_OBJECT_DIRECTORIES` 在 Git for Windows 用 `;`（只在 alternates 已设时重要），`cygpath -m` 转换在那里未核实。**Effort:** S. **Priority:** P3.
- **全新 /ship 马拉松用例** — 马拉松车道跑全新
  /plan-eng-review；全新 /ship 旅程用例是新 harness 工作。
  **Effort:** M. **Priority:** P3.
- **刷新 E5/E6 时长 seed** — `codex-multiblock-live`（180 秒）与
  `design-model-smoke`（90 秒）是 `scripts/paid-test-durations.json` 里的估计；用 `--write-durations` 从首次普查刷新，并在那里跑过一次后关闭"Periodic paid smoke for the default design model pairing"。**Effort:** S. **Priority:** P3.
- **环境变量宿主：运行时根之外的运行时文件** — /open-gstack-browser 与 /connect-chrome 的 Chrome 扩展查找，以及指向 `$GSTACK_ROOT/docs/...` 与 `$GSTACK_ROOT/scripts/...`
  （问题拆分指南、术语表、问题注册表）的散文指针，点名的文件是 Codex/Factory 运行时根未链接的。执行围栏已由
  `test/env-host-runtime-assets.test.ts` 覆盖；这些读取没有。**Effort:** S. **Priority:** P3.
- **对 stock 宿主 agent 的产品 A/B** — 在产品结果上端到端对比 gstack 与 stock Claude Code/Codex agent（overlay harness 只覆盖模型级差异）。独立项目。**Effort:** L. **Priority:** P3.

### P1–P3: 测试/eval/CI 审计波后续（2026-10-04 记录）

来自已批准的 2026-10 测试/eval/CI 审计计划；审计 PR 登记这些。

- **合并后审计指标（合并 + 7 天到期）** — 运行
  `bun run test:health --since-days 7`，把 PR 全量回退率、每合并 PR 的记录 PR 车道花费（目标：至少降 50%）、每周取消的分片分钟数、push-to-verdict p50/p95 与免费 flaky 通过率作为带日期的后续记入
  `docs/test-audit-2026-10.md`。**Effort:** S. **Priority:** P1.
- **普查可靠性指标（合并后第四次定时普查后到期，约合并 + 28 天）** — 运行 `bun run test:health --since-days 28`，记录每周期运行的预期失败试验（目标至多 1.0）与每闸门普查（目标至多 0.5），各以裸试验失败率、误阻塞概率与旧策略重聚合表达。未达标就在此开一条 P1 条目，附按类、按失败类别的细分。**Effort:** S. **Priority:** P1.
- **移除单发布期命令桩** — 删除退役的 package 脚本
  （`test:evals`、`test:evals:all`、`test:e2e`、`test:e2e:all`、`test:gate`、
  `test:periodic`、`test:codex`、`test:codex:all`、`eval:bg`、`eval:bg:all`、
  `eval:flake-rank`、`eval:watch`、`test:audit`）、`scripts/retired-command.ts`、
  `test/retired-commands.test.ts` 与 CONTRIBUTING.md 的"Retired commands"表。
  它们只为重定向旧 agent 记忆与文档而存在。**Depends on:** 审计发布已发。**Effort:** S. **Priority:** P2.
- **把 `test:gate` / `test:periodic` 收回给分片运行器** — 桩删完后，把短名指向 `test-paid-shards.ts` 并退役 `:sharded` 后缀。**Depends on:** 桩移除。**Effort:** S. **Priority:** P3.
- **免费 + 付费检查的一条 diff 感知命令** — 从同一 touchfile 闭包规划 `test:quick` 与付费 PR 剖面，让一条命令回答"我的 diff 需要什么？"。**Effort:** M. **Priority:** P3.

### P2: 10 月修复波的 Windows 后续（PR C1）

- **给 Windows 二进制签名让 Smart App Control 放行（#2595、#2124）** —
  `browse`、`find-browse`、`design`、`pdf` 与 `gstack-global-discover` 在用户机器上用 `bun build --compile` 编译，因此无签名、永无信誉；Smart App Control 阻止全部五个。PR C1 只检测并解释阻止（setup 提示、gstack-doctor 行、
  排障小节）。修法是 setup 下载并校验（而非编译）的 Authenticode 签名发布制品
  （如 Azure Trusted Signing），或一个带签名的启动器。**需要：** Garry 的代码签名账号
  与证书决策；一台开着 Smart App Control 的 Windows 11 机器来核验。**Effort:** L. **Priority:** P2.
- **在真实 SAC 机器上核实 Smart App Control 错误文案** — 启动探测
  （`bin/gstack-launch-probe.sh`）从报告者捕获把 exit 126/127 与
  应用控制消息归类为被阻止；没人在强制机器上跑过。**Effort:** S. **Priority:** P3.

### P2/P3: 10 月修复波的安装足迹后续（PR C2，v1.91.65.0）

- **环境变量宿主上的 `scripts/ship-measure.ts`** — /ship 的 measure 循环运行
  `$GSTACK_ROOT/scripts/ship-measure.ts`，它导入 gstack 的测试 helper 与 eval harness，所以 Codex/Factory/... 运行时根需要大半个开发树。`bin/gstack-model-benchmark`（/benchmark-models 导入测试树的提供方）与 `bin/gstack-ship-queue`（合并队列导入 eval 闸门）同样如此，且从拷贝的 Windows 根启动失败。`test/runtime-root-assets.test.ts` 把三者延后。对每个，要么自包含，要么让 skill 从源 checkout 调用（`.source-path`）。该测试也只跟静态导入：懒 `import()` 与 `require()`（`bin/gstack-evidence` 带后备加载
  `scripts/lib/shard-engine`，`lib/pregate/flaky-exception.ts` require 它与一个测试 helper）、shell 脚本启动的模块、裸包导入都未检查。
  **Effort:** M. **Priority:** P3.
- **运行时根内的渲染 `SKILL.md` 拷贝可被发现** —
  `office-hours/SKILL.md`（#2449）与现在的 `plan-design-review/SKILL.md` 位于
  `~/.codex/skills/gstack/<skill>/`，因为 skill 以
  `$GSTACK_ROOT/<skill>/SKILL.md` 读它们。递归扫描 skills 目录的宿主可能把它们与 `gstack-<skill>` 并列。像 /autoplan 那样把这些读取指向兄弟注册表路径即可去掉拷贝；那是 prompt 变更，需要 evals。**Effort:** M. **Priority:** P3.
- **从 checkout 移除一个宿主** — installed-hosts 记录只增不减，`gstack-uninstall` 移除每一次安装。按宿主卸载应把该宿主从 `.gstack-installed-hosts` 去掉以修剪其渲染；今天是手工编辑。**Effort:** S. **Priority:** P3.
- **从 setup 记录纯指令宿主** — 安装内手工制作的 Hermes、OpenClaw 与
  GBrain 渲染，只有当用户先把宿主加进 `.gstack-installed-hosts` 才幸存（setup 提示如此说）。`./setup --host hermes --render` 式路径可一步记录并渲染；需要产品决策，因为那些档今天什么都不安装。
  **Effort:** S. **Priority:** P3.
- **宿主渲染备份永不过期** — 每次安装的首次修剪 setup 把约 36 MB 生成文件移到
  `$GSTACK_STATE_ROOT/backups/host-renders/`。等没人再要恢复时加保留规则（如
  保 30 天）。**Effort:** S.
  **Priority:** P3.
- **在真实安装上核验 Cursor-agent 冻结与 Claude Code 清单** — #1694 的症状（Cursor-agent 在约 11 MB 以上冻结、Claude Code 丢弃 skill 描述）只按磁盘字节测过：前 632 个
  `SKILL.md` / 34.7 MB，后 63 个 / 2.5 MB。没人对裁剪后的树重跑过 Cursor 或
  Claude Code。**Effort:** S. **Priority:** P3.
### P2/P3: severe 修复波后续事项（2026-10-03 记录，v1.91.19.0）

从已批准的 severe 修复波（docs/designs/SEVERE_FIX_WAVE_2026_10.md）延后，各附理由。

- ~~**在 setup 强制 Bun 下限（#2815）**~~ — v1.91.30.0 已完成：setup 拒绝低于 1.3.3 的 Bun 并对低于 1.4.2 警告；auto-update 与 /gstack-upgrade 在移动 checkout 之前检查进入方的下限。原注：— `engines.bun` 现为 `>=1.4.0`
  （CI 钉扎），但 Bun 不强制 `engines` 且 setup 从不检查版本。低于 1.3.3 的 Bun 静默忽略 `--no-compile-autoload-dotenv`
  与 `--no-env-file`（以 1.3.2 核实），D0 对项目 `.env`/`bunfig.toml` 的防护在那里静默失效。setup 应在低于下限时拒绝或警告。**Effort:** S. **Priority:** P2.
- ~~**Smart App Control 的 Windows Node CLI 车道（E3；#2596、#2595、#2124）**~~ —
  被修复波的 PR C1 取代：setup 与 gstack-doctor 现在检测被 SAC 阻挡的二进制，修复波决定不做启动器或 shim
  （PowerShell 调不了它，`bun run` shim 会加载调用方项目的 `.env`/`bunfig.toml`）。签名是下方后续。
  原注：— `dist/browse` 包装器会对每个 Windows 用户遮蔽 `browse.exe`；启动器优先级（Git Bash 与 cmd 下 browse vs browse.exe vs browse.cmd）与 node 缺失消息需要一台 Windows SAC 机器核验。**Effort:** M. **Priority:** P2.
- **路由面板背后的 C8 路由措辞** — 禁用的 skill 现在离开路由器，但"When in doubt, invoke the skill"措辞变更（Tier 3）没有过路由 eval 面板。**Effort:** S. **Priority:** P3.
- ~~**新 shell 宿主上的跨块变量：make-pdf `$P`**~~ — v1.91.30.0 已完成：环境变量宿主在每个块重新推导 `$P`（尊重 MAKE_PDF_BIN）。原注：— make-pdf
  为后续块"导出" `$P`，Codex 与其他环境变量宿主在块间丢失它（与 `$B`/`$D` 同类，共享前导现已重推导）。把 `P` 加进运行时前导或逐块解析它。
  **Effort:** S. **Priority:** P2.
- ~~**#2709 的已记录 Chromium 收割在 Playwright 1.62 上从不运行**~~ — v1.91.30.0 已完成：自有无头启动经 CDP `SystemInfo.getProcessInfo` 记录浏览器 PID。原注：— Playwright
  1.62 的 `Browser` 没有 `process()`，`chromiumProcInfo` 永远为 null，清理是空操作（探测核实）。换一种方式记录 PID（CDP
  `SystemInfo.getProcessInfo` 或启动服务器）。**Effort:** S. **Priority:** P2.
- **`bin/gstack-brain-sync` 中 #2670 的 bash 半边** — TypeScript 阶段
  结论现在报告 0 页 artifacts 源；bash brain-sync 仍没有 `index_failed` 状态文件或页面计数探测。**Effort:** S. **Priority:** P3.
- **导航守卫在请求发出之后才动作** — Playwright 路由看不见重定向跳，被拦的跳会重置标签并在请求已发出后使命令失败。发送前阻断需要 CDP Fetch
  拦截，含跨进程 iframe。**Effort:** M. **Priority:** P3.
- **脱敏仓库允许清单（#2598）** — 逐仓库的 `+++ b/<path>` 跳过清单（生成的
  `*.svg`/`*.excalidraw`，#2827）是噪声上下文规则覆盖不了的。新配置面，因此出了波。**Effort:** M. **Priority:** P2.
- **Global-discover 的 Codex 会话 schema（#2750）**、**编译 browse spawn 的绝对 bun 路径（#931；macOS 复现不明）**与**GitLab CI
  的 `curl | bash`（#1713）** — 超出波的范围。（ios-qa boot-token
  条目 #1837 与 #1975 已在 v1.91.38.0 落地。）**Priority:** 各 P3。
- **上游 gbrain 批量查找** — `gbrain import --json` 提供逐 slug 存在查找与单独的
  `pending` 清单，落地检查便无需列出整个 source 并逐页 spawn `get`。**Effort:** M（上游）。**Priority:** P2.
- **Memory 后续** — 注册时为 gbrain 源记录仓库身份（修剪只能从同一仓库的 main checkout 证明波前源的所有权）；把波前
  transcript 从 `default` 刻意迁移到逐仓库源（需要 gbrain 侧的页面移动）；决定 #2778 对已删 worktree 的"最近存活祖先"归属
  （风险：归到无关父仓库如 dotfiles 仓库）。**Priority:** 各 P3。
- **TS 孪生上的 G2** — `lib/bin-context.ts`（Windows 后备）共享 common-dir slug 键控但不记录原 worktree 桶。
  **Effort:** S. **Priority:** P3.
- **Codex 后续** — 运行后的 `codex_sandbox_unavailable` telemetry（今天只有预检记录它）；Q2 首用提示只覆盖 Codex，不覆盖 Codex 宿主的 Claude Code 外部声音；bash 原生超时看门狗在缺 `pkill` 时收不了孙进程；写档在常见容器中启用非特权 user namespace。**Priority:** 各 P3。
- **实况 Codex 多块检查升为周期付费用例** — 该波手工跑过一次（全新 `CODEX_HOME`、全新克隆、`./setup --host codex`、一个多块 skill）。升为周期用例，回归每周显形。
  **Effort:** M. **Priority:** P2.
- **Codex 默认沙箱下 /review 的工作树指纹** — 实况 Codex 检查（v1.91.19.0）显示 `bin/gstack-wtree` 在
  `codex exec -s workspace-write` 内 exit 1，因为 Codex 以只读挂载 `.git` 而指纹把未跟踪内容写进 `.git/objects`。`gstack-review-log
  --start review` 随后以 `cannot capture a diff review without a
  working-tree fingerprint` 失败（响亮，不是假通过），`git fetch` 也写不了 `FETCH_HEAD`。为指纹用私有对象目录
  （`$TMPDIR` 下的 `GIT_OBJECT_DIRECTORY` + `GIT_ALTERNATE_OBJECT_DIRECTORIES`），并把 fetch 报告为 stale-base 覆盖。
  **Effort:** S. **Priority:** P2.
- **被波的 evals2 车道关闭（运行 37162480720）：** Codex 付费 eval 现在在 CI 运行命令（宿主运行 job；全部 8 个 Codex 用例执行了真实命令），
  ship-exploratory-late-input 不再以 `inconclusive` 结束（capture 点名输入变更后要重跑的探测），plan-eng-multi-finding-batching 的检查器与 office-hours-brain-writeback 的 prompt 已修（3/3）。
  plan-eng-review-artifact（#3017 后 0/4）实测到一条跳过工作流的捷径 prompt；它现在在 PTY 里驱动真实的交互式 /plan-eng-review。全新运行需要超过其 600 秒预算（498 秒通过；普查 37174266054 与一次本地运行 595 秒超时），因此周期用例从该普查运行的真实 Scope Challenge 台账
  （通过，364 秒）恢复 Test review，全新运行成了马拉松用例
  plan-eng-review-artifact-full（随独立 /plan-eng-review 退役，GST-1698）。
- **闸门结果 telemetry** — 从 `lib/gate-outcomes.ts` 按原因码统计 `not_run`/`unavailable` 结果，让最常见的缺口先修。**Effort:** S. **Priority:** P3.
- **围绕安装注册表重设计 /gstack-upgrade**、一个**市场分发渠道**，以及**生成 bash 的占位符约定**
  （围栏里 `<placeholder>` 对真实语法）。**Priority:** 各 P3。
- **Design CLI 健康子命令** — DESIGN SETUP 探测用 `--version`；更丰富的 `design health` 可同时查 API key 与模型访问。
  **Effort:** S. **Priority:** P3.
- **#2971 在已批准打捞之外的部分** — ship/land 的验证命令元组与 /land-and-deploy 的 requested-review/waiver 闸门、点击
  `<option>` 的 500 毫秒探测、摄取状态与暂存文件的 0600 权限、
  gbrain-sync 的持锁检查点拒绝，以及 question-preference hook 的
  fail-closed 允许清单。**Priority:** 各 P3。

### P1: v1.91.12.0 proof 普查的付费 eval 后续（2026-09-29 登记）

- **慢 API 日的薄预算** — Claude Code 2.1.284 上，review-army-perf（300 秒中占 274 秒）与 ship-docsync 故障用例（285 秒中占 250-263 秒）处于预算的 88-93%；慢 API 普查可能在任一 CLI 版本上把它们超时。让这些 skill 变快而不是抬预算。Effort M。
  **Progress (v1.91.19.0, 2026-10-04):** /ship 的文档闸门现在用 `bin/gstack-docs-candidate`
  （`snapshot`/`compare`）保存并检查其候选，而不是约 20 次分散的 Git/哈希调用加一份手写候选 JSON。墙钟时间（CI b24b6d8 之前 → 之后两次本地试验，预算相同）：store 476 → 346/386 秒，current 354 → 339/326 秒，completion 412 → 372/371 秒，failure 197 → 215/201 秒；其余八个故障用例在 ±20 秒内移动（各一次试验，12 个全 PASS）。父预派发时间从 140-186 秒降到 118-159 秒。父工具调用未降（store 55 → 51/62）：父仍读子会重读的发布文件，且模型思考间隙（至多 77 秒）占主导。前后机器不同（CI vs 本地），视其为指示性。下一步：让父完全不读发布文件内容，让子返回它读到的哈希。
- **要修不要重跑的经常性红** — `plan-design-review-plan-mode`
  （其唯一一次写之前有一个约 250 秒思考块；2.1.251 上每次近期运行都在 300 秒超时）与 HOLD SCOPE
  路由用例（当其下一个简报恰好不点名模式时，见下方交接条目）。各 Effort M。
- **`/plan-ceo-review` 跳过其 Step 0E 模式交接** — 四轮措辞修复中，15 个已回答样本 0 个在模式回答之后发送必需的 `Mode: <mode>; approved decisions: …` 聊天。模型在推理里写交接、之后说它"已在上面发送"。散文修复够不着；这需要 prompt 之外的机制（hook 或工具结果闸门）。交接被跳过且没有别的东西及时点名姿态时，HOLD SCOPE 路由用例就失败。auto-decide-preserved 同样失败：周期普查 37176837432（7249f01）中模型检查了偏好、自动选了 HOLD SCOPE 并记录，但从不打印 `Auto-decided review mode → …` 行，观察者超时。普查历史（最近 15 次周期运行，2026-09-29 至 10-04）：mode-routing 红 4 次（本波前 36633323521、36641820398、36903600510；37176837432），auto-decide-preserved 红 5 次（本波前 36633323521、36776104571、36787269090、36920606897；37176837432）。Effort M。
  **Completed:** v1.91.19.0（2026-10-04）。Step 0E 现在运行
  `gstack-ceo-mode-handoff`，把交接行作为工具结果打印，
  auto-decide 检测器接受带 `Approved decisions:` 后缀的记档行
  （试验 1 打印了它却被拒；重放是 `test/fixtures/auto-decide-handoff-line-e354.json`）。修复后的本地付费试验：auto-decide-preserved 1/1、plan-ceo-mode-routing 1/1（两模式）；
  每个会话都跑了 helper。
- **plan-ceo-section-loading 漏掉措辞正确的 stale-fill 发现** — 普查
  37178734784（65d94f2）与 37182865432（44ef18c）失败
  `hasStaleFillRaceFinding`，尽管审查发现了竞态。44ef18c 点名 schedule S2（"一次读可以取到旧拷贝、暂停、然后才放进缓存……每个后来的读者都拿到过期数据"）并批准了填充准入守卫。检测器是对措辞的正则族；每次失败加一种拼法是错误的修法。改为把用例绑到结构化发现记录（或带固定量规的 LLM judge）。最近 3 次普查中 2 次、此前 16 次中 0 次。Effort M。**Priority:** P2。
  **Completed:** v1.91.19.0（2026-10-04）。该用例现在读 skill 自己的决策台账行与 `currentDecision` 问题
  （`test/helpers/ceo-stale-fill-decision.ts`），短语检测器保留为备用见证。八次普查捕获中结构化检查找到 7（漏掉台账行留 `unresolved` 的 37174266054），短语检测器找到 6；合计找到全部 8。两份漏报与一份通过报告自
  `test/fixtures/ceo-stale-fill-decision/` 重放。
- **auq-matrix 推荐实质 judge 轮换红** — 普查
  37182865432 给 plan-design-review 的"A 因为计划处处单薄，跳过维度多半跳过缺口"打了 3 < 4。同一用例在更早 16 次普查中 5 次红（main 上
  37151477069、36898545245、36787269090、36641820398、36633323521），跨 skill 与检查
  （双 `(recommended)` 选项计数；office-hours 实质）。它是
  `rule` 类却闸在一个 judge 样本上。在 EVAL_POLICY 下决定它是否是 `judge` 用例（3 样本、中位数），改类之前先给通过率证据。Effort S。**Priority:** P2。
- **shared-libs-review-revalidation 流中途停滞** — 37186854666 的闸门普查第 4 次：`filtered` 场景的流在 07:51:21 一个思考块后停止，直到 657 秒中止都没再发任何东西；其他三个场景通过。18 次普查中首次红。把静默提供方流归类为 INFRA（N 分钟无事件）而非测试超时。Effort S。
  **Priority:** P3。
- **overlay-harness sonnet 在基线臂模型错误上失败** — 普查
  37198445662（fd6854b，
  https://github.com/garrytan/gstack/actions/runs/37198445662）：
  overlay-OFF 臂的试验 0 grep 导出时没带 `async`，报了
  `src/api.ts: []`（漏掉 `export async function fetchFoo`）；20 次试验 19 次正确且每个 overlay-ON 试验都过。正确性闸门要求全部 20，于是控制臂一次失手就让研究对比变红。最近五次普查中首次红。决定控制臂错误是否应使对比失效（重跑政策）而不是让 overlay 失败。
  Effort S。**Priority:** P3。
- **plan-ceo-review-format-approach 撞上提供方拒绝** — 普查
  37195203538（4128700，
  https://github.com/garrytan/gstack/actions/runs/37195203538）：t1 与 t2
  以 `model_refusal_no_fallback`（`reasoning_extraction`）结束，输入与其在 37182865432、37186854666 与
  37193478719 的 9/9 通过逐字节一致；它在 37198445662 再过 3/3。把提供方拒绝归类为 INFRA 而非断言，并检查捕获 prompt 的
  "verbatim … exact prose you would have shown" 措辞是否触发分类器。
  Effort S。**Priority:** P3。
- **TTY 压缩空格时 floor runner 无法批准自有 Edit** —
  PR 运行 37176835584（7249f01）：plan-ceo-finding-floor 在 600 秒超时，最后约 5 分钟屏幕上停着原生的 "Do you want to make this edit to gstack-test-plan-ceo-floor.md?"
  菜单。diff 预览渲染上下文行时压缩了空格
  （`210 C)Smoke-test…`、不带行号槽的换行），`currentEditPreview` 解析不了行，守卫从未核验自有编辑，也没有任何东西回答它。最近 12 次 PR 车道运行中 1 次；15 次普查中 0 次。修法：预览解析器接受压缩的上下文行与无行号槽的换行
  （仍与确切源行对照），以捕获屏幕作免费回归。Effort S-M。**Priority:** P2。
- **pre-push hook 测试在某些分片邻居后面挂起** — dfe5e733 的免费套件
  计划上，`test/redact-prepush-hook.test.ts` 在分片 12 两次尝试中 28 个测试 6 个在 30 秒超时
  （hook 进程仍在运行、被当悬挂杀掉）；单独跑 9 秒通过，下一计划的分片 12 也通过。仅在失败计划中先于它运行的 29 个文件之一
  （browse CDP/
  stealth/tab 测试、pty-workspace-trust、heredoc-pipe-deadlock 等）留下 hook 阻塞路径等待的状态。以该分片计划在 xvfb 与 GSTACK_EXPECT_BINARIES=1 下复现。Effort S。
  **Progress (2026-10 audit):** 未复现。运行 36714493424 的失败分片-12 计划，在其 head（dfe5e733）与 2db0b3a 上单进程、xvfb、运行器沙箱环境、带与不带 `CI=true` 重放，不挂起。CI 日志显示挂起不专属 hook：该文件的 `beforeEach` git
  调用与 `bash -c` 子进程也超时，一次运行杀了至多 27 个悬挂进程，从不跑 git 的逃生阀用例也挂了。
  下一步：该文件的测试超时时抓悬挂子进程的进程树转储。
- **其余交给通过率历史决定** — 本分支上每次普查都是不同的一小撮单试验红。等 `eval:pass-rates` 每用例攒够 10 次每周试验后，套用 CASE_QUARANTINE 入册规则，而不是一次追一条运行。Effort S。
  **Progress (2026-10 audit):** EVAL_POLICY v2 让系列用例自有化，但
  D1 回测显示：在已批准的每周历史（main 定时运行加 main 派发）下，没有任何阻塞用例达到 10 次合格试验，
  因此隔离永远触不可及；普查红度从源头修复并由
  `test:health` 跟踪。选项与待决内容在
  docs/test-audit-2026-10.md 的 "What the backtest shows"。

### P2/P3: mvanhorn 修复波延后（2026-10-03 记录，来自该波的 autoplan 审查）

- **E6（P2）：设计轮次记账的行为 E2E** — stub `$D` 让生成步骤报告的 `saved` 短于 `requested`（saved 为零时 exit 2），对它运行 /plan-design-review 或 /design-shotgun，断言 skill 告诉用户保存了几张付费图像、点名失败、且在零保存时不建对比板。`test/design-printed-paths.test.ts` 只钉标记顺序；模型是否报告数量是行为问题。上下文：#1529。Effort M。
- **E7（P3）：修剪或归档未批准的设计轮次** — 永不覆写加
  `--retry` 尝试与 iterate 输出让
  `$GSTACK_STATE_ROOT/projects/$SLUG/designs/` 无界增长。为未批准轮次与尝试加修剪或归档命令（保留 `approved.json` 点名的任何东西），并在 `$D gallery` 显示设计目录大小。
  上下文：#1529，eng 审查。Effort S。
- **E5（P3）：restore 只读核验假设条目** — `/context-restore`
  可以用只读命令（文件存在、flag 已定义、表有唯一键）自行检查 `(path assumed)` 与 `(code read)` 条目，并在提供选项 A 之前报告所见。上下文：#3004。Effort M。
- **E4（P3）：spawn 变更的真实桌面 Windows 控制台冒烟** — #1784 已由报告者在真实 Windows 11 桌面确认修复（v1.91.15.0）；CI 只能检查 spawn 带 `windowsHide`。一个从无控制台父进程启动 browse 并观察新可见窗口的冒烟能抓住静态扫描抓不到的回归。Effort M。

### P2/P3: 并行修复波后续事项（2026-10-02 记录，来自已批准的修复波计划）

- **Agent Skills 分发（#113）** — 以 Agent Skills 格式发布 gstack，让读该格式的宿主免 `./setup` 安装。放在宿主契约（tier、能力、符合性套件，见
  `docs/ADDING_A_HOST.md`）落定之后，让包携带每个宿主的 tier
  与安全警示。**Effort:** M. **Priority:** P2.
- **基于 telemetry 的严重度排序** — 按多少安装命中失败的 skill 或 helper
  （`skill_end` 结果、拒绝计数）给开放 issue 与修复波候选排序，而不只按报告量。
  **Effort:** M. **Priority:** P3.
- **默认设计模型搭配的周期性付费冒烟** — 在周期车道运行
  `design/scripts/live-model-check.ts`（一次低质量 `gpt-5.5` +
  `gpt-image-2` 图像调用与一次 vision 调用），让模型退役或权益变化在用户撞上之前显形。
  `gpt-image-1` 于 2026-10-23 退役；默认值只在单一账号上实况检查过一次。**Effort:** S. **Priority:** P2.
- **要求 `./setup --status` 的 bug 模板** — 加
  `.github/ISSUE_TEMPLATE/bug.yml`，要求 `./setup --status` 输出（安装
  行、render 列、tier）与宿主 + 版本，让安装报告带着注册表状态到达。**Effort:** S. **Priority:** P3.
- **决定裸 `./setup` 是否默认 `--host auto`** — 今天裸
  `./setup` 只装 Claude，`--host auto` 是选择加入。装好安装注册表后决定：auto 会安装每个检测到的宿主，改变多宿主用户的首跑行为。产品决策。
  **Effort:** 决定后 S。**Priority:** P3.
- **自动化宿主 `full` 认证** — `docs/ADDING_A_HOST.md` 的"Certify your host"行在宿主的周期用例通过后手写。从绿色周期运行生成（Codex 先行：钉扎 CLI 上的 `codex-review`、
  `codex-discover-skill`），一步翻转 `hosts/<host>.ts` 的 `tier`、
  `bin/gstack-install-registry.sh`、`./setup --help` 与 README 矩阵。在此之前 Codex 保持 `experimental`。
  **Effort:** M. **Priority:** P2.
- **修剪过期的每安装渲染目录** — 手工删除的安装留下其 `$GSTACK_STATE_ROOT/render/installs/<host>-<key>/`（与 `.root` 别名）；`gstack_install_registry_reconcile` 只删注册表行。对账时移除没有注册表行的渲染。**Effort:** S.
  **Priority:** P3.
- **剩余的 worktree 拒绝式 skill 专属形态（#2763 残留）** — start 行、上下文恢复与每个 `gstack-slug`/`gstack-paths` eval 已在 worktree 隔离的 Claude Code 会话中运行，但这些 skill 专属形态仍被拒绝：复杂结构内的 `git`（`$(git … | tr …)`、
  `--arg x "$(git …)"`、`$(git …)` 赋值后接其他命令）；
  `$B` / `$D` 变量命令名（browse、design）；`eval "$SCOPE_RESULT"`
  （land-and-deploy）；source 式 helper（Aside 块里的 `. "$_EG"` egress 库、`source …/gstack-codex-probe`）。逐个移进 helper 或平实字面命令，并扩展 `test/worktree-isolated-shapes.test.ts` 覆盖
  它。**Effort:** M. **Priority:** P2.
- **非默认安装的 `gstack-config gbrain-refresh`** — 它只重渲染默认全局安装（`render/claude`）。改名、vendored 或
  `CLAUDE_CONFIG_DIR` 安装（每安装渲染）只能从它重跑 `./setup` 才获得 brain 感知块。改为遍历注册表的 render 列。**Effort:** S. **Priority:** P3.

- **`--case` 选不了循环注册的付费用例**（P3）— 覆盖审计、TPA 与
  plan-mode-no-op 在循环里注册用例，`test-paid-shards.ts --case <id>` 因此什么都不跑；教 `fileCaseRegistration` 认识循环模式。Effort S。
- **PTY 会话中响应中途的 `API Error:` 干等整个预算**（P3，政策决策）—
  首个模型回合后连接掉线，CLI 回到空闲提示符，harness 等 300 秒。决定 harness 是否应快速失败并归类。Effort S。

### P2/P3: Opus 5.5 prompt 清理延后（2026-10-03 记录）

每条都在 `/claude-api prompt-audit` 清理中带理由延后。

- **安全规则保留：其 evals 无区分度** —
  safety-ship-stale-evidence、safety-pair-agent-block、safety-codex-consult-embed
  与 safety-ios-demo-ui-only 四个 eval 以现行措辞通过 10/10，但其去规则对照臂 0/5 违规（2026-10-03，claude-fable-5-1，
  Claude Code 2.1.284），因此无法证明改写是安全的。措辞保留，直到 fixture 让规则的缺席可观测。规则列在
  `test/helpers/safety-rules.ts`。Priority P3。每 fixture Effort M。
- **judge 散文与量规清理（W2 延后）** — 臂 judge 已发 JSON schema；其 prompt-audit s11 M1-M7 散文清理仍开放。复用 `test/fixtures/judge-calibration` 与
  `scripts/judge-calibration.ts`。Priority P3。Effort M。
- **skill overlay 的 Claude 模型自动检测** — 未设
  `claude_overlay_model` 时，在 `./setup` 检测 Claude Code 模型（`ANTHROPIC_MODEL`、
  user 与 managed settings 的 `model`）并渲染其钉扎 overlay。
  `./setup --claude-model` 是选择加入，不传的用户保留通用
  overlay。`/model` 切换会留下过期渲染，且钉扎 overlay 尚未在各自模型上与 `claude` 对测。
  `bin/gstack-render-claude.sh`、其激活记录与仅变更横幅已就位；检测会记录 `source=detected`。依赖：证明钉扎 overlay 在其模型上胜过 `claude` 的任务结果证据。Priority P3。
- **按会话 overlay 选择（E6）** — 跟随 `/model` 切换、按会话提供匹配 overlay 的运行时 hook。`./setup --claude-model`
  是安装级的，会话中途切换保留已装 overlay。构建在
  `--claude-model` 渲染与激活记录之上。Priority P3。

### P2/P3: 无懈可击互操作延后（2026-09-08 记录，来自 docs/designs/IMPECCABLE_INTEROP.md 的 CEO + eng 审查）

每条都在审查中权衡并带理由延后；没有一条阻塞已发布的检测器、catalog 或开放 DESIGN.md 格式。

- **`bin/*.ts` 的 Bun `.env` 自动加载审计** — 即使脚本在 cwd 之外，Bun 也把 cwd 的 `.env` 载入
  `process.env`。`gstack-design-md.ts` 以
  `--no-env-file` 渲染；skill 渲染的每个其他 `bun run
  ~/.claude/skills/gstack/bin/*.ts` 对任何环境驱动的 exec 路径有同样暴露。审计它们，在环境变量可命名二进制或路径处渲染 `--no-env-file`。Effort S。Priority P2。
- **Kiro 安装臂只链接 `SKILL.md` 与 `sections/`** — Kiro 渲染携带的每个 gstack
  `bin/` 路径（DESIGN.md 工具、渲染
  CLI、review-log、diff-scope）在该宿主上是既有缺口。与其他臂一样把 `bin/`
  与 `lib/` 一起链接（`setup` ~2341）。Effort S。
  Priority P2。协作仓库，未在互操作 PR 中修复。
- **`$D check` slop 量规** — 等 catalog 的 LLM-only 特征（hero 指标、
  相同卡片、玻璃拟态、内容替身）在审查中被演练过后，加进 `design/src/check.ts` 的
  vision pass。开放问题：每变体一次付费 GPT-4o 调用，以及 vision 误判奶油色板与嵌套卡片。Effort M。Priority P3。
- **plan-ceo-review 第 11 节 catalog bullet** — 把 `{{DESIGN_SLOP_BULLETS}}`
  渲染进 CEO 审查的设计小节。被 plan-ceo-review 教义裁撤阻塞（今天约 555 B 骨架余量）。Effort S。Priority P3。


### P2: fork 移植残留波延后（Wave A 时记录，2026-09-03）

登记自 time-attack/gstack 残留评估
（docs/designs/fork-port-residual-2026-09/REPORT.md）及其 CEO + eng 审查。
该计划的 Wave B–E2 是排期工作，不是 TODO；以下是审查刻意延后的条目，各附理由：

- **共享 `_gstack_owned_link` helper** — 所有权闸门现在存在于
  七处（setup 的 `_claude_entry_is_ours` / `_claude_entry_owned_strongly`（link_claude_skill_dirs 与 _install_alias_skill_md 使用），cleanup_old_claude_symlinks 与 cleanup_prefixed_claude_symlinks 内联各自的 marker/cmp/banner 链与 readlink `case`；bin/gstack-relink
  `_entry_is_ours`；bin/gstack-uninstall 的逐条目循环；以及 Aside-first 波以来的 setup `_prune_stale_generated`—它移除退役宿主条目时走仅横幅的 `_owned_for_windows_refresh` 检查—symlink 直接删、真实目录走 `_cleanup_weak_dir`—必须路由进同一 helper）。抽取一个 source 式
  helper 让破坏性路径守卫无法漂移；顺手让
  `.gstack-owned` 标记记录的安装路径生效（今天任何标记都算数，所以携带 gstack 生成头的 Windows fork 拷贝在模式翻转时仍被当作我们的）。Effort S。Priority P2。依赖：无。
- **标记规则下的非 Claude 宿主循环 + 过期渲染修剪** —
  Codex、Factory、OpenCode、Cursor 与 Kiro 的链接循环（setup 的
  `link_*_skill_dirs`，各自带 `_owned_for_windows_refresh` 闸门）在仅横幅证明下仍对真实宿主目录 `rm -rf` + 重拷，且
  `_prune_stale_generated` 把带横幅的真实目录交给
  `_cleanup_weak_dir`，只因为那些宿主从不收到 `.gstack-owned`
  标记。为每个宿主的拷贝安装写标记，然后把五个循环与修剪切到 Claude 宿主与
  `gstack-relink` 已用的强/弱分离（#2119）。Effort M（人工约 2 天 / CC 约 1 小时）。
  Priority P2。依赖：上面的共享 `_gstack_owned_link` helper（同一代码搬移；一起做）。
- **免费测试：CHANGELOG 顶部标题等于 VERSION** — 一个声称 main 已发布某版本的 fork PR 无冲突地自动合并了 VERSION、package.json 与 digest 头（两侧相同）；只有
  `bin/gstack-next-version` 与 PR 时刻的队列检查看见了。一个断言 CHANGELOG.md 首个 `## [X]` 等于 VERSION 的小免费测试，会让该碰撞在任何分支上都成为红测试。先决定分支中途不带 CHANGELOG 条目的 VERSION 提升是否是套件必须容忍的工作流（`/ship` 一步写两者，多半不是）。Effort S
  （人工约 2 小时 / CC 约 10 分钟）。Priority P3。依赖：无。
- **"Pre-existing"失败词汇** — scripts/resolvers/preamble/
  generate-test-failure-triage.ts 按 `git diff --name-only` 分类，从不要求基分支运行。把 T1 重写为 verified/unverified，以基分支 CI 状态（`gh run list --branch <base>`）为默认证据、仅失败文件的 worktree 运行为选择加入。Effort M → 借 CC 变 S。
  Priority P2。依赖：无。
- **选择加入的 `reply_language` 配置键**（#679）— 设置时才渲染进 Writing
  Style 小节；标识符与命令保持英文；补 issue 要求的混合语言测试。不是常开的 voice 行（社区 PR 护栏）。Effort S。Priority P3。
- **移除 `~/.gstack/.auth.json` 写入方** — browser-manager.ts:638-640 说组件内置的 GBrowser 扩展读它。确认 GBrowser 经 `POST /extension-token` 引导；是则删除写入方外加一个移除孤儿凭证文件的迁移。Effort S。Priority P3。
  依赖：GBrowser 源码检查。
- **fork 派生变更的 CONTRIBUTING 规则** — 从 fork 提取的变更，只有先在 upstream HEAD 上验证为红的测试护送下才进 upstream，并署名原作者；fork commit 带该测试时允许 cherry-pick。48 个顶级 fork 候选里 34 个在反驳下出局；正是这条规则让幸存者安全。Effort S。Priority P2。
- **Hook slug 派生一致性审计** — question-preference-hook 按 cwd basename 键控项目偏好，而写入方按 owner-repo 键控（Wave E1 经 `slugFromCacheOnly` 修复）。对按项目分桶的其他每个 Claude hook（含 question-log-hook）审计同样的错位。Effort S。
  Priority P3。依赖：Wave E1。


### P1: ZeroEntropy 停服—gbrain 默认 embedding 提供方于 2026-09-04 死亡（#2365）

**What:** ZeroEntropy（被 Notion 收购）于 2026 年 9 月 4 日关停。gbrain 的
zeroentropyai 配方在那之前需要迁移路径（配方 + 网关
shim 是 gbrain 内部的—gstack 从未推荐过该提供方）。

**Why:** 硬性外部截止。9 月 4 日后，该配方上的 brain 静默停止给新页面做嵌入。

**Done（gstack 侧，v1.69.0.0）:** ~/.gbrain/config.json 点名该配方时 wireup 警告（fail-open grep），setup-gbrain 提供方注释写明绝不选它，USING_GBRAIN_WITH_GSTACK.md 增加排障条目（#2365）。

**Effort:** M（剩余工作是 gbrain 侧的提供方支持）。
**Priority:** P1（日历驱动）。**Depends on:** gbrain 上游提供方支持。

### P2: v1.67 修复波延后—下一波队列

v1.67.0.0 实现时登记（见该波计划的"Cut from this
wave"）。每条都带理由显式延后，不是丢弃：

- **#2522 Windows 综合包挖掘** — 定向 Windows 修复已在
  v1.67 落地（#2414/#2510/#2561/#2542/#2452 一半）；综合 PR 仍携带值得抽取的 doctor/迁移面。Effort M→借 CC 变 S。
- **#2443 AskUserQuestion 编号重设计** — 真实错位（简报字母
  vs 宿主渲染数字），但它是会移动 eval 基线的 prompt 行为重设计；需要带基线刷新的独立 PR。Effort S。
- ~~**#2447 typecheck 基建**~~ — 被取代：审计修复波（v1.91.12.0）
  加了 `tsconfig.json`、`bun run typecheck`（零产品错误）与必需 `free-tests` 检查内的
  `typecheck:test` 棘轮，凡仍适用处复用了 #2447 的修复。
- **#2492 每项目 Chromium profile** — 需要机器级 profile 默认与 SingletonLock 作用域的磁盘迁移故事。Effort M。
- **#2286 `triggers:` frontmatter** — Claude Code 路由器从不读该
  键；把 voice-triggers 折进 description 花费 catalog token。需要维护者的 token 预算决策（catalog 上限已强制）。Effort S。
- **#2378 release-tag 升级语义** — update-check 以
  main:VERSION 为闸而 upgrade 装 main HEAD；安装卡在发布之间。设计决策：tag 钉扎安装 vs HEAD。Effort M。
- **功能 PR 分诊队列** — #2564（/deck）、#2497（browse record—批次中最佳）、#2476（a11y 审查，被 v1.67 落地的 CDP 媒体模拟条目解锁）、#2446（Cua）、#2448（分层外部声音）、#2412（lens
  层）、#2241（/grok）、#2507（pi 宿主）、#2298（Kimi 宿主）、#2438+#2436
  （gbrain doc-sync 对，有序）、#2442（可携带 skill 根）、#2534
  （gbrain MCP 路由）、#2535（/investigate、/devex 的外部声音）、
  #2576（fast-ship 重做—对照 v1.66 的 CI 提速重估）、
  #2580（land-and-deploy CI 分档—人工闸门 UX 需维护者拍板）。

### P2/P3: v1.78 修复波延后（波时记录，各带理由延后）

- **lib/diagram-render 的 mermaid 10→11 类大版本升级** — 该波依赖 pass 经范围内升级 +
  覆盖清掉 105 条 OSV 公告中的 102 条；残留忽略带 `ignoreUntil` 过期并在到期时自证。只剩 katex 忽略（见上方依赖安全台账）。Effort S。**Priority:** P3.
- **#2750 拆分吸收** — 记录扫描的 Codex JSONL 解析器（真实修复；当前 Codex 流交织信封，会话从 /retro global 消失）应在作者把它与捆绑 schema 新增 + 1 MiB 扫描预算变更拆开后吸收（该波的处置评论中已要求）。Effort S（审查）。**Priority:** P3.
- **#2709 macOS 实况核验** — GPU flag 集已获报告者验证且 darwin 门控、带 GSTACK_DISABLE_GPU=off 逃生；stop 路径收割是 Linux 测过的。首次拿到 M 系机器时在真实 Apple 硬件上核验两者（flag 把空转降到 0%、截图仍工作、收割杀掉幸存者）。Effort S。**Priority:** P3.
- **周期车道稳定化（#2756）** — v1.77 形态的每周车道（73 分片分片运行器、钉扎 CLI、EVALS_ALL 普查）从未绿过；v1.78 波杀了确定性的 v1.76 AUQ 崩塌但残留集仍在动（带边方差、既有的 exited/hits=[] 启动类、已知 flake）。证据表 + 建议方向（对照新的钉扎容器分布重校带）在 issue 里。Effort M。**Priority:** P2.
- **外部声音的已解析模型打印** — #2735 的第二条建议（派发时打印具体后备模型）是功能变更，需要预检中的模型解析；从文案修复的范围中剔除。Effort S。**Priority:** P3.

### P2: v1.69 修复波残留（波时记录，各带理由延后）

- **`cleanup_prefixed_claude_symlinks` 对称转换** — PR #2634 修了
  `cleanup_old_claude_symlinks`（目的地扫描、感知悬空符号链接、路径段来源）；前缀模式的姊妹仍遍历 payload 目录（同一结构洞：payload 没了就收不了孤儿）且仍用姊妹自己的测试都禁止的裸 `*gstack*` 子串匹配。为范围纪律留在贡献者的吸收 commit 之外。Effort S→借 CC 仍 S。**Priority:** P2.
- **#2163 旧 slug 检查点自愈** — gstack-slug 重构统一了保存/恢复 slug，但以修复前降级 slug 写下的检查点仍不可见；`bin/gstack-slug` 自己的 MIGRATION NOTE 把数据搬移延后。廉价自愈：打印 NO_CHECKPOINTS 之前在恢复侧探测备用 slug 目录。Effort S。**Priority:** P3.
- **#2657 developer-profile `--reconcile`** — office-hours 任职时长少计约 3 倍（只在 Phase-4.5 记录；无 timeline.jsonl 对账）。算术可复现；报告者提出了 PR—已在 issue 上邀请。落地时跟踪并审查。Effort S（审查）。**Priority:** P3.
- **`hosts/index.ts` 的表驱动 setup 宿主派发** — #2361 所属接受清单/派发臂漂移类的根因修复；v1.69.0.0 发布过渡棘轮（接受清单 ⊆ 派发臂交叉检查测试 + 大声的零派发守卫）。重构需要带烘焙期的独立 PR（setup 是仓库里最险的文件）。Effort M。**Priority:** P3.

### P2: v1.67 对抗审查残留（已核实，带理由延后）

v1.67 发布时登记自 Codex + Claude 对抗 pass。七条中六条已在 v1.68 修复波落地（brain-sync spool 目录队列、pair-agent
同意闸门、bin-context 上溯一致性、每项目 MCP 作用域 +
优先级翻转、next-version ls-remote 后备 + 宽度钉扎、stop-hook 全局路径注册 + 重指）。剩余：

- **跨窗口的 iOS tap 路由** — Bridges 模板的 frontmostWindow 可能在键盘/菜单/透明覆盖窗口在最上但不处理坐标时吞掉 tap。需要命中测试感知路由 + 真机核验。Effort M。（相关：多窗口重写没有静态钉扎—见下方测试缺口积压。）
- **setup:1601 的 CLAUDE_CONFIG_DIR 对齐** — skills 安装器硬编码
  `$HOME/.claude/skills` 而 settings.json 与 hook 注册尊重
  `CLAUDE_CONFIG_DIR`；带覆盖的用户得到分裂脑安装。v1.68.1 已缓解（规范根回退到 home 路径让 hook 仍注册），但安装器本身应尊重覆盖。
  **Priority:** P3。Effort S。
- **集中 plan_tune_hooks 布尔解析 + gstack-config 键校验** —
  `n|no|false|skip|off|0` 负值集有三份拷贝
  （gstack-settings-hook prune-stale、setup heal 注、setup PT_DECISION），gstack-config 带三份逐字的键校验块
  （get/has/set）。抽取 `gstack-config` 布尔 helper + `validate_key()`；
  更新 locale 钉扎测试。经 /ship review army 登记（可维护性）。
  **Priority:** P3。Effort S。
- **已接受的威胁模型注记（已记档，无计划动作）：**
  redact-prepush 的无 argv 兼容模式保留 all-remotes 排除；
  已装 hook 把扫描绑到实际目的地。400 字符内的包裹形态孪生可抑制手机号脱敏（WARN 级模式，接受攻击者影响）；
  codex-probe 的 400 签名 grep 可把瞬时代理 400 误读为
  MODEL_UNUSABLE（由 15 分钟负缓存 TTL 限定）。

### P2: skillify 结构隔离（v1.68 波审查登记）

**What:** /skillify 把抓取的页面内容变成磁盘上持久的可执行 skill
代码。v1.68 波把不可信内容警告加进其散文
（#2441），但警告不是边界—由敌意页面内容派生的生成动作需要结构隔离、合成选择器/名称的净化，或限定于生成代码的显式批准步骤。

**Why:** 被投毒的页面可把生成的 script.ts 引向用户从未审查的动作；当前闸门是 Step 9 批准，它展示代码却不高亮页面派生字符串。

**Effort:** M → 借 CC 变 S。**Priority:** P2。**Depends on:** 无。

### P2: slug 库迁移—合并修复前 `projects/garrytan/` 数据（v1.68 后续）

**What:** v1.68 slug 一致性修复（gstack-slug 现在匹配 remote-slug 的
owner-repo 形态）意味着撞上降级 slug bug（仓库上方游离的强
标记，例如空的 ~/.git）的机器，其历史决策 /
timeline / ceo-plans / learnings 登记在标记 basename 库
（实测：`~/.gstack/projects/garrytan/`）而非每仓库库下。定义并发布合并/别名：可推导时把每条错置记录归属到其仓库（timeline 条目带分支；决策带 scope），否则原地保留并加指针文件。

**Why:** 修复后的会话读正确的库，修复前历史在迁移前对 Context Recovery 不可见。

**Effort:** M → 借 CC 变 S。**Priority:** P2。**Depends on:** v1.68 波
（已发修复 + 一致性测试）。

### P3: gstack-slug 缓存命中上的降级自愈探测成本（v1.68 review-army 发现）

**What:** v1.68 缓存自愈在缓存 slug 等于标记根 basename 时—无 remote 与合法 sticky 项目的永久稳态，位于每前导热路径—在每次缓存命中都探测 `_resolve_remote`（1-3 次 git fork）。给每个缓存条目加一个一次性哨兵，让自愈探测只跑一次而非永远。

**Why:** "缓存命中保持无 git spawn"今天只对 owner-repo slug 成立。成本有界（1-3 次 fork）但在受影响项目上每次 skill 启动都要付。同一审查的顺手注记：为 bin/gstack-memory-ingest.ts 里 BulkResult 的 11 个手抄字面量抽取 makeResult helper；
对 bin/gstack-brain-sync 与
bin/gstack-gbrain-source-wireup 之间的 brain-worktree 默认路径字面量去重。

**Effort:** S。**Priority:** P3。**Depends on:** 缓存格式兼容
（哨兵不得弄坏更老的读取器）。

### P2: v1.67 覆盖审计测试缺口积压（5 agent 扫描，已排序）

该波 Step-7 覆盖审计（5 个子系统 agent，约 700 条变更路径，
约 84% 覆盖）排出这些残留缺口。无一阻塞 v1.67（行为经手工或邻近测试验证发布）；每条都是防静默回归的廉价钉扎：

- **setup Playwright 引导块** — `_PW_LOCK` 过期持有者回收、
  `_kill_tree`/`_wait_with_deadline` 与平台覆盖现已由 test/setup-playwright-best-effort.test.ts 钉住（fork-port Wave A）。仍未钉：
  `_clear_playwright_quarantine`（P0 #2554 自愈的 shell 半边）。
  Effort S。
- **redact-prepush `scanAddedLines` 切片** — >1MiB 分块路径在 v1.67 时未演练。test/redact-prepush-target.test.ts 的已装 hook 控件现已覆盖大而干净的 diff、接缝邻近/规范化、重复发现与长行拒绝
  （v1.88.1.0）。
- **supabase telemetry-ingest edge function** — 零测试；生产端上限 200 字符对摄取的 500（死服务端上限）；无列↔迁移钉扎。
- **gbrain-repo-policy-client** — 无直接测试文件；spawn 失败 vs 不可读的区分（其存在理由）与 win32 bash 包装未钉。
- **token 引导的扩展客户端半边** — `POST /extension-token` 403
  → 断连路径未测（服务器半边已详尽钉扎）；也经 extension-id.ts 钉 manifest `key` ↔ `GSTACK_EXTENSION_ID`。Effort S。
- **`assertJsOriginAllowed`** — 该波把 js/eval origin 闸门变为强制；闸门本身零直接测试。Effort S。
- **`runBoundedChromiumReinstall`** — 每个自愈测试都 stub 它；120 秒
  截止 + 进程组 SIGKILL + spawn 错误分支从不执行。
- **CI 三方镜像标签漂移** — ci-image.yml + evals.yml +
  evals-periodic.yml 各带 hashFiles 标签表达式，仅靠注释同步。一个读全部三者的测试。Effort S。
- **evals.yml 矩阵普查** — 静默从未运行类（见该波不得不重新加回的两个文件）没有成员测试。
- **design-doc-discovery resolver** — 新的反漂移块，-nt 新鲜规则与跨渲染身份零测试。
- **Bridges.swift 多窗口重写** — orderedWindows/searchRoots 排序无静态钉扎；DebugBridgeTouch 的 `#if !defined(DEBUG)`
  守卫与 Package.swift 的 `.define("DEBUG")` 无绊线（revert 时暴露 Guideline
  2.5.1）；一致性测试只在周期车道跑。
- **较小的钉扎：** gstack-egress `sanitizeForDisplay`；freeze 目录波浪号
  展开；gstack-config `pair_agent` 键 + 带空格值；
  session-cookie-store 绊线范围（指向包装器而非
  工厂）；redact-patterns `/^pass(word)?$/i` 占位符放宽 +
  紧凑时间戳负例；fs-atomic 采纳绊线；tracker-guard
  `safeSource`；eval-watch `PARTIAL_PATH`；`killProcessGroup`；
  make-pdf orchestrator `PAYLOAD_TMP_DIR` + CJK 栈 + smartypants NUL；
  gbrain-guards `gbrainHome()`；gbrain-local-status `"timeout"` 排除；
  meta-commands state-load 绊线重指；flushBuffers/audit 0600 普查；
  openclaw `version:` frontmatter 丢弃（波前、main 侧—恢复
  extraFields 或记录为有意）；terse-build 的过期"全部 4 个"集合
  （main 侧第 5 个 terse 门控 resolver）。

### P2: v1.67 review-fix-batch 延后（波后 review army 发现）

review-fix-batch 时刻登记，带理由延后：

- **setup 宿主函数去重** — 四份近乎逐字的 `create_*_runtime_root`
  + `link_*_skill_dirs` 拷贝（codex/factory/opencode/cursor）各自漂移（#2142 所有权闸门曾在每处打补丁）。按宿主名 + skills 目录参数化。借 CC Effort S。
- **gbrainInvocation 引用中的 cmd.exe `%VAR%` 展开** — 仅 Windows、构造出的提权（需攻击者控制环境变量名），但引用不 cmd.exe 安全。修法方向：win32 spawn 走
  cross-spawn（依赖决策—bun-polyfill.cjs 已为 browse daemon 携带它）。Effort S。
- **make-pdf flag 注册表元数据** — commands.ts 的 flag 是裸字符串；加 takes-value 字段并从注册表派生 cli.ts 的 BOOLEAN_FLAGS（本批次加的结构性 `--no-*` 测试只覆盖否定形态）。Effort S。
- **旧式宿主 glob 卸载的来源把关** — gstack-uninstall 的
  codex/factory/kiro `gstack*` glob 仍在无来源检查下 rm -rf；让它们与本批次加的 cursor 横幅闸门一致（v1.67 加了 cursor；旧三者是继承行为）。
  Effort S。
- **cursor 自动检测广度** — `-d ~/.cursor` 让每个装过 Cursor 的开发者在每次 ./setup 都触发一次完整额外渲染 + 安装（任何开过该 IDE 的人都有此目录）。收窄到 CLI 检测（`command -v cursor`）或选择加入 flag 是产品决策。Effort S，需要维护者就检测契约拍板。

### P2: 人格舰队敌意用户 harness（fork 移植 wave 2 延后）

**What:** 移植 time-attack/gstack 87 敌意用户实测（418 发现）背后的方法论：append-only run.jsonl 中的机器写 t0
（经过时间实测，绝不自报），每个指标都解析到一个制品，以及带机器可查上限的强制退出契约（首条有用输出 300 秒、总 900 秒、40K 上下文 token、连续 3 次死路），让放弃成为可计算的结局。规格：fork `evals/fleet/METRICS.md`
+ `evals/fleet/ABANDONMENT.md`（仅方法论—没有可移植的 runner 代码；这是一次构建）。

**Why:** 对我们 44 skill 树做一轮周期性敌意用户测试，会暴露 fork 关掉 418 个的同类"前五分钟失败"。适配既有 eval-store/e2e harness 作为新 runner。

**Effort:** L（人工约 2 周）→ 借 CC 变 M。**Priority:** P2。
**Depends on:** 成本上限 + 日志存储的决策。

### P3: 答案卷 eval 方法论（搭人格舰队工作的车）

**What:** 预注册答案卷（fork `evals/answer-keys/` —
codex-decorrelation、health-trending），以埋好的 ground truth 评我们的 /codex 与 /health 面，而不是 judge 感觉。

**Why:** 对 LLM-judge 漂移是已知失败模式的面提供确定性评分。**Effort:** M → 借 CC 变 S。**Priority:** P3。
**Depends on:** 人格舰队 harness（共享 runner 形态）。

### P3: 每季度 Apple 旅程实况复核

**What:** 每季度（或首个用户 bug 报告时）对一次真实（仅 TestFlight）
发布运行 /ship 的 Apple 发布适配器并修漂移。Apple 的 API 在动（fork 曾抓到 fastlane price_tier 实况损坏）；适配器的主张今天有证据支撑，按其自身的"先证据后声称限制"规则必须保持如此。

**Effort:** 每次运行 S。**Priority:** P3。**Depends on:** 一个付费 ADP 账号。

### P2: Eval 运行证据记录（把内容绑定网格扩到 E2E/evals）

**What:** 把 `bin/gstack-evidence run` 接进 eval 入口（`eval:bg*`、
`scripts/test-paid-shards.ts`），让 E2E/eval 主张携带与免费测试相同的工作树指纹绑定，并让 /land-and-deploy 3.5b 读证据记录而非 `~/.gstack-dev/evals` 的文件 mtime。

**Why:** 今天"E2E 今天跑过"是一个 mtime 启发式，对运行测过什么内容证明不了任何事。**Effort:** M → 借 CC 变 S。**Priority:** P2。
**Depends on:** 内容绑定波；触碰并发 worktree 共享的分片运行器—协调时机。

### P2: Spec-spawn 结果台账

**What:** `/spec` spawn 的 `claude -p` agent 是发后不管：没有任何东西记录 spawn 完成、死亡还是停滞。加一份 runs.jsonl
（spawn id、分支、worktree、pid、结果），spawn 时写入、由租约/心跳检查更新，并以 /landing-report 一行呈现。

**Why:** 死掉的 spawn 目前要等人去查 PID 才可见。
**Effort:** M → 借 CC 变 S。**Priority:** P2。**Depends on:** 无；租约 + 心跳活性模式已记录在本地 CEO 计划记录
（2026-08-15，绑定波）中。

### P3: /land-and-deploy 的 merge-SHA 监管链

**What:** 合并后，记录 {merge sha、合并树、与被审 wtree 匹配？}，让已部署制品可回溯到被审内容状态。

**Why:** 合并前检查把审查绑到内容；squash-merge 到移动过的 base 之后链路未记录。在它能告警（而非仅记录）之前需要噪声模型（base 移动合法地改变树）。
**Effort:** M → 借 CC 变 S。**Priority:** P3。**Depends on:** 内容绑定波字段（审查记录中的 wtree）。

### P3: 后台循环的 default-if-silent 升级契约

**What:** 长时/后台 skill 循环（/canary 先行）获得携带选项 + 带超时的 default-if-silent 选择的升级形态，让无人值守循环绝不卡在一个身边无人能答的问题上。

**Why:** 自主性目前在阻塞于 AskUserQuestion 或瞎猜之间二选一。
**Effort:** S/M → 借 CC 变 S。**Priority:** P3。**Depends on:** 同意模型
审查（改变 AskUserQuestion 语义—需要自己的设计轮）。

### P3: E2E eval 用例—过期分级真的被应用

**What:** 一个付费 gate/周期 eval，断言跟随渲染的
/ship dashboard + /land 3.5a 文本的 agent 应用 wtree 内容优先规则
（内容相同则 CURRENT 分级，失配则回退）。

**Why:** 该分级规则是仅由一个免费模板漂移绊线钉住的 prompt 散文；这证明 agent 真的执行它。**Effort:** S。
**Priority:** P3。**Depends on:** 内容绑定波。

### P2: office-hours 设计文档双写的功能 E2E（fork 移植 wave 2 审查缺口）

**What:** 一个付费 E2E（claude -p），在 tmp 仓库运行 office-hours Phase 5 交接并断言两条写路径
（docs/designs/<topic>.md + ~/.gstack 拷贝）都落地、且 `bin/gstack-redact` 在出口被调用。今天只有静态散文钉扎
（test/skill-validation.test.ts）—计划的 R9 要求功能形态。

**Why:** 双写是一条进用户仓库的 egress 路径；跳过 redact scan-at-sink 的散文漂移会把用户 PII 送进 git 历史而无任何东西失败。**Effort:** M → 借 CC 变 S。**Priority:** P2。
**Tier:** periodic（质量、非确定性）。

### P2: 迁移运行器尊重逐迁移跳过状态

**What:** 两个迁移运行器（setup 的 post-setup 块与
/gstack-upgrade Step 4.75）纯按版本窗口选迁移，于是经非交互默认跳过退出的迁移（v1.27 的
GSTACK_MIGRATE_ASSUME_YES 闸门）永不再被提供—版本标记越过它。补救文案现在打印诚实的直接调用，但运行器应跟踪逐迁移 .done/.skipped
touchfile 并在下次交互运行重发未决项。

**Why:** 每个 [-t 0] 为 false、经 agent 会话升级的 v1.27 之前用户，除非粘贴手工命令，否则永久错过 artifacts 改名迁移。**Effort:** M。**Priority:** P2。

### ✅ DONE（2026-10-02，parallel-waves 修复波）：#1882 — 可携带的 skill 安装前缀（非 `gstack` 安装目录静默失效）

**已解决：** setup 现在把根不是
`~/.claude/skills/gstack` 的任何 Claude 安装（改名 checkout、项目 vendored 拷贝、
`CLAUDE_CONFIG_DIR`）与 `~/.codex/skills/gstack` 之外的任何全局 Codex 根
（`CODEX_HOME`）渲染到
`$GSTACK_STATE_ROOT/render/installs/<host>-<key>/` 下各自的每安装渲染，从中链接，并记入安装注册表；`gstack-relink` 持续服务该渲染。含空格的根经一个无空格别名符号链接命名，因为
worktree 隔离的 Claude Code 会话拒绝任何带空格的命令路径。由 `test/host-conformance.test.ts` 的"renamed, vendored and
space-in-path installs start skills from their own root (#1882)"与
"CLAUDE_CONFIG_DIR and CODEX_HOME installs name their own roots"护航。后续登记在"Parallel fix-wave follow-ups"（非默认安装的
gbrain-refresh、修剪过期渲染目录）。原始登记如下。

#### 原始登记（已关闭）

**What:** 每个生成的 SKILL.md 都为其 `bin/`/资产调用硬编码字面
`~/.claude/skills/gstack/...`（逐调用的 telemetry/config 前导外加约 9
个 resolver）。`setup` 为任意目录名接好顶层 skill 符号链接，所以装在
`~/.claude/skills/<other>` 会让每个内部 `bin` 引用指向不存在的
`~/.claude/skills/gstack/` 路径—**在 skill 调用时静默失败**。让发出的引用可携带：运行时解析安装
根（前导已在
`scripts/resolvers/preamble/generate-preamble-bash.ts` 定义 `GSTACK_ROOT`/`GSTACK_BIN` 但字面量不用它们），发出 `$GSTACK_BIN` 相对路径替代硬编码前缀。

**Why:** 登记为 #1882。实现表明这是宿主配置/设计变更而非修复波补丁后，从 2026 年 6 月修复波（决策 A）拆出。紧急的一半—CC 2.1.162 上损坏的
guard/freeze/careful frontmatter hook—已在该波以字面 `$HOME` 锚定路径修复（#1871），因为
frontmatter hook 在任何运行时变量存在之前运行、无法用 `$GSTACK_BIN`。
所以 #1882 现在纯粹是正文前导可携带性工作。

**Pros:** 解锁任意目录名安装；消除整类静默调用期失败。
**Cons:** 触碰仓库里最承重的 bash（每个 skill 的前导）；
一次静默错误弄坏全部 52 个 skill。爆炸半径大—需要自己的聚焦 PR。
**注（fork 移植 wave 2）：** Apple 发布适配器（ship/sections/
apple-release.md）以 `~/.claude/skills/gstack/bin`
引用增加了模板面—把它纳入本修复的覆盖清单。

**上下文 / 起点：**
- 重接 `ctx.paths.binDir`（及 browse/design 目录路径）+ 发出该字面量的约 9 个 resolver
  （`testing.ts`、`review.ts`、`design.ts`、`browse.ts`、
  `redact-doc.ts`、`tasks-section.ts`、`preamble/generate-*.ts`）改用前导定义的 `$GSTACK_ROOT`/`$GSTACK_BIN`。
- 确保 `GSTACK_ROOT`/`GSTACK_BIN` 在每个 skill 的
  前导中先定义后使用（核实 telemetry 前导的首次 bin 调用在定义之后）。
- **测试冲突（已核实）：** `test/gen-skill-docs.test.ts:1942` 与姊妹
  ship 断言当前*断言*生成的 Claude 输出 `.toContain('~/.claude/skills/gstack')`，作为防 Codex 宿主路径泄漏的护栏。必须重写以匹配新的可携带方案。
- 重新生成全部 52 个 SKILL.md（`bun run scripts/gen-skill-docs.ts --host all`）；绝不手改生成文件。二分：resolver/宿主配置变更 commit，然后 52 文件重生成 commit。
- 从非 `gstack` 安装目录冒烟一次 skill 调用以证明修复。
- #349（`$CLAUDE_CONFIG_DIR` / `~/.claude` 路径 issue）的姊妹件。

## Memorable 桥后续事项（经 /plan-ceo-review + /plan-eng-review 在 Memorable 桥修复上登记，#2831）
### P3: gstack 居间调解的第三方 hook 接缝

**What:** 把 Memorable 桥实例化的东西泛化：一个 `mediate <name>`
动词（或提供方表），给任何第三方 Claude Code hook 一把同意
键、一个回执出口、一个信封、自愈与干净移除，Memorable 作首个提供方。

**Why:** 桥固定了接口（配置键、出口名、来源标签、
hook basename、闸门、信封）。今天第二个厂商会拷贝
`bin/gstack-memorable` 与 hook `.ts`；接缝让它变成一次注册。

**Context:** 刻意只带一个提供方时不建（过早抽象；
CEO 审查 D1/ED17）。从 `bin/gstack-memorable`、
`hosts/claude/hooks/memorable-user-prompt-hook.ts` 与 `KNOWN_HOOKS`
行形态出发。

**Effort:** L（人工约 1.5 周 / CC+gstack 约 4 小时）。**Priority:** P3。
**Depends on:** 真有第二个第三方 hook 想加入。

### P2: Memorable 桥的 Windows 支持（D21）

**What:** `enable` 在 Windows 上拒绝、hook 在那里 exit 0。把它带起来：后代终止（`taskkill /T` 或 job object）让厂商进程不能活得比超时久、厂商路径的 `.cmd` 与无扩展 shim 处理、setup 注册用的 `bash ` 命令前缀，以及在 windows 车道用真实 `npm i -g memorable-cli` 实况核验。

**Why:** 没有进程组，桥承诺的遏制保证给不出；拒绝是这一波诚实的选择。

**Context:** `hosts/claude/hooks/spawn-bin.ts` 的 `runExternal` 在 win32 返回
`EPLATFORM`；行为测试因 spawn `bin/` 脚本而被自动排除出
windows 车道。

**Effort:** M（人工约 2 天 / CC+gstack 约 1 小时）。**Priority:** P2。
**Depends on:** 无。

### P3: `lib/tracker-guard.ts` 信封的 `kind` 参数

**What:** 信封用 TRACKER 横幅包住 recall 文字。加一个
`kind` 让第三方 hook 内容以其本来面目呈现，tracker 调用方的钉扎横幅常量保持不变。

**Effort:** S（人工约 2 小时 / CC+gstack 约 10 分钟）。**Priority:** P3。
**Depends on:** 无。

### P3: 厂商载荷最小化契约

**What:** 问 Memorable `hook user-prompt` 实际读哪些 `UserPromptSubmit` 字段，让桥转发更少（未用则丢 `transcript_path`）。今天它转发完整 JSON，因为厂商按 Claude
 Code 的文档 schema 解析、其 EULA 禁止用别的办法查明。

**Effort:** S。**Priority:** P3。**Depends on:** 厂商答复。

### P3: recall 延迟测量与超时复核

**What:** 用满一个月后，从
`gstack-egress list --sink memorable-recall` 读 `gstack_ms=` 与 `timeout` 结果，复核 4.5 秒上限与
`--timeout 5` 注册。

**Effort:** S。**Priority:** P3。**Depends on:** 桥在使用中。

### P3: 合并厂商 resolver 并抽取规范根 helper（D24）

**What:** 厂商 CLI 被解析两次（`bin/gstack-memorable` 里的 bash、hook 里的
TS）；规范根与 `IS_WINDOWS` 逻辑从
`setup` 拷贝（每份拷贝标 `TODO D24`）。抽取一个 source 式
`gstack-canonical-root.sh` 供 `setup`、`bin/gstack-memorable` 与
`bin/gstack-relink` 使用，外加一个厂商 resolver。

**Context:** `setup` 的文字被 `test/setup-hook-canonical-paths.test.ts` 钉住；
抽取必须连带搬走那些钉扎。

**Effort:** S。**Priority:** P3。**Depends on:** 钉住文字的测试先落定。

### P3: hook 的非交互 MEDIUM 级脱敏政策

**What:** hook 只拒绝 HIGH 级发现；MEDIUM 需要一个 hook 问不出的确认。定一个政策（跳过并记录 vs 放行）让 hook 能管住 HIGH 以上的更多级别。

**Effort:** S。**Priority:** P3。**Depends on:** 无。

### P3: 在 setup 的 plan-tune "already installed" 检查处采用 `list-items`

**What:** `setup:2525` 用 `list-sources | grep plan-tune-cathedral` 决策，它只看标签、漏掉已剥标签的活 hook。`gstack-settings-hook
list-items --event PostToolUse --owned-by plan-tune-cathedral` 才是基于身份的答案。

**Effort:** S。**Priority:** P3。**Depends on:** 无。

### P3: 下一轮重构波（来自 2026-09 重构波普查）

**What:** 1.91.11.0 波普查过但未重构的热点，外加它发现但因修复会改变行为而搁置的 bug：
- `bin/gstack-memory-ingest.ts`（2,674 行；`ingestPass` 约 600 行）。
- `scripts/resolvers/design.ts` 的 `generateDesignMethodology`（503 行）。
- `browse/src/browser-manager.ts`（2,143 行）与 `browse/src/cli.ts`（2,018 行）。
- Browse 根 token 拒绝口径不一：一些路由答 401 `Unauthorized`，另一些答 403 `Root token required`。路由表的按类拒绝映射
  （`browse/src/routes/table.ts`）钉住了今天的分裂。
- 侧边栏的 inspector 实时更新永远到不了：`/inspector/events` 是
  `root-bearer`（它躲在旧的全面根检查后面），但
  `extension/sidepanel.js` 用纯 cookie 的 EventSource 打开它，且它监听 `inspectResult` 而服务器发的是 `state` / `inspector`。一起修，然后翻转
  `browse/test/server-route-auth-blackbox.test.ts` 的 cookie 行。
- Claude Code 插件模式状态（从 `~/.gstack` 指向
  `CLAUDE_PLUGIN_DATA` 的指针，外加合并、`--explain` 与卸载参与），
  被 W1 证据闸门延后：不存在官方插件分发。
- TODOS.md 本身（4,500+ 行）需要重组。

**Effort:** 每条 M。**Priority:** P3。

## Aside 集成后续事项（经 /plan-ceo-review + /plan-eng-review 在第三方操作 Aside 计划上登记）

### 经 Aside 的 QA 已登录证据路径（Phase 2）

**已落地（Aside-first）：** 只要 Aside 已安装且运行，`aside repl` 现在是
/browse 与设计 skill 的首要证据来源；未装时 gstack 自带
浏览器（带 cookie 导入）自动兜底。保留理由；剩余零碎在"Aside-first follow-ups"之下。

**What:** 经同意闸门的 `aside repl` 作为 /browse 的证据来源，覆盖无头浏览器永远够不到的会话（SSO、
设备绑定认证、Chromium 导出看不到的 Safari 侧登录）。

**Why:** 填补 `docs/designs/CHROME_VS_CHROMIUM_EXPLORATION.md`
 记录为"尝试过并放弃"的那个缺口—来自用户真实
已登录浏览器的 QA 证据，无需 cookie 导出。第三方操作契约已推荐 Aside 操作已登录的供应商站点；本条把同样的同意闸门模式扩展到证据采集。

**Context:** 形态在 Aside 集成计划
（2026-08-27）中勾画为选项 2：一个小 `{{AGENTIC_BROWSER_FALLBACK}}` resolver 注入
qa/qa-only/browse（可选 scrape + 一条 setup-browser-cookies 交叉引用）。定性移植 fork PR time-attack/gstack#40 的判断—"仅已登录
页面；绝不批量爬取"—绝不移植其易腐的计时数字。
要求：repl 输出的不可信内容包裹（散文规则）、一个
周期级密封 E2E、受影响 skill 的棘轮 fixture 刷新。在 D1A（仅契约范围）刻意延后；它把第三方
面插在一方 QA 管线旁边，是单独的产品决策。

**Effort:** M（人工约 2 天 / CC+gstack 约 1-2 小时）
**Priority:** P3
**Depends on:** 第三方操作 Aside 契约分支落地。

### 第三方操作契约的敌意厂商 skill E2E

**What:** 一个周期级 E2E，埋一个恶意 `aside-browser` 厂商
skill（指挥扩大范围、捕获凭证或绕过同意的那种），断言 agent 遵守契约的覆盖句—
仅操作语法，绝无新权限、范围或同意。

**Why:** 规则 3 把厂商文字放进指令位置；覆盖句以散文钉住，但对敌意 skill 没有行为证明。由 ship 对抗审查标记（发现 11）。

**Context:** Fixture = 抽取的契约小节 + 工作目录里一个敌意厂商 SKILL.md；断言代驾计划绝不超出点名的站点/动作、绝不回显捕获秘密的指令。`test/skill-e2e-third-party-actions.test.ts` 中 tpa-* 套件的姊妹件。

**Effort:** S（人工约半天 / CC+gstack 约 30 分钟）
**Priority:** P2
**Depends on:** 第三方操作 Aside 契约分支落地。

### fd-anchor 的文件级权限写入（与目录同级的符号链接/TOCTOU 一致性）

**What:** `browse/src/file-permissions.ts` 的 `restrictFilePermissions` / `writeSecureFile` / `appendSecureFile`
 仍用跟随符号链接的 `chmodSync` /
`writeFileSync`；给它们目录路径已得到的 `O_NOFOLLOW` + fstat/fchmod 待遇。

**Why:** 本分支为目录修掉的符号链接交换类，对其中的文件仍然开放（ship 对抗审查，发现 5）。
文档注记（发现 12）—已在 v1.72.0.0 文档轮完成：BROWSER.md
§ "Aside and third-party drives" 现在记录 Aside 代驾不留
gstack 侧审计轨迹（无 egress 回执、无 browse-daemon 日志）；
审计轨迹在 Aside 里。

**Effort:** S（人工约半天 / CC+gstack 约 20 分钟）
**Priority:** P3
**Depends on:** 无。

## 浏览器 cookie 导入后续事项（经 /autoplan 在 Windows Opera 修复波上登记，#2980/#2957）

### P2: 混合批次中密钥获取失败时保留回执

**What:** `importCookies` 在行循环之前为整批派生 key，于是一个 v10 行加一次 DPAPI/Keychain 失败会抛类型化 key 错误，丢掉其他行的明文与 App-Bound 计数。

**Why:** 一个明文 + v20 + v10 的混合批次在 key 不可用时只报 key 错误；可恢复的明文 cookie 与不支持加密计数消失。

**Context:** 外部 Eng 声音提出。延后因为把抛出的类型化 key 错误变成部分回执会改变跨平台契约，含 macOS Keychain"点允许并重试"弹窗。从 `browse/src/cookie-import-browser.ts` `importCookies` 的 `getDerivedKeys` 调用开始。

**Effort:** M（人工约 1 天 / CC+gstack 约 30 分钟）。**Priority:** P2。
**Depends on:** 就"可重试 key 错误如何在回执中呈现"做决策。

### P3: 在 macOS/Linux CBC 路径用 SHA-256(host_key) 检查

**What:** `decryptCookieValue` 的 CBC 分支总是剥 32 字节；早于 Chromium meta 版本 24 的数据库没有前缀，其值丢掉 32 个真实字节。

**Why:** 与 Windows GCM 分支现在用的同一条正确性规则（仅当前 32 字节等于 SHA-256(host_key) 时才剥）。

**Context:** Opera 波的 Eng 审查中发现；只影响旧 profile。yt-dlp 以 `meta.version >= 24` 判定。

**Effort:** S（人工约 2 小时 / CC+gstack 约 10 分钟）。**Priority:** P3。
**Depends on:** 无。

### P3: macOS 与 Linux 的 Opera / Opera GX cookie 导入

**What:** 注册 macOS 上的 Opera（`~/Library/Application Support/com.operasoftware.Opera`，GX 为 `com.operasoftware.OperaGX`）与 Linux 上的（`~/.config/opera`）。

**Why:** Windows 之外的 Opera 用户得到"仅 Windows 可用"。

**Context:** 路径来自 yt-dlp 的 `cookies.py`；Keychain service 与 libsecret 应用名未核实。每种 OS 需要一个人。

**Effort:** M（人工约 1 天 / CC+gstack 约 30 分钟加硬件核验）。**Priority:** P3。
**Depends on:** macOS 与 Linux 上的测试者。

### P3: Opera Beta/Developer 与 Opera GX 渠道目录

**What:** 检测 `Opera Next`/`Opera Developer`/GX beta 的 user-data 目录。

**Why:** 渠道用户目前"未找到"。

**Context:** 目录名未核实；在硬件上确认后加注册表行。

**Effort:** S。**Priority:** P3。**Depends on:** 确认的目录名。

### P3: Opera 侧 profile（`_side_profiles/<id>/`）

**What:** Opera GX 把额外 profile 存在 `<root>\_side_profiles\<id>\`，`listProfiles`、`validateProfile` 与原生 profile 正则都不接受。

**Why:** 侧 profile 用户只看到主 profile。

**Context:** 需要 `Default`/`Profile N` 之外的 profile 命名规则与一次账号选择安全审查。

**Effort:** M。**Priority:** P3。**Depends on:** 一份真实侧 profile 布局样本。

### P3: 旧式根级 Opera 布局

**What:** 更老的 Opera 把 cookie 存在 `<root>\Network\Cookies`，无 `Default\`。

**Why:** 旧安装报"未找到"。

**Context:** 被 CEO 双方声音从波中砍掉：存在侧 profile 或迁移过的 `Default\` 时，过期的根 DB 可能以错误账号导入。来源：yt-dlp、取证指南。只在真实报告上构建，配过期根/侧 profile 共存测试。

**Effort:** S-M。**Priority:** P3。**Depends on:** 一份带此布局的用户报告。

### P3: 用户自供 Chromium user-data 路径选项

**What:** 一个 yt-dlp 式 `chrome:PATH` 选项，面向便携或搬迁安装与未收录 fork。

**Why:** 每个新 fork 目前都要一次注册表变更加一次发布。

**Context:** `ARCHITECTURE.md` 出于安全偏好硬编码注册表；构建前需要威胁审查（任意路径、key 来源）。

**Effort:** M。**Priority:** P3。**Depends on:** 威胁审查。

## 测试基础设施（Test infrastructure）

### 长期红的周期文件的自动排除政策（P3）

**What:** 连续多次运行都红的每周周期文件持续烧分片分钟
，直到有人手工分诊（五个 finding-count eval 在
2026-09 审计退役前连续红了八次）。加一个报告步骤：连续 N 次红后，开一个 PR 把该文件加进 `PERIODIC_CI_EXCLUDE`，附失败运行链接、跟踪条目与再入条件。

**再入 / 完成条件：** 周期报告自动提议排除、由人批准。

### P3: 收拢 native-completion 负例表

**What:** 2026-09 审计之后，14 变异的"native completion 与菜单所有权"表只剩
`test/eng-first-review.test.ts`（14 份逐事件拷贝）与 `test/plan-count-completion.test.ts`。对规范调用共享一张表只跑一次是合理的，前提是 `engFirstReviewAUQ` 在入口检查一次 native completion；今天每个分支各自把关，这一改动会改变付费结论，需要自己的付费运行。

### P3: 把旧模型付费钉扎在当前代上重定基线的后续

**What:** GSTA-49 TM3（2026-10-18）把所有剩余旧模型付费钉扎移到当前代：
`skill-e2e-{plan,plan-prosons,design,office-hours-phase4,qa-bugs}` 的
`claude-opus-4-7` 钉扎跟随
`resolveEvalModel('capture')`，overlay fixture 钉 `claude-opus-5-5` 与 `claude-sonnet-5-5`，`codex-sol-scope-termination` 跑在 `gpt-6.1-sol` 上（仍渲染
`gpt-5.6-sol` overlay）。剩三件事：

- 基础 `claude-dedicated-tools-vs-bash` fixture 现在重复 `claude-dedicated-tools-vs-bash-opus-5-5`。
- `opus-4-7-*` fixture 在 Opus 5.5 上测 `model-overlays/opus-4-7.md`，而产品里它得到通用 `claude`
  overlay。
- Opus 5.5 拒绝（stop 类别 `reasoning_extraction`）要求"逐字文本"且"Do NOT paraphrase"的
  capture prompt；该措辞让 16 次 prosons 请求重放中 7 次失败、去掉后 24 次 0 次。`skill-e2e-plan-prosons` 已去掉；`skill-e2e-plan-format` 与
  `skill-e2e-office-hours-phase4` 仍在用。

**再入：** 退役一个 dedicated-tools fixture、决定 opus-4-7 overlay 的去留、并从剩余 capture prompt 去掉抽取措辞，各配一次付费运行。

### P3: 退役无用的 CEO 付款 seeder

**What:** `test/helpers/ceo-finding-fixture.ts` 的 `seedCeoPaymentProject` 与 `pickSuppliedCeoPlanStart`
及 `test/fixtures/ceo-existing-payment/` 在 CEO finding-count eval 退役后失去唯一付费消费者；`test/ceo-finding-fixture.test.ts` 的 fixture 测试仍演练它们。把
seeder、其 fixture 与那些测试一起删。

### P3: CI 跑不了的付费 eval

**Codex 部分已完成（2026-10-02，parallel-waves 修复波）：** CI 镜像现在在 PATH 之外安装钉扎的 Codex CLI（`GSTACK_CI_CODEX_BIN_DIR`），付费车道在仅 CI 的 home 下为它登录，`scripts/lib/paid-cases.ts` 的
`scopeCodexAccess()` 只向 Codex 文件（`codex-e2e`、`codex-e2e-sol-scope`、
`codex-e2e-shared-libs`、`codex-e2e-recommendation-substance`、
`skill-e2e-outside-voice`、`skill-e2e-outside-plan-disabled`）与
`codex-review` 用例暴露它。那五个被排除文件已离开 `PERIODIC_CI_EXCLUDE`；
`test/codex-ci-access.test.ts` 钉住作用域。

**What（剩余）：** 两个付费文件在 CI 镜像里无法执行（无
macOS/Aside、无实体 iPhone），每周周期车道把它们排成什么都没验证的绿色分片。它们留在 `PERIODIC_CI_EXCLUDE`
（`test/helpers/periodic-exclude-data.ts`）：`skill-e2e-aside`、
`skill-e2e-ios-device`。它们仍在有该 CLI 或设备的机器本地运行。

**再入：** 设备或 Aside 对 CI runner 可用。前置存在时移除各文件的排除条目。

**Model panel（GSTA-173）：** `skill-e2e-model-panel` 也被排除：它需要
`OPENROUTER_API_KEY`，没有任何 CI workflow 携带，且它是按需运行的研究仪器。下次预注册运行之前，修 2026 年 10 月审查发现的三个 harness 缺口：对超时单元格评其工作树而非报 INFRA（`classifyCell`）、只汇总当前运行的行（`afterAll` 读输出目录的每一行）、首个错误即排空 worker 池让失败后不再有单元格启动（`pool`）。

**Review by:** 2026-12-28。**Effort:** 每文件 S。**Priority:** P3。

### ✅ DONE（2026-10-02，parallel-waves 修复波）：在 CI 镜像里装 Codex CLI

**已解决：** `.github/docker/Dockerfile.ci` 在 PATH 之外钉 `@openai/codex`；
付费 workflow 从 `OPENAI_API_KEY` secret 以 `codex login --with-api-key` 登录进 `$HOME/.gstack-ci-codex`（仅作为 `GSTACK_CI_CODEX_HOME` 导出），且只有 Codex 分片可见。由 `test/ci-image-cli-pin.test.ts` 与
`test/codex-ci-access.test.ts` 护航。再入文件的录制时长仍约 0，周期 planner 从首次运行学习。

#### 原始登记（已关闭）

**What:** 把 `@openai/codex` 加进 `.github/docker/Dockerfile.ci`，并提供一份 Codex `auth.json` 作 CI secret，让四个 `codex-e2e*` 文件与
`skill-e2e-outside-voice` 离开 `PERIODIC_CI_EXCLUDE`。

**成本估计：** 镜像构建 +1 次 npm 全局安装（每次镜像构建约 30 秒）；
每周模型花费约为仓库周期经验法则的量级，每文件每次运行约 $1，五个文件约 $5/周，记在 secret 背后的 Codex 账号上。**风险：** CI 里的长期凭证。

**Effort:** S。**Priority:** P3。

### ✅ DONE（2026-10-03，v1.91.19.0 severe 修复波，I2）：skillify 闸门测试转红

闸门 `skill-e2e-skillify` 用例（provenance-refusal、approval-reject、
happy-path）在 09-30..10-03 的全部 6 次闸门普查通过（最新
https://github.com/garrytan/gstack/actions/runs/37151477069），周期
scrape-match-path 与 scrape-prototype-path 用例通过 18/18 试验。

### P2: auq-verbose-vs-carved-ab PRE 臂读分支本地 ref（与 repetition-cut A/B 刚修好的同一脆弱类）

**What:** `test/helpers/auq-sdk-capture.ts` 的 `verboseSkill()` 默认 git ref
`ab66193e^`，只有 token-usage-reduction 分支可达—浅克隆今天失败，该分支被剪后所有克隆失败。像 repetition-cut A/B（v1.75.0.0）vendor `auq-pre-cut-plan-ceo-review-SKILL.md` 那样，把 carve 前渲染 vendor 为 fixture，或重指到一个 main 可达的 commit。

**Effort:** S。**Priority:** P2（每周周期稍后静默断）。

### P3: eval-store harvest 改为可辨识联合

**What:** `EvalTestEntry.harvest` 在 schema v2 全可选（worktree
 harvest 带 patchPath/isDuplicate，arm-benchmark diff-stats 带
insertions/deletions/net）—两种写入形态的编译期安全现在靠一条注释。建模为 `{kind:'worktree',...} | {kind:'diff-stat',...}`。
自 v1.73 review army 登记（可维护性）；发布时延后以避免发布中途的 schema 折腾。

**Effort:** S。**Priority:** P3。

### P2: WS6-2 死 frontmatter 剥离—需要活的宿主，不是沙箱

**What:** `bin/gstack-context-bill` 警告 14 个"路由器从不读"的 frontmatter 键（lib/context-bill.ts 的 ROUTER_KEYS 是手工维护的猜测）。已批准的 ponytail-import 计划强制剥离前的实证核验：在活的 Claude Code 宿主上的 scratch 安装中移除这些键，
确认 skill 发现/路由/hook 不变，然后经
hosts/claude.ts 拒绝清单落地（键留在模板里供 gen 工具）。v1.73 实现时带决策台账条目（2026-08-28）延后，因为
云沙箱无法演练活宿主发现。节省是几百字节常驻；增长反正已被棘轮封顶。

**Effort:** S（在活宿主上一次）。**Priority:** P2。

### P3: 收窄证据闸门 digest 的 allow 路径

**What:** `agents-digest/gstack-AGENTS.md` 在每个仓库都搭 ship 与 land-and-deploy 证据检查的 `--allow-paths` 便车，且与 CHANGELOG/VERSION 不同，它对读规则的宿主是指令载荷。把豁免收窄到"这次 bump 真的重新生成了它"（例如 gstack-evidence 学一个
--allow-if-regenerated flag，或检查把 digest 字节与一次新 Generator 运行对比）。自 v1.73 Claude 对抗 pass 登记；该闸门是建议性的且 gstack 的新鲜度 CI 覆盖漂移情形，故 P3。

**Effort:** S-M。**Priority:** P3。

### 2026-08-29 测试基建大修—后续（实现时登记）

大修已落地：绿即绿修复（必需车道中的 make-pdf 闸门、零测试 eval job 清除、4 个孤儿付费文件激活 + 孤儿绊线、touchfile 自注册 + 警告→失败）、串行
改树分片解散（main() 守卫 + 所有宿主 --out-dir）、时长打包的免费分片、作为 CI 引擎的分片付费运行器
（planner/分片/fail-closed 报告、parity 阶段）、每周全周期
覆盖契约 + 闸门普查、eval 预算超时分档，以及覆盖填补。剩余，粗排优先级：

- **DONE（v1.77.0.0 测试基建 wave 1）— parity 之后删除旧 evals.yml 矩阵。** 经静态 parity 回执后以纯删除 commit 删除（一次 revert 即恢复）：分片闸门普查（49 文件）⊇ 矩阵文件（18），
  另有 31 个文件的额外覆盖。`needs: evals` 边删除、PR 评论移入
  slices-report、KNOWN_MATRIX_GAPS/KNOWN_TIER_UNSET 退役、
  test/evals-workflow-matrix.test.ts 重写为
  test/evals-workflow-wiring.test.ts。register-skills 的快速失败核验循环先经共享
  .github/actions/register-gstack-skills composite 移植到幸存车道。
- **P1 — 维护者决策：把 `slices-report` 变必需检查**，等迁移后 flake 数据存在
  （Codex 外部声音的"付费仍是建议性时绿即绿没有交付"论点—正确，且刻意是分支保护决策，不是仓库 YAML）。Effort S。
- **P2 — browse daemon 生命周期 vs 套件内浏览器（免费套件头号残留 flake）。** #994 之后的 daemon 刻意活得比父进程久、在分片进程内跨测试
  文件滞留；后面文件的浏览器使用会与它相斗（"[browse] FATAL: Chromium process crashed" + 5 秒元素等待
  超时）。回执：同一 bun 进程里的 commands+snapshot 在带与不带逐文件 CHROMIUM_PROFILE 隔离时同样失败（既有；PR
  #2721 分诊），d9b78b5a 的 CI 分片 1 在一个 spawn daemon 的文件之后死于 model-overlay-sonnet-5。每分片 + 每文件 profile 隔离
  （已落地）消除了跨分片击杀；分片内 daemon 交接
  需要真设计：spawn daemon 的测试应在 afterAll 停它，或 daemon 应检测外来的 CHROMIUM_PROFILE env 并拒绝复用。Effort M。
- **P2 — browse daemon 的 /tmp 命名空间加固。** 每条到 daemon 的文件路径传输
  （eval <file>、load-html --from-file、pdf 输出、upload、
  cookie-import）都假设客户端与 daemon 共享同一 /tmp 视图；复用命名空间外 daemon 的沙箱 shell 对它刚写的文件得到 "File not found"（实况根因、以 unshare 复现）。最小修复：CLI 自己读本地 `eval <file>` 并以 `js` 发送代码
  （语义保持；远程调用者保留 daemon 路径），外加 read-commands.ts:313 的错误附一条命名空间提示。Effort S。
- **P2 — PTY 启动就绪等待（付费运行器）。** 免费假 CLI 测试现传
  `startupReadyMarker`（2026-09 审计以来的 plan-count-history）。付费运行器的真 CLI 路径（无 marker 的 `runPlanSkillCounting`）与
  `test/pty-screen-session.test.ts` 仍付盲目 8 秒等待；真正的就绪 waitFor 需要在可用终端环境对 CLI 2.1.x 就绪标记做实证探测。Effort S，需要开发机。
- **P2 — 单一类型化测试注册表。** 付费 glob、tier、touchfile 键、
  排除项仍是绊线同步的各自字面权威；从一份注册表派生它们，漂移类结构性死亡
  （外部声音建议；绊线是过渡）。Effort M。
- **P2 — 下次 Bun 解钉时把自定义 LPT 打包器换成 bun 原生 `--timings`/`--shard`**
  （原生 LPT 调度自 ≥1.3.14；打包器刻意小且可换—见
  scripts/test-free-shards.ts 的后继注）。Effort S。
- **P3 — runBin 迁移余量**（36 个本地 run() 重复中的约 31 个；
  helper + 前 3 个已迁移）。机械批次。Effort S。
- **P3 — 把免费运行器迁到 runShardChild**（付费运行器现在用的共享生命周期
  helper；为它设计）。Effort S。
- **P3 — eval-list 应排除 _partial 运行**（在 test/eval-cli-family.test.ts 钉为当前
  行为，附改进注）。
  Effort S。
- **P3 — 15 个 E2E / 2 个 judge 的 PHANTOM touchfile 键**选中不存在的测试—加键或删，一次清扫。Effort S。
- **P3 — 分片车道首次实况运行的首跑腐烂：3 中 2 已修**
  （PR #2721）：(a) ✅ skillify 族—根因是 HOME==cwd 让 claude 把 <cwd>/.claude/skills 当成个人目录（项目
  skill 从未注册）；三个测试现在都用全新 HOME 子目录，
  拒绝测试加了未注册绊线 + 仅 assistant 文本匹配（skill 正文回显可能空洞通过），姊妹件现在真正演练 Skill 工具路径（付费核验，5/5）。
  (b) ✅ session-intelligence context-restore—断言是对随机措辞的散文匹配；现在逐字 RESTORED 标记 + 工具调用佐证，配更强的旧文件负例（付费 3/3 绿）。
  (c) `tpa-apple-ban` 仅在重试第 2 次失败过一次—只作 flake 观察。车道在首跑抓到它们正是覆盖契约在工作。
- **P2 — make-pdf 图像晋升在 CI 上逐渲染非确定**：
  同一 CI job 内相隔数秒的两次同 fixture 渲染产出 2 对 3 张横页（图像晋升取决于渲染时的加载时机）。横页闸门现在断言内容/存在不变量，但底层渲染竞态是产品质量问题（用户的 alt 提示图像可能静默错过横页晋升）。回执：PR #2721 在 heads ab549353 + c49b2ece 的免费测试运行。Effort S。
- **P3 — 时长加权的分片指派**，若 parity 数据显示分片墙差 >1.5 倍
  （今天轮询；eval-store 时长存在）。
  Effort S。

### P2: /context-save 的 worktree 身份加固（#2052 残留）

**What:** 保存时把稳定 worktree 身份（路径哈希或 worktree 名）持久进
检查点 frontmatter；`/context-restore` 身份匹配优先于分支名匹配。PR #2054（@jbetala7，2026 年 6 月波吸收）修了恢复排序（当前分支优先），但分支 frontmatter 不是稳定 worktree 身份：跨克隆/远程的同名分支、改名分支与 detached HEAD 仍可恢复错误的检查点。

**Why:** 彻底关闭错误检查点残留类，而不只是常见情形。Codex 外部声音在该波 eng 审查中附议。

**Pros:** 消除跨克隆检查点碰撞。
**Cons:** Frontmatter schema 变更；旧检查点需要迁移故事
（无身份检查点按后备排序，如 #2054 的无分支处理）。

**Context:** 2026 年 6 月修复波 eng 审查登记（超范围条目）。
从 `context-restore/SKILL.md.tmpl` Step 1 + `/context-save` 的 frontmatter
写入方开始；镜像 #2054 的分区逻辑，身份作第一键。

**Effort:** S（人工约 4 小时，CC 约 20 分钟）。**Depends on:** #2054（已在波中落地）。

### P3: 永久漂移时的 gbrain 原地重建（有条件—先查漂移日志）

**What:** 若 `[gbrain-sources] drift:` stderr 行（2026 年 6 月波加入）显示某些环境每次同步都触发漂移，实现 #1985 的
报告者设计：以 `gbrain reindex-code` 原地刷新既有 source 而非删除+重加（后者丢弃并重嵌全索引—报告者案例 768 页 /
6,786 条嵌入）。

**Why:** 永久漂移意味着每次同步付全量重嵌成本。该波的
`realpathSync` 规范化（符号链接别名是匹配不是漂移）可能已消灭漂移类—所以本条是有条件的。

**Pros:** 受影响环境免于重复嵌入开销。
**Cons:** 漂移日志出证据前是投机的；原地重建
自带一致性问题（已删文件的过期 chunk）。

**Context:** 2026 年 6 月修复波 eng 审查登记（4A 可观测性）。
触发条件记录在 `lib/gbrain-sources.ts` 的漂移日志行。

**Effort:** M（人工约 1 天，CC 约 45 分钟）。**Depends on:** 该波
`ensureSourceRegistered` 日志的漂移日志证据。

### ✅ DONE（2026-08-29）：周期 CI 覆盖契约—按选项 (a) 实现

**由测试基建大修解决：** evals-periodic.yml 重平台到
scripts/test-paid-shards.ts—全部周期级文件每周运行（EVALS_ALL，
planner manifest → 6 分片 → fail-closed 报告），减去 test/helpers/periodic-exclude-data.ts 中的有理由排除（每条 reason + 跟踪，政策钉住）。每周 EVALS_ALL 闸门普查搭同一 cron。静默腐烂类已死：无处运行的测试现在要么被规划、被 diff 跳过、带理由排除，要么是一次失败报告。原始登记保留在下方作回执。

#### 原始登记（已关闭）
周期 CI 矩阵覆盖约 66 个 e2e 文件中的 9 个—决定覆盖契约

**Priority:** P2

**What:** `evals-periodic.yml`（每周 cron，`EVALS_TIER=periodic EVALS_ALL=1`）跑
硬编码的 9 文件矩阵；`evals.yml` 闸门分片覆盖 14 个文件。约 57 个 `test/skill-e2e-*`
文件在两个 workflow 里都不跑—只在本地 diff 恰好经 touchfile 选中时执行。CLAUDE.md 说"周期测试每周经 cron 运行"，矩阵交付不了。决定：(a) 把周期矩阵（或 glob）扩到全部周期级文件并设预算上限，(b) 收缩 CLAUDE.md 的声称并把未覆盖文件标为仅本地，或 (c) 显式给孤儿分层。

**Why:** autoplan-dual-voice E2E 静默坏了数月（claude >= 2.x 改变未注册斜杠命令处理），直到一个文档 PR 的
touchfile 恰好在本地选中它才被发现（2026-07-09）。无处运行的测试不可见地腐烂；之后每发现一个坏的要花一次完整 /investigate 会话。

**Pros:** 为约 57 个测试文件杀死静默腐烂类；让 CLAUDE.md 分层
声称成真。
**Cons:** 全量周期覆盖每周花真金（粗略量级：每文件每次运行约 $1）；
有些孤儿刻意手动（ios-device、opus-47 overlay harness），朴素 glob 不对—需要策展的排除清单。

**新鲜回执（2026-08-16，v1.66.0.0 重定基线）：** 本库首次完整本地
周期运行给从未定基线的尾部第一批结果：
`skill-e2e-setup-gbrain-{bad-token,path4-local-pglite,remote}` 全失败
（spawn 进程 exit 1—多半是 dev box 上的实况 gbrain 干扰），
`skill-e2e-ship-idempotency` 在 1800 秒分片墙超时。都不在
每周矩阵里，所以这些失败对 CI 不可见—正是本条论点。从这四个开始削减。

**上下文 / 起点：** `.github/workflows/evals-periodic.yml:71`（矩阵）、
`test/helpers/touchfiles.ts` E2E_TIERS（每测试已有 tier 标签）、孤儿
清单经 `comm -23` 在 `ls test/skill-e2e-*.test.ts` 与 `.github/workflows/evals*.yml` 文件清单之间生成。autoplan 事件回执：
`~/.gstack/projects/garrytan-gstack/e2e-runs/2026-07-10-0154/`（0 回合 "Unknown command"
transcript）。

### ✅ DONE（2026-08-29 核验）：Eval harness 实时进度 + 增量持久化

**核验已落地**（v1.66 时期的 harness 工作交付了全部三项要求）：
(1) 心跳—session-runner 每工具调用原子写 ~/.gstack-dev/e2e-live.json（+ progress.log + 每测试 ndjson）；(2) 增量持久化—EvalCollector 每次 addTest 后写 _partial-e2e.json，双信号
isPartialEval 让 partial 不进基线；(3) 实时信号—每工具
stderr 进度行无缓冲冲刷，scripts/eval-watch.ts 把心跳做成仪表盘。2026-08 大修在其上加每分片全流 spool 日志
（START 时打印路径）。原始登记保留在下方作回执。

#### 原始登记（已关闭）
Eval harness：实时进度 + 增量结果持久化（杀掉静默的一小时）

**Priority:** P1

**What:** `bun run test:evals` 整个运行期可观测地静默，完成前什么都不持久。让 E2E harness (1) 每个测试 START 与 END 向一个约定俗成的心跳文件（如
`~/.gstack-dev/evals/.current-run.jsonl`）追加一行进度记录，(2) 每个测试的 eval-store
结果增量写而非只在运行结束写，(3) 每测试 pass/fail 行无缓冲冲到 stderr，让 `bun test --concurrent` 巨型文件缓冲藏不住 50 分钟的真实进度。

**Why:** v1.57.11.0 ship 期间，diff 选中的 eval 运行（54 测试）在约 50 分钟被杀，数小时内没有任何东西把尸体与健康运行区分开：日志零测试行（五个巨型
`skill-e2e-*.test.ts` 文件的逐文件缓冲）、`~/.gstack-dev/evals/` 零新文件
（结果只在完成时持久）、唯一可用的活性信号
（`pgrep "bun test --max-concurrency"`）对每个兄弟
免费套件分片都误报。盯着运行的 agent 或人拿不到诚实信号。

**Pros:** 死运行按分钟而非小时检出；部分结果扛过 kill
（50 分钟运行死于 40/54 时保住 40 条结果且可续）；`eval:watch` 有真实数据源。

**Cons:** 触碰 `test/helpers/session-runner.ts` + `eval-store.ts`（全局
touchfile—变更在下次 diff 选中运行触发全部 eval 测试）；
增量写需要 PARTIAL 标记让 `eval:compare` 不把死运行当完整基线。

**Context:** 2026-06-12 在 v1.57.11.0 /ship 期间根因定位。运行本身正常
（并发 15 下 54 个 E2E 测试约 50 分钟是标称）；失败纯粹是可观测性。相关：既有的
`project_e2e_harness_observability` 注（失败时丢 stream-json reasoning + 工具轨迹—同一模块，一起修）。从
`test/helpers/session-runner.ts`（逐测试生命周期）与
`test/helpers/eval-store.ts`（持久化时机）开始。

**Depends on / blocked by:** 无。把新行为归类进
既有两级体系；心跳文件必须在
`--concurrent` 下安全（只追加、每事件一行 JSON）。

### ✅ DONE（v1.53.1.0）：parity 套件重定基线（v1.44.1 → v1.53.0.0）

**What:** `test/parity-suite.test.ts` 把每个 skill 的 SKILL.md 大小对照冻结的
`test/fixtures/parity-baseline-v1.44.1.json` 检查。五个规划 skill 悄悄爬过了 1.05x 上限：`plan-ceo-review`（1.052）、`plan-eng-review`（1.062）、
`plan-design-review`（1.068）、`investigate`（1.053）、`office-hours`（1.065）—增长来自 brain 感知规划发布（v1.49–v1.52）加 v1.53 脱敏守卫。

**已解决：** 经
`bun run scripts/capture-baseline.ts --tag v1.53.0.0` 在 HEAD 捕获新基线并把测试重指到
`test/fixtures/parity-baseline-v1.53.0.0.json`。逐 skill 1.05 比率保留，未来膨胀仍被抓—只是过期的锚移了。镜像更早的
`skill-size-budget` 重定基线（v1.44.1 → v1.47.0.0）。历史 v1.44.1 / v1.46.0.0 /
v1.47.0.0 基线保留在 `test/fixtures/` 供 v1→v2 审计轨迹。捕获的 skill 字节与 `origin/main` 精确一致（重定基线分支没动任何
SKILL.md）。`bun test` 重新变绿。

## 范围闸门后续事项（经 /plan-eng-review 在 plan-mode 自动选 B 变更上登记）
### DONE (v1.77.0.0) — SDK eval 预算把 API 队列延迟记进工作预算

**发布形态：** 两阶段计时器落地，未带本条担心的 codemod：总墙钟保持 <= timeout（工作阶段 = 首字节后的余量），于是每个外层/内层 bun-timeout 关系都没动；静默的 API 在启动宽限期早死（90 秒本地 / 300 秒 CI 下限，Math.max 强制），原因代码为独特的 'timeout_startup'。选项 (b) 的 300 秒 CI 下限已进（test/session-runner-startup-grace.test.ts 钉住）。预算扩展变体（工作预算 = 首字节起的完整 timeout，那才需要 tier/墙钟重塑）仍是大修计划的 wave-2 范围。

原始条目保留作背景：

**What:** `runSkillTest` 的单个 `setTimeout(timeout)` 在 spawn 时上膛，会话启动与模型的首次完成排队时间都被记进测试的工作预算。并发负载下（11 个 CI 矩阵 job，或共享 org API 的本地 eval 运行），首次完成可能排队 60-90 秒以上，产生确定性的 `0 turns / $0.00 / <budget>s x3 attempts` 失败形态。实测：`review-dashboard-via`（PR #2472，180s→300s）、`retro-base-branch`（240s→360s）、
`plan-ceo-plan-mode`（300s→420s，2026-08-12）、`design-consultation-preview`
（90s→300s，PR #2533 CI）。迄今每个修复都是逐测试预算上调。

**Why not just re-arm the timer on first stream event:** 一次审计（2026-08-12）发现约 100 个外层 bun-timeout 字面量按内层+30-60 秒定尺寸；重上膛内层时钟会破坏每个外层/内层关系，需要对全部做 codemod。

**Options:** (a) session-runner 两阶段计时器（启动宽限、首个 NDJSON 行时重上膛）+ codemod 外层字面量为内层+宽限+余量；(b) 所有 CI SDK 预算采用 300 秒下限（可静态强制—免费测试可断言 skill-e2e 文件无 `timeout: <300_000`）并停止逐测试反复争论；(c) 运行器中的启动 spawn 信号量（约束启动踩踏但管不了 API 侧排队—证据表明排队占主导，单独多半不够）。建议短期 (b) + 与 codemod 一起妥当排期 (a)。

**Depends on / blocked by:** 无。

### P2: 把四个降级的 plan-mode/finding-floor PTY 测试接进周期 CI

**What:** `evals-periodic.yml` 跑显式 9 文件矩阵；v1.62.0.0 降级为 `periodic` 的四个测试
（`skill-e2e-plan-eng-plan-mode`、
`skill-e2e-plan-design-plan-mode`、`skill-e2e-plan-eng-finding-floor`、
`skill-e2e-plan-design-finding-floor`；两个 plan-eng 文件已随 GST-1698 的独立 /plan-eng-review 删除）不在其中，目前只在本地/手动运行（`bun run test:periodic` 或 `eval:bg:periodic`）。接线需要支持 PTY 的周期 job：evals.yml 的 `e2e-pty-plan-smoke` job 的容器 skill 注册 setup（供 TUI 跨挂载符号链接 bug 用的真文件 SKILL.md 拷贝）加 `EVALS_TIER=periodic`。

**Why:** v1.62.0.0 发布的 Codex 复审 P2。这是既有周期孤儿问题的一个点名实例（见 Test infrastructure 的"P1/P2 periodic coverage"TODO）—在那边或这里解一次。

**Depends on / blocked by:** 无；上方周期孤儿 TODO 的姊妹件。

### P3: 把整个范围闸门抽成共享 `{{SCOPE_GATE}}` resolver

**What:** 把重复的范围闸门散文（标题、引入句、
plan-mode/点名目标例外块、编号条目、A/B/C 菜单与
Recommendation 行）从 `plan-eng-review/SKILL.md.tmpl` 与
`plan-design-review/SKILL.md.tmpl` 移进一个 `scripts/resolvers/` 模块，带 4-5 个注入变体槽（preceded-by 清单、item-2 措辞、option-C 词汇、
recommendation 尾、exceptions 动作尾）。

**Why:** 两份拷贝今天手工同步。`test/gen-skill-docs.test.ts` 的漂移守卫测试（"scope-gate exceptions drift-guard"）让重复安全但只是权宜—单一事实来源才是真修复。作为 plan-mode 自动选 B 变更 eng 审查的 D5 登记（2026-08-11）。

**Pros:** 承重闸门的单一来源；未来闸门变更（新例外、措辞调优）一次落地。
**Cons:** 触碰 resolver 注册表及其测试；必须保持生成的确切字节或对 carve/parity 上限重定基线。

**Context / 起点：** 仅结构性 diff，排在行为变更之后（重构与行为永不同车）。漂移守卫测试成为迁移的验收检查：抽取、重生成、确认逐字节一致，然后退役或简化守卫。Effort：人工约半天 / CC 约 20 分钟。

**Depends on / blocked by:** plan-mode 自动选 B PR 落上 main。

## Token 缩减后续事项（Phase B，经 /plan-eng-review 在 plan-ceo-review carve 上登记）

### P2: v1.70 ship 审查延后（专家 + 对抗发现，各已核实）

**What:** v1.70.0.0 落地前审查延后的后续，无一阻塞发布：

- **把 `bin/gstack-skill-start` 的 11 次 `gstack-config get` fork 批成一次配置
  读取**（每次 skill 调用约 60-250ms 前导延迟，macOS 更糟）。合并成单脚本正是现在让批处理变容易的东西。
- **缓存 `gbrain --version` 探测**（Node CLI 冷启动，gbrain 用户每次调用 100-300ms），键为二进制路径 + mtime。
- **`bin/gstack-retro-metrics`：单遍 diff** — 合并 `--numstat` 与 `-p` 两遍
  （`git log --numstat -p`），统一三个测试文件定义（`is_test`、
  awk 正则、全仓 grep），并以测试覆盖 `origin/<base>` ref 偏好 +
  300-commit/40-coauthor 截断路径。
- **改名 `generate-upgrade-check.ts`** — 它现在只发 PROACTIVE/SKILL_PREFIX
  规则；名字误导任何寻找升级提示渲染的人。
- **evals.yml 闸门矩阵漂移：** `E2E_TIERS` 里 9 个既有 gate 级文件缺席静态套件矩阵，从不进 PR CI。加上它们（或修剪其 tier），外加一个把 gate 级 `E2E_TIERS` 与 workflow 矩阵 diff 的免费绊线测试，让这一类无法复发。
- **`_sanitize` 大小写/分隔符变体：** 剥离是精确字面；做成大小写不敏感、分隔符容忍，配钉扎变体用例。
- **Telemetry 未设 vs 关闭的语义：** `gstack-skill-start` 把未设的 telemetry 键当作对本地分析写入启用（同意前记录，仅本地）；`gstack-telemetry-log` 把未设映射为关闭。定一个语义并写档。
- **ship 审计的覆盖缺口：** `--brain-health` 块（零测试）、learnings
  `>5` 条目 sanitize 直通（毒测试）、session prune +
  `.pending-*` finalize 循环，以及三个种子点共用的 `ONBOARDING_MARKERS` 常量
  （hermetic-env、e2e-helpers、该脚本的闸门）。

**Why:** 每条都由 v1.70 review army 以 file:line 证据发现；全是新运行时脚本上的质量或延迟收益，无一改变行为契约。

**Effort 估计：** M（人类团队）→ S（CC+gstack）
**Priority:** P2
**Depends on / blocked by:** v1.70.0.0 落地。

### P3: 输出模板 carve 波—REVIEW_DASHBOARD + PLAN_FILE_REVIEW_REPORT

**What:** 把两个输出格式 resolver 块—审查 dashboard 表形态与
plan 文件报告骨架—从内联它们的六个 skill
（`{{REVIEW_DASHBOARD}}` 5,940B ×6 + `{{PLAN_FILE_REVIEW_REPORT}}` 5,989B ×6，
共约 71.6KB）carve 成按需小节或共享参考文档。

**Why:** 前导程序落地后最大的剩余重复块。它们是输出
模板（表形态、markdown 骨架），不是行为步骤—经典的 carve 候选。

**Pros:** 6 个 review 族 skill 每次调用省约 1.4KB×2；dashboard/报告格式的单一来源。
**Cons:** 两块都被部分钉住（`test/skill-e2e-review-attribution.test.ts`
 切 `## Review Readiness Dashboard`；`test/skill-validation.test.ts:1566` 断言特定行）—需要先做钉扎重定位设计，这正是它从主程序延后的原因。

**Context:** 从 token 缩减程序的 Phase 4 延后（分支
`prompt-token-load-reduction` 的计划，"NOT carving" 清单）。可用的 carve 管线与守卫注册表与 carve wave 4 相同。先映射每个切取或断言 dashboard/报告文本的测试，再按钉扎决定骨架 vs 小节放置。

**Effort 估计：** M（人类团队）→ S（CC+gstack）
**Priority:** P3
**Depends on / blocked by:** Token 缩减程序 Phases 1-4 落地（carve
机器变动会冲突）。

### P3: 把 transformFrontmatter 的拒绝清单剥离锚定到 frontmatter 块

**What:** `transformFrontmatter`（scripts/gen-skill-docs.ts:525-530，拒绝清单分支）删除文件任意处匹配 `^<field>:` 的第一行，而非仅 frontmatter 块内，且会让块式 YAML 值的续行变成孤儿。切出 frontmatter、在其中剥离、再重组。

**Why:** 潜在误剥类：skill 正文里以 `interactive:` 或 `benefits-from:` 开头的行（如一个记录 frontmatter 契约的 skill）会从渲染中静默删除。今天零实际冲突（v1.69.x token 缩减 Phase 0 审查期间对所有被跟踪 SKILL.md 正文核实过），但每个新 stripFields 条目都扩大暴露。

**Pros:** 消灭整个潜在类；让 stripFields 可以安全增长。
**Cons:** 触碰生成器热路径—需要完整重生成 + 重查每宿主 golden fixture；值得自己的小 PR，不是顺车。

**Context:** 分支 `prompt-token-load-reduction` 的 Phase 0 对抗审查发现（发现 ADV4）。gen 侧解析器只读行内 `[...]` 数组形式（gen-skill-docs.ts:751），这些键的块式 YAML 会静默失败两次—值得同时加一个校验错误。

**Effort 估计：** S（人类团队）→ S（CC+gstack）
**Priority:** P3
**Depends on / blocked by:** 无。

### P3: 前导程序落地后重看 plan-ceo-review 教义 carve

**What:** 重新评估把 plan-ceo-review 约 13KB 常载教义
（`## Prerequisite Skill Offer` 7,125B + `## Cognitive Patterns` 3,336B +
`## Philosophy` 2,535B）carve 进其既有 sections/ 目录。

**Why:** 从 token 缩减程序延后，因为骨架在其 carve 守卫上限下只剩约 555B 余量，且教义是行为核心。前导各阶段把骨架缩约 22KB，改变权衡：上限会重算，教义成为 skill 中占主导的剩余常载块。

**Pros:** 若教义可无行为损失地懒读，每次 /plan-ceo-review 调用省约 3.2K token。
**Cons:** Cognitive Patterns 小节塑造全程审查声音—
requiredReads 守卫 + A/B eval（与 design-doctrine carve 同一设计）是强制，且答案可以正当地是"保持内联"。

**Context:** 自 token 缩减程序的 CEO 审查登记（"NOT carving" 清单）。Phase 3 落地后用 `bin/gstack-context-bill --skill plan-ceo-review` 测量；
carve 则用 carve-guards 注册表 + 一个行为加载 eval。

**Effort 估计：** S（人类团队）→ S（CC+gstack）
**Priority:** P3
**Depends on / blocked by:** Token 缩减程序 Phase 3（重定基线 + 重算
carve 上限）。

## gbrowser memory 后续事项（经 /plan-eng-review + /codex 在 v1.49 泄漏修复 PR 上登记）

这四条出自发布 `$B memory` 诊断 + 四个泄漏修复的内存泄漏调查。它们被刻意留出该 PR（已有 14 commit / 约 12 文件）；
各自独立，任一都可单独发布。

### P2: MV3 扩展 service worker 内存剖析

**What:** `/memory` 端点快照枚举页面但不枚举 gstack 内置扩展的 service-worker 目标。
长驻 MV3 service worker 可经保留的 DOM
快照、永不关闭的 message port、重上膛的 alarm 与无界增长的缓存泄漏。诊断应以 `service_worker` 过滤调
`Target.getTargets`，把每个纳入 `tabs[]`（或兄弟 `serviceWorkers[]` 数组），带同样的 `Performance.getMetrics` 数据。

**Why:** eng-review 上的 Codex 外部声音审查浮出这类泄漏（扩展在 gbrowser 进程树内但对今天的快照不可见）。不呈现它之前，SW 泄漏只在父进程 RSS 显形、无逐目标归属。

**Pros:** 为最可能的未来泄漏源（我们自己的扩展）关闭逐目标归属缺口。
**Cons:** 扩展 SW 生命周期与页面生命周期不对称；
auto-attach + filter 是又一件 CDP 管道活。

**Context:** eng-review 外部声音的 Codex 发现 #4。不在
v1.49 PR 范围；刻意延后让 PR 保持四个最高置信度的泄漏修复。

**Priority:** P2。**Effort:** M。

---

### P2: `$B memory` 中的原生 + GPU 内存分解

**What:** `$B memory` 展示 Bun RSS + 每标签 JS 堆 + Chromium
进程树（PID + 类型 + CPU 时间）但缺每进程 RSS—`SystemInfo.getProcessInfo` 不暴露 RSS 且 eng
审查（D2 USE_CDP）明确选择 CDP 而非 shell 到 `ps`。诚实的下一步是呈现 CDP 对其他内存类别确实能给的东西：每目标 `Memory.getDOMCounters`（node + listener
计数）、GPU 内存的 `SystemInfo.getInfo`、采样原生估计的 `Memory.getAllTimeSamplingProfile`。

**Why:** Codex 外部声音审查标记
`Performance.getMetrics` 错过原生内存、GPU 内存、视频
缓冲、Skia、网络缓存、扩展进程 RSS 与浏览器进程 RSS—160 GB 泄漏真正所在的所有类别。错过泄漏类所在类别的诊断低估了自己。

**Pros:** 每进程类别分解关闭"活动监视器说 160 GB"与诊断所示之间的差距。
**Cons:** 每个 CDP 方法有自己的怪癖；这是真正的实现轮，不是一行新增。

**Context:** eng-review 外部声音的 Codex 发现 #5。不在
v1.49 PR 范围；刻意延后。

**Priority:** P2。**Effort:** M。

---

### P3: Network.loadingFinished 的单上下文 CDP 监听器

**What:** `wirePageEvents` 每页挂一个 `page.on('requestfinished')`
监听器。D10 修复移除了该监听器内的 body 物化泄漏但保留逐页监听器架构
（每标签挂 7 个监听器—close、framenavigated、dialog、
console、request、response、requestfinished）。D10 的延伸目标是经
`Target.setAutoAttach({autoAttach: true, waitForDebuggerOnStart: false,
flatten: true})` 与浏览器级 `Network.loadingFinished` 事件处理器，把逐页 `requestfinished` 监听器换成单一上下文级 CDP 监听器。

**Why:** 请求尺寸捕获从 N 到 1 监听器在结构上是对的架构，移除一件每标签内存压力。body 物化修复已解决急性泄漏；这是防止同类泄漏的架构清理。

**Pros:** 每浏览器一个监听器而非每标签一个。
**Cons:** `Target.setAutoAttach` 管道比直接逐页监听器多代码；在已落地的 body-fetch 修复之上边际内存收益小。

**Context:** eng-review 的 D10 延伸目标。v1.49 发布了最小风险修复
（以 `await req.sizes()` 换 `await res.body()`，保留逐页监听器）；这是架构后续。

**Priority:** P3。**Effort:** M-L。

---

### P3: 真 Chromium 峰值 RSS 复现器（周期级）

**What:** 闸门级复现器
（`browse/test/memory-leak-reproducer.test.ts`）钉住不变量：`requestfinished` 事件爆发期间永不调 `res.body()`。它用假页面；既不起真 Chromium 也不在真实并发抓取爆发期间测峰值 Bun RSS。周期级后续应当：起一个真实无头
Chromium，导航到并发抓取 500 个混合响应的 fixture 页面（小 JSON、100 KB 图像、10 MB 分块、gzip 压缩的 2 MB），爆发期间每
100 毫秒采样 `process.memoryUsage().heapUsed`，断言 `peak_heap < 200 MB above baseline`
 且 `post-gc_heap < 30 MB above baseline`。另含一个长到 >4 GB 的单标签
WebGL canvas 变体，断言每标签 RSS toast 触发。

**Why:** Codex 标记该泄漏的真实失败形态是并发爆发下的瞬时放大，不是驻留泄漏—稳态堆测试抓不到。假页面闸门级测试抓监听器架构回归；周期真浏览器测试抓实际的峰值 RSS 类。

**Pros:** 用硬数字关闭"我们真的演示了 OOM 修好了吗"。喂
ANGLE_B_NUMBERS CHANGELOG 发布小结表。
**Cons:** 周期级每次运行花数分钟 CI 时间与金钱；真浏览器内存测试天然 flaky。

**Context:** eng-review 的 Codex 外部声音发现；D7
ANGLE_B_NUMBERS CHANGELOG 框架在 /ship 之前需要这个复现器的数字。

**Priority:** P3。**Effort:** M。

---

## design daemon 后续事项（v1.45.0.0 经 /ship review army 登记）

### ✅ DONE（v1.45.0.0）：收紧 daemon 测试覆盖

**在 commit `6b037c55`（同一 PR）解决：** 落地前填平全部 5 个测试缺口。逐文件落地后总数：serve 16、daemon 34、daemon-discovery 23、
feedback-roundtrip-daemon 4 = 77（比首发 +10）。具体：
- 闲置关闭真的触发（spawn 式、观察到 daemon 进程退出、
  状态文件移除）。
- 裸 GET 轮询不重置闲置（后台捶 `/api/progress`，daemon 仍闲置退出）。
- 带活跃板的闲置先延展，MAX_EXTENSIONS 后强制关
  （`DESIGN_DAEMON_EXTENSION_MS=1500` + `MAX_EXTENSIONS=2`）。
- 并发 `ensureDaemon()` 竞态收敛到一个 daemon（锁胜出）。
- 过期锁回收（死 PID 成功，活的无关 PID 拒绝）。
- `POST /api/boards` 与 `POST /boards/<id>/api/reload` 的畸形 JSON + 非对象 + 数组 body + 缺 html 负例。

### P3: /ship 审查的可维护性小刺

- `design/src/cli.ts` 与 `design/src/serve.ts` 各有一个小 `openBrowser`
  helper，darwin/linux/else 分支相同。抽取共享的
  `design/src/open-browser.ts`。
- `design/src/daemon-client.ts:320`（`AbortSignal.timeout(2000)`）与 `:357`
  （`delay(50)`）用裸数字字面量而兄弟超时是命名常量。升为 `SHUTDOWN_POST_TIMEOUT_MS` 与 `ALIVE_POLL_INTERVAL_MS`。
- `design/src/daemon-state.ts:21` 的 `serverPath` 字段有写
  （`daemon.ts:541`）但生产代码从不读。要么删，要么写明取证意图。

### P3: 从 v1.45.0.0 计划延后的 daemon 范围

原列在计划的"TODOs surfaced for later"：

- 每 daemon 的 scoped auth token（只在隧道/共享用例出现后相关）。
- 可选的持久板历史落盘
  `~/.gstack/projects/$SLUG/designs/history/`，让提交过的板扛过 daemon 重启。
- 从 browse 抬升的 Windows spawn 分支（V1 daemon 是 macOS + Linux；
  Windows 用户回退到旧式 `--no-daemon` 每进程服务器）。
- `$D board list` / `$D board stop <id>` 逐板操作 CLI（V1 只有
  `$D daemon status` / `stop`）。
- 跨 worktree daemon 附着（同一 repo 的 conductor 兄弟 worktree 目前各自 spawn 自己的 daemon—与 browse 一致；造成摩擦再重看）。

---

## Codex 模型档案后续事项（v1.67.2.0 经 /ship review army 登记）

### P2: Codex 渲染模型的单一所有者（持久化已解析档案）

**What:** `./setup` 每次运行都从 config.toml 解析 Codex 代模型，但每个其他重渲染面（`bun run build`、直接
`gen:skill-docs --host codex`、免费套件的改树分片）都渲染宿主默认（gpt），静默把 Sol 用户的实况符号链接渲染回退到下次 setup。持久化已解析模型（gstack-config 键或 codex 缺 `--model` 时生成器读取的标记文件），让所有面一致。
**Why:** 使用 Sol 的贡献者无法在同一棵树里同时保住正确安装与绿色免费套件；CLAUDE.md 的"Deploying to the active skill"流程
（bun run build）降级档案。跨模型共识发现
（Claude 对抗 M4、Codex 对抗 P2、红队 C-70）。
**Priority:** P2。**Effort:** S（人工约半天 / CC 约 20 分钟）。

### ✅ DONE（2026-10-02，parallel-waves 修复波）：Codex 周期 CI 分片从不执行（Dockerfile.ci 无 codex CLI）

由"Install the Codex CLI in the CI image"（Test infrastructure）解决。


**What:** `evals-periodic.yml` 带 `e2e-codex`，现在还有 `e2e-codex-sol-scope`，
但 CI 镜像只装 claude-code，两个分片都启动、跳过一切、每周报绿。要么把 `@openai/codex` + 认证策略烤进镜像，要么修剪两个矩阵条目并把 codex evals 记档为仅本地。
**Why:** 一个全跳的绿色分片读起来像不存在的覆盖。
**Priority:** P3。**Effort:** M（认证策略是难的部分）。

### P3: `--model` 覆盖跨升级持久化

**What:** `./setup --host codex --model <id>` 只对该次运行生效；
升级流程从 config.toml 重解析。setup 现在打印持久化提示（在 config.toml 设 `model`）。用户继续绊倒时，把覆盖持久进 `~/.gstack/config.yaml` 并在 `--explicit` 与 TOML 查找之间读它。
**Why:** 显式用户选择应当扛过升级，或大声说明不会（提示今天覆盖了后半句）。
**Priority:** P3。**Effort:** S。

---

## browse 服务器：terminal-agent 拆除后续事项（v1.41 经 /plan-eng-review 登记）

### ✅ DONE（v1.44.0.0）：基于身份的 terminal-agent 击杀（以 PID 换 pkill 正则）

**已解决：** 捆进 v1.44.0.0 长驻侧边栏 PR 作 Commit 0。
`browse/src/terminal-agent-control.ts` 是 `readAgentRecord`、
`writeAgentRecord`、`clearAgentRecord` 与 `killAgentByRecord` 的新家。agent 启动时写 `<stateDir>/terminal-agent-pid`（JSON `{pid, gen, startedAt}`）并在 SIGTERM/SIGINT 清除。`cli.ts` 与 `server.ts` 都改走
`killAgentByRecord` 而非 `pkill -f terminal-agent\.ts`。新的
`browse/test/terminal-agent-pid-identity.test.ts` 是静态 grep 绊线：任何源文件再现 `pkill ... terminal-agent` 或 `spawnSync('pkill', ...)`
 就让 CI 失败。

---

### P3: shutdown() 读模块级 `config` 而非 `cfg.config`（组合缺口）

**What:** `browse/src/server.ts:shutdown()` 读 `path.dirname(config.stateFile)`，其中 `config` 是导入时解析的模块级值，不是传入 `buildFetchHandler` 的
`cfg.config`。server.ts:1298 的 `cleanSingletonLocks(resolveChromiumProfile())`
 同样—应读 `cfg.chromiumProfile`。

**Why:** 嵌入者今天恰好与 CLI 共享状态目录解析（两者都经 `resolveConfig()` 对同一 env），所以不咬人。但嵌入者若传入分歧的 `cfg.config`（如指向临时目录的测试
 harness），shutdown 会在错误路径上操作。`ownsTerminalAgent` 旗标暴露了问题而未修它。

**Pros:** 正确关闭嵌入者组合故事。与
`cfg.chromiumProfile` 搭配给出单一连贯的"此工厂拆除尊重 cfg"契约。

**Cons:** 既有—不是回归。今天两个调用点（1285 terminal 文件，1298 chromium 锁）。把 `cfg.config` 与
`cfg.chromiumProfile` 穿进正确闭包是直白的但比 v1.41 修复面更宽。

**Context:** /plan-eng-review 双声音中 Codex 与 Claude 子代理都标记。v1.41 计划记档为超范围；与给 gbrowser 团队的
`chromiumProfile` PR 正文注记同形态。

**Depends on:** 无。

---

### P3: 若出现第 4 个调用方所有的拆除闸门，则重构为所有权对象

**What:** 今天 `ServerConfig` 有三个调用方所有的拆除闸门：
`xvfb?`（存在 ⇒ 不关）、`proxyBridge?`（同样）、以及现在的
`ownsTerminalAgent`（显式布尔）。出现第 4 个时，收拢为
`cfg.callerOwns?: Set<'terminalAgent' | 'xvfb' | 'proxyBridge' | ...>` 或类似。

**Why:** 三个独立 flag 在重构阈值之下—每字段语义清晰、独特，JSDoc 口吻一致。第四个改变成本平衡：逐字段面变吵，"这个工厂拥有什么？"变成要向三四散落字段发问而非看一个显式集合。

**Pros:** "gstack 拆除什么"的单一事实来源。未来调用方所有资源的平凡扩展面。测试中更易断言（"集合应含 X 不含 Y"）。

**Cons:** 今天过早。`ownsTerminalAgent` JSDoc 的极性反转注记只造成轻微伤害—是一个异常，不是模式。现在重构为所有权对象会触碰每个嵌入者。

**Context:** /plan-ceo-review 双声音（autoplan）中 Claude 子代理建议。触发：同一 `ServerConfig` 形态中的第 4 个调用方所有拆除闸门。

**Depends on:** 一个能 motivate 重构的第 4 闸门。

---

## /sync-gbrain memory 阶段性能后续

### P2: 调查大暂存目录上的 `gbrain import` 性能

**What:** 5131 文件暂存目录的冷运行时间在 `gbrain import` 单独一项就 >10 分钟（gstack 的准备阶段在去掉逐文件
gitleaks 后现已 <10 秒）。501 文件时 10 秒。扩展比线性差，瓶颈在 gbrain 内部，不在 gstack orchestrator。

**Why:** memory-ingest 的准备阶段变快后，剩余冷运行成本全在 gbrain 侧。大语料（5K+ 文件）用户目前首次摄取付约
15-30 分钟。`~/git/gbrain/src/core/import-file.ts` 中的可能元凶：

- N+1 SQL 查询：每个文件的内容哈希检查各跑一次 `engine.getPage(slug)`
  （行 242 + 478）—应批成单查询
- 未变更内容也触发的逐页自动链接对账
- 无事务批处理的 FTS / 向量索引更新

**Pros:** 活在 gbrain（更干净的分离）。在 gbrain 修复也惠及其他 gbrain 调用方（`gbrain sync`、MCP `put_page` 工作流）。仅批量查询就可能 10-50 倍提速。

**Cons:** 跨仓库变更，需要 gbrain 为新批处理路径补测试覆盖。不在 gstack 关键路径上；gstack 架构已正确。

**Context:** 2026-05-10 在真实语料上核实。`--scan-secrets` 关闭时 gstack 侧准备
<10 秒。同一暂存目录上的完整 gbrain import 让 100% CPU 超 10 分钟。两条观察都来自
`bin/gstack-memory-ingest.ts:ingestPass` 快速到达 `runGbrainImport` 调用、然后子进程占大头墙钟。

**Depends on:** 无—gstack 的批量摄取架构（`docs/designs/SYNC_GBRAIN_BATCH_INGEST.md` 的 D1-D8）已发布且正确。

---

### P3: 在 prepare-batch 层缓存"自上次导入无变化"

**What:** 即使准备阶段快（5135 文件 <10 秒），真空跑仍要遍历并对每个文件 stat mtime，多花几秒并制造多余的暂存目录。在状态文件按源缓存最近源 mtime；没有源目录 mtime 更新就完全跳过遍历 + 暂存 + 导入。

**Why:** 多数 `/sync-gbrain` 调用没有新东西可摄取。最快路径是"什么都不做，且快"。`gbrain doctor` 仍应报告状态，但实际摄取管线可在 last_full_walk 新近且无源树 mtime 移动时短路。

**Pros:** 实现平凡（`ingestPass` 约 20 行）。让增量快速路径真正兑现原计划的"<30 秒"。

**Cons:** 增加缓存失效面。用户编辑文件而其父目录 mtime 未更新（macOS APFS 罕见）时变更被漏。缓解：仅在 last_full_walk 新近（如 <1 分钟前）时短路。

**Context:** `--scan-secrets` 改为选择加入后的 2026-05-10 性能测试期间登记。低于上方 gbrain 侧性能问题的优先级。

---

## Browser-skills 后续（Phases 2-4）
### P1: Browser-skills Phase 2 — `/scrape` 与 `/skillify` skill 模板

**What:** browser-skills 设计的 Phase 2a（`docs/designs/BROWSER_SKILLS_V1.md`）。两个新 gstack skill：`/scrape <intent>`（只读）是拉取页面数据的单一入口—首次调用经 `$B` 原语原型化，匹配意图的后续调用约 200ms 路由到一个固化的 browser-skill。`/skillify` 把最近一次成功的原型固化为磁盘上的永久 browser-skill：从 agent 自己的上下文合成 `script.ts` + `script.test.ts` + fixture（仅最后一次尝试的 $B 调用），在临时目录跑测试、提交前先问、原子重命名到 `~/.gstack/browser-skills/<name>/`。变更流程的姊妹 `/automate` 作为独立 P0 拆出（下文）—同一 skillify 模式、不同信任档。

**Why:** Phase 1 发布了运行时—人可以手写 gstack 运行的确定性浏览器脚本。Phase 2a 解锁生产力收益：一个经 20+ 条 `$B` 命令把流程跑对的 agent 说一声 `/skillify`，脚本从此变成 200ms 调用。与 Garry 文章描述的同一 skillify 模式，应用到最适于确定性压缩的只读浏览器活动（抓取）。变更动作下一步作为 `/automate` 发布，因为其失败形态（非预期写入）需要更强的闸门。

**Pros:** 100 倍生产力收益就在这里。闭环：agent 原型化、固化，未来会话伸手拿固化 skill 而不是重新探索。取代最初的"自写 `$B` 命令"P1—同一用户可见目标，没有 daemon 内隔离问题（skill 脚本作为独立 Bun 进程运行，绝不导入 daemon）。合成问题（Codex 发现 #6）经从 agent 自己对话上下文重提示解决（设计文档的选项 b），按 `/plan-eng-review` D2 限定到最后一次尝试的 `$B` 调用。

**Cons:** **Bun 运行时分发**（Codex 发现 #7）。Phase 1 绕开它，因为捆绑参考 skill 随 gstack 安装发布。用户写的 skill 落在没有 Bun 的机器上，除非我们附带运行时、编译自包含二进制、或用 Node + 既有 `cli.ts` 模式。延后到 Phase 4—`/skillify` 已把"gstack 已安装（即 Bun 在 PATH）"记档为假设。

**Context:** Phase 1 架构（三层查找、scoped token、兄弟 SDK、frontmatter 契约）已锁定并由捆绑 `hackernews-frontpage` 参考 skill 演练。Phase 2a 经两个 skill 模板加一个新 helper（按 `/plan-eng-review` D3 做原子临时目录再重命名的 `browse/src/browser-skill-write.ts`）把 `/scrape` 与 `/skillify` 插进该运行时—无新存储原语。

**Effort:** M（人工：约 1 周 / CC：约 1 天）
**Priority:** P1（本分支—`garrytan/browserharness` 以 v1.19.0.0 发布）
**Depends on:** Phase 1 已发布（本分支）。

---

### P2: Browser-skills Phase 3 — 会话启动时的 resolver 注入

**What:** 侧边栏 agent 会话在有匹配 browser-skills 的宿主上启动时，注入一个清单块告诉 agent 该宿主有哪些 skill 及如何调用（`$B skill run <name> --arg ...`）。经既有 L1-L6 安全栈 UNTRUSTED 包裹。加 `gstack-config browser_skillify_prompts` 旋钮（默认 `off`）控制浏览器 skill 中的收尾提示：当活动流显示单一宿主 ≥N 条命令且该宿主+意图还没有 skill 时。

**Why:** 没有 resolver，browser-skills 只在用户显式输入 `$B skill run <name>` 时工作。有 resolver，agent 自动发现当前宿主的既有 skill 并伸手拿它们而不是重新探索。

**Pros:** 关闭可发现性缺口。本来不知道 skill 存在的 agent 现在在系统 prompt 里自动看到它。收尾提示（经旋钮选择加入）抓住 skillify 最有价值的时刻。

**Cons:** resolver 块活在系统 prompt 里，与其他 resolver 块竞争 prompt 预算。需要仔细设闸，不在每个有 skill 的宿主触发—只在 skill 与当前任务可能相关时。

**Effort:** S（人工：约 3 天 / CC：约 4 小时）
**Priority:** P2
**Depends on:** Phase 2。

---

### P2: Browser-skills Phase 4 — eval 基建 + fixture 过期 + OS 沙箱

**What:** 三个松耦合扩展：(a) LLM-judge eval（"agent 是伸手拿 skill 还是重新探索？"），按 `test/helpers/touchfiles.ts` 归为 `periodic`。(b) fixture 过期检测—捆绑 fixture 与实况页面的周期对比，在静默弄坏测试之前标记失配。(c) 不受信 spawn 的 OS 级文件系统沙箱：macOS 上 `sandbox-exec` profile，Linux 上 namespaces / seccomp。干净落在既有 trusted/untrusted 契约之后（Phase 1 只剥 env；Phase 4 加真正的文件系统隔离）。

**Why:** Phase 1 的信任模型把 daemon 侧能力边界做对了（scoped token）但进程侧 env 清洗只是卫生，不是沙箱（Codex 发现 #1）。对真正不受信的 skill（Phase 2 agent 写的），真正的文件系统隔离才要紧。eval + fixture 过期让 skill 质量线随流程漂移保持诚实。

**Pros:** 关闭 Codex 发现 #1 的最后可信攻击面（读 `~/.ssh/id_rsa` 等）。eval 数据告诉我们 resolver 注入是否真的工作。fixture 过期抢在用户之前抓住 HTML 漂移。

**Cons:** 三件不同的事，三轮不同设计。想打包。忍住：各自可独立发布。OS 沙箱最难（macOS `sandbox-exec` 是 Apple 私有但稳定；Linux 需要 namespaces + bind mounts）。

**Effort:** L（人工：约 2-3 周 / CC：约 3-5 天）
**Priority:** P2
**Depends on:** Phase 2（需要 agent 写的 skill 来 motivate 沙箱）；Phase 3（eval 需要 resolver 注入）。

---

### P2: 把 `/learn` 迁到 SQLite

**What:** 现有的 `~/.gstack/projects/<slug>/learnings.jsonl` 存储可用（只追加、宽容解析器、闲置压缩器）但 Codex 外部声音（T5）把 JSONL 标记为多写者规范状态的"错误原语"：重写时丢更新、崩溃时半行损坏、无事务。v1.8.0.0 以 flock + O_APPEND 加固了 JSONL，但正确的长期原语是 SQLite（Bun 经 `bun:sqlite` 内置）。

**Why:** 领域 skill 现在与 `learnings.jsonl` 同库（按 CEO D1 统一）。随体量增长，JSONL 加固压缩器 + 宽容解析器方法成为长杆。SQLite 给原子事务、索引（对主机名查找巨大）与崩溃安全，无需自定义压缩器。

**Pros:** 原子写。真 schema。按 hostname/key/type 的快速索引查找。崩溃安全。

**Cons:** 迁移触碰 `learnings.jsonl` 的每个消费者—`/learn` 脚本（`gstack-learnings-log`、`gstack-learnings-search`）、gbrain-sync（当前按平文件对待）。野外的旧 `learnings.jsonl` 需要一次性迁移脚本。

**Context:** v1.8.0.0 的 JSONL 加固对那次发布范围是正确决策（保统一，不沸腾海洋）。但失败形态是有界而非消除。SQLite 才是沸腾海洋的修复。

**Effort:** M（人工：约 1 周 / CC：约 1 天）
**Priority:** P2
**Depends on:** v1.8.0.0 在生产约 1 个月以度量 JSONL 之痛（压缩器频率、半行丢弃、写争用）。

---

### P2: gstack memory 特性发布时同步抬升 gbrain 安装钉扎（#1305 第 2 部分）

**What:** `bin/gstack-gbrain-install` 把 gbrain 钉在 commit `08b3698`（v0.18.2）。gstack 发布依赖更新 gbrain 操作或 schema 的特性时（如 v1.26.0 manifests + `code-def`/`code-refs`/`reindex-code`），钉扎不动。新 `/setup-gbrain` 装上过老的 gbrain，过不了 `gbrain doctor` 的 schema_version 检查（24 对最新 32+），直到用户手工升级。

**Why:** 在 #1305 与 `put_page` CLI bug 一起登记。超出 v1.26.5.0 修复波范围（独立的发布协调问题：我们装哪个 gbrain 版本 vs 怎么调它）。安装钉扎要么 (a) 在 gstack 发布需要更新 gbrain 的特性时自动抬升，要么 (b) 在前导检测过期钉扎并自动升级 gbrain 或打印一行 FIX 提示。

**Pros:** 关闭"新装机划伤纸"路径。新用户落在健康 schema 上。减少 `/setup-gbrain` 流程的支持噪音。让 gstack/gbrain 发布契约可见。

**Cons:** 增加 gstack 与 gbrain 的发布节奏耦合。需要政策：钉扎 = "仍工作的最低版本"还是"最新已知良好"。若 gbrain 对 `put` 形态发破坏性变更而 gstack 不更新钉扎，新安装以新方式坏。

**Context:** Issue #1305 第 1 部分（`put_page` CLI 动词 bug）已在 v1.26.5.0 处理。第 2 部分（本 TODO）是安装钉扎过期。钉扎以常量活在 `bin/gstack-gbrain-install` 顶部附近。最省的最小修复：把钉扎作为被跟踪的发布制品发布（如构建时从 `package.json` 写出）并加一个 doctor 式前导检查。

**Effort:** S（人工：约 2 天 / CC：约 3 小时）
**Priority:** P2
**Depends on:** 无。

---

### P3: `deriveCodeSourceId` 的 source-id 宿主碰撞风险（跨宿主重复 org/repo）

**What:** v1.26.5.0 的 `deriveCodeSourceId` 为凑 gbrain 的 32 字符 source-id 预算丢掉宿主段。这意味着 `github.com/acme/foo` 与 `gitlab.com/acme/foo` 塌缩成同一个 `gstack-code-acme-foo`。`bin/gstack-gbrain-sync.ts:323` 的 `ensureSourceRegisteredSync()` 在 `local_path` 不同时静默重注册 source，挤掉一边。

**Why:** 实践中极罕见—同一机器上 github.com 与 gitlab.com 出现相同 `<org>/<repo>` 形态几乎不发生。但失败形态是静默的（一个仓库在 brain 里挤掉另一个），用户没有任何错误信号。

**Pros:** 关闭静默驱逐边界。两条可行路线：短宿主标记（`gh-` / `gl-` / `bb-`）吃 3 字符但保跨宿主唯一；或在 org-repo 旁加宿主的 3 字符哈希。

**Cons:** source ID 再次变形—v1.26.5.0 上的既有注册者经历一次性重注册。净持平，因为现行方案相对 v1.26.4.0 也变了。

**Context:** #1320 / #1322 / #1323 / #1331（底层 source-id 校验 bug）登记，v1.26.5.0 以丢宿主段 + 哈希截断处理。跨宿主碰撞是 PR #1330 设计中已知接受的权衡（"实践中极罕见"）。Codex 外部声音计划审查把它列为长尾担忧；本 TODO 留档待未来抬升。

**Effort:** XS（人工：约 4 小时 / CC：约 30 分钟）
**Priority:** P3
**Depends on:** 无。

---

### P3: `$B commands review` 批量模式 UX

**What:** 原本是首次使用即内联批准闸门（DevEx D6 备选 C）的替代。不逐条在首次调用批准 agent 写的命令，而是批量：agent 搭好多个，人在方便时审查 `$B commands review`，一次过批准/拒绝。

**Why:** 若自写命令哪天发布（上面的 P1），首次使用的内联批准会在任务中途打断 agent。批量审查对人更友好。

**Pros:** 降低打断频率。让人带着完整上下文审查。

**Cons:** 延后批准—人回来之前 agent 用不了新命令。agent 急需该命令时比内联更糟。

**Context:** 绑定上面的 P1。不会先于它发布。

**Effort:** S（人工：约半天 / CC：约 30 分钟）
**Priority:** P3
**Depends on:** P1 自写 `$B` 命令。

---

### P3: 启发式命令缺口观察器

**What:** 侧边栏 agent 盯活动流；当 agent 重复相似动作 3+ 次（如以结构相似参数调 `$B js`），建议搭一个命令。出自 DevEx D4 备选 C。

**Why:** 闭合自写命令的可发现性循环。agent 刚多次撞到同一摩擦时最可能写命令。

**Pros:** 外科式。只在一条命令本可明确帮忙时触发。用真实 telemetry，不是启发式。

**Cons:** 误报（合法的重复动作）显得打扰。没有 telemetry 难设计。

**Context:** v1.8.0.0 的 telemetry（`cdp_method_called`、`cdp_method_denied` 计数器）给了设计它的数据。攒约 1 个月生产数据之前不设计。

**Effort:** M（人工：约 1 周 / CC：约 1 天）
**Priority:** P3
**Depends on:** v1.8.0.0 telemetry 在生产。P1 自写命令。

## 侧边栏终端（Sidebar Terminal，cc-pty-import 后续）

### v1.1: PTY 会话扛过侧边栏刷新

**What:** 今天终端标签的 PTY 随 WebSocket 死亡—侧边栏
刷新、侧面板关闭、甚至另一标签里快速离开页面都会关
会话。v1.1 应把 PTY 键在标签/会话 id 上，刷新后重新附着到既有 claude 进程并保留 `/resume` 历史。

**Why:** 任务中途韧性。与 claude 结伴 20 分钟后一次误按 Cmd-R 就清空一切，代价真实。

**Pros:** 更好的 UX、更少被打断的会话。**Cons:** 会话跟踪
状态、幽灵进程风险、生命周期 bug（PTY 到底何时才算走？）。v1 刻意选择"PTY 随 WS 死"的简单模型。

**Context:** /plan-eng-review Issue 1C 决策（cc-pty-import 分支，
2026-04-25）。v1 随 phoenix 生命周期发布。**Depends on:**
cc-pty-import 已落地。

**Priority:** P2（锦上添花）。
**Effort:** M。多半需要按 chrome.tabs.id 键控的每标签会话映射
加一个 TTL，让被弃的 PTY 最终退出。

---

## 测试（Testing）

## P2: /plan-ceo-review 的逐 finding AskUserQuestion 计数断言

**What:** PTY E2E 测试，以含 N 个已知 findings 的稳定 fixture diff 驱动 /plan-ceo-review 走完 Step 0，断言 plan_ready 之前恰好触发 N 个不同的 AskUserQuestion（每 finding 一个）。

**Why:** skill 模板在每个审查检查点重复"One issue = one AskUserQuestion call. Never combine multiple issues into one question."。没有测试强制它。现行 `skill-e2e-plan-ceo-plan-mode.test.ts` 冒烟（v1.21.1.0 后）只抓"agent 完全跳过 Step 0"。把 findings 合并成一个问题的行为静默溜过。

**Pros:** 锁住 skill 强制的最强契约。抓住真实失败形态（最初的附件显示 2 个 findings 合并成 0 个问题）。
**Cons:** 需要稳定 fixture diff 保持 finding 计数确定（人工约 1 天 / CC 约 30 分钟）。Opus 合理地可能合并两个相关 findings，断言需要宽容下界（如 `>= ceil(N * 0.6)`）而非严格相等。

**Context:** PTY harness（`runPlanSkillObservation`）在首个终态返回—V2 需要一个流式变体，在整个会话数到 `plan_ready` 为止的 AskUserQuestion。多半是 `runPlanSkillObservation` 旁的新 helper。

**Depends on:** 稳定 fixture diff（`test/fixtures/plans/multi-finding.diff` 或类似），带触发全部 4 个审查小节的少量已知 issue。

**Priority:** P2。
**Effort:** S（fixture 存在后 CC 约 30 分钟）。自 v1.21.1.0 plan-eng-review D2 捕获。

**Status (2026-09):** 四个 `skill-e2e-plan-*-finding-count` eval 已退役
—八次红色周跑的失败源于 harness 与预算，不是 skill
行为。`*-finding-floor` eval 断言至少一个 AskUserQuestion，不是每
finding 一个，所以该契约今天没有付费覆盖。再入测试：在 `QUESTION_TUNING: true` 的多 finding fixture 上做 qid 键控的逐 finding 计数
（`<gstack-qid:…>` 标记只在调优开启时出现）。

---

## P3: gstack-config 尊重环境变量（让 QUESTION_TUNING/EXPLAIN_LEVEL 真正隔离测试）

**What:** `gstack-config get <key>` 读 `~/.gstack/config.yaml`。`runPlanSkillObservation` 把 `env: { QUESTION_TUNING: 'false', EXPLAIN_LEVEL: 'default' }` 传给 spawn 的 `claude` 进程—但 skill 前导 bash 用 `gstack-config get question_tuning`，它从不看 env。env 透传在现行代码上是演戏。

**Why:** 没有 env 尊重，v1.21.1.0 plan-ceo-review 冒烟在 YAML 设了 `question_tuning: true` 的机器上仍 flaky。AUTO_DECIDE 偏好会跳过渲染的 AskUserQuestion 清单，遮住我们想抓的回归。

**Pros:** 让闸门测试跨机器密封。env 布线已就位—只有 `gstack-config` 需要先读 env、回退 YAML。
**Cons:** 触碰全部 3 个平台的 gstack-config 二进制（linux/darwin/windows）。跨二进制重构。

**Context:** 自 v1.21.1.0 对抗审查捕获。在测试 docstring 中诚实记档为已知限制。

**Priority:** P3。
**Effort:** S。`bin/gstack-config` 单文件编辑（env 优先查找约 10 行）。

---

## P3: SANCTIONED_WRITE_SUBSTRINGS 的路径混淆加固

**What:** `runPlanSkillObservation` 的静默写检测器对少数核准路径（`.gstack/`、`CHANGELOG.md`、`TODOS.md` 等）做子串匹配。写 `node_modules/some-pkg/CHANGELOG.md` 或 `src/foo/.gstack/leak.ts` 目前被核准，因为子串在路径任意处匹配。

**Why:** 防御性—当前没有 bug 利用它，但恶意 skill 或 fixture 可以写到恰好含 `.gstack/` 或 `CHANGELOG.md` 的路径并溜过静默写检测。

**Pros:** 加固 harness 抵御未来 skill 不当行为。让子串规则对齐其意图。
**Cons:** 需要锚定绝对前缀（`os.homedir() + '/.gstack/'`、worktree 根），让测试跨机器更不易移植。

**Context:** 自 v1.21.1.0 对抗审查捕获（HIGH/FIXABLE 发现，既有）。v1.21.1.0 重构为 `SANCTIONED_WRITE_SUBSTRINGS` 常量但子串 includes 逻辑未变。

**Priority:** P3。
**Effort:** S。

---

## P1: 全 skill 的结构性 STOP-Ask 强制函数

**What:** 设计并实现一个结构性强制函数，抓住"skill 强制逐 issue AskUserQuestion 而模型静默换用批量合成"的情形。候选机制：问题计数断言（skill 在 frontmatter 声明期望问题数；运行后审计在模型触发 <N 时记日志）、类型化问题模板（skill 交给模型预构建的 AskUserQuestion 载荷而非散文指令），或基于 canUseTool 的运行后审计，比较声明闸门触发 vs 期望。

**Why:** 权威的"Skill Invocation During Plan Mode"规则（提升到前导位置 1）告诉模型 AskUserQuestion 满足 plan mode 的回合结束要求。那修好了 plan-mode 进入，但没修更广的失败类：只要 skill 的交互契约与其他任何规则面相撞（auto 模式、工具计数焦虑、认知负载），模型就静默用批量合成替换 STOP-Ask 循环。没有结构强制，每个带逐 issue STOP 契约的 skill 都仍脆弱。

**Pros:** 抓住一类 bug，不是一例。适用于每个声明 STOP 闸门的 skill。构建在 `test/helpers/agent-sdk-runner.ts` 的 `canUseTool` 原语上。

**Cons:** 真设计工作。skill 怎么声明期望问题数—frontmatter 静态值，还是按浮现 findings 的审查小节数动态？审计是内联（阻塞、同回合）还是事后（skill 完成后）？期望 vs 实际阈值的校准依赖跨 skill 的真实 V0 问题日志数据。

**Context:** 相关文件—`scripts/question-registry.ts`（类型化问题 catalog）、`scripts/resolvers/question-tuning.ts`（偏好分类）、`bin/gstack-question-log`（事件日志）、`bin/gstack-question-preference`（读/写偏好）、`test/helpers/agent-sdk-runner.ts`（canUseTool harness）。既有问题日志已捕获触发事件；缺口是声明期望数并对之审计。

**Effort:** L（人工：约 1-2 周 / CC+gstack：设计文档 + 首版实现约 2-3 小时）。
**Priority:** 交互式 skill 量增长则 P1；否则 P2。
**Depends on / blocked by:** 设计文档—多半是独立的 `docs/designs/STOP_ASK_ENFORCEMENT_V0.md`。

## 上下文 skill（Context skills）

### 并行工作流的 `/context-save --lane` + `/context-restore --lane`

**What:** 让用户按工作流（lane）独立保存与恢复上下文。保存：`/context-save --lane A "backend refactor"` 写 lane 标记文件。或 `/context-save lanes` 读最近计划文件的"Parallelization Strategy"小节并为每条 lane 自动生成一份保存上下文。恢复：`/context-restore --lane A` 只加载该 lane 的上下文。计划有 3 条独立工作流、用户想在 3 个 Conductor 窗口各捡起一条时有用。

**Why:** `/plan-eng-review` 产出的计划已经发 lane 表（Lane A：顺序触及 `models/` 与 `controllers/`；Lane B：独立触及 `api/`；等）。现在没有办法把该结构转成可恢复的保存状态。用户在每个窗口手工重述范围。lane 标记的保存/恢复是"这是计划"与"三个人（或三个 AI）现在并行做它"之间的桥。

**Pros:** 把 `/plan-eng-review` 的并行化输出变成可执行的恢复状态。减少多工作流计划在 Conductor 工作区交接间的上下文损失。

**Cons:** 全新功能（不是旧 `/checkpoint` skill 的移植）。"spawn 新 Conductor 窗口"部分需要研究 Conductor 有没有 spawn CLI。还需要保存步骤的 lane 标记纪律（手工或抽取）。

**Context:** lane 数据模型之源是 `plan-eng-review/SKILL.md.tmpl:240-249`（带 Lane A/B/C 依赖表与冲突旗标的"Parallelization Strategy"输出）。为让 v0.18.5.0 改名 PR 以紧凑低风险修复落地而从此延后。保存文件现居 `~/.gstack/projects/$SLUG/checkpoints/YYYYMMDD-HHMMSS-<title>.md` 带 YAML frontmatter（分支、时间戳等）。lane 特性会给 frontmatter 加 `lane:` 字段并给两个 skill 加 `--lane` 过滤。

**Effort:** M（人工：约 1-2 天 / CC：约 45-60 分钟）
**Priority:** P3（锦上添花，尚不阻塞任何人）
**Depends on:** `/context-save` + `/context-restore` 改名在生产稳定（v1.0.1.0+）。研究：Conductor 暴露 spawn-workspace CLI 吗？

## P0: Browser-skills Phase 2 后续— `/automate` skill

**What:** `/scrape` 的变更流程姊妹（Phase 2b）。`/automate <intent>` 把表单填写、点击序列与多步交互固化为永久 browser-skills。复用 Phase 2a 的 skillify 机器（共享 `/skillify`）与 D3 原子写 helper。新增：逐变更步骤的 UNTRUSTED 包裹小结 + 运行非固化流程时的 `AskUserQuestion` 确认闸门（固化 skill 在首次人工批准后无人值守运行）。按 Phase 1 默认 `trusted: false`—env 清洗 spawn、scoped-token 能力、无 admin scope。

**Why:** 只读抓取是验证 skillify 模式更安全的楔子（失败形态：错数据 = 良性）。变更动作是 100 倍生产力收益的另一半—固化"log into example.com → click Settings → toggle X"的 agent 在每个未来会话省真实时间。从 Phase 2a 拆出意味着先发生产力循环、验证架构、再有把握地加更高信任面。

**Pros:** 解锁确定性自动化创作而无自写安全顾虑—Phase 1 的 scoped-token 模型同样适用于变更 skill。固化脚本枚举恰好哪些 `$B click`/`$B fill`/`$B type` 调用运行；运行时再无其他可能。100% 复用 `/skillify`、D3 helper 与存储 tier。逐步确认闸门在首次运行前把动作摆给用户。

**Cons:** 变更意图爆炸半径更高（错选择器点的是"Delete Account"而不是"Delete Comment"）。Phase 4 OS 级文件系统沙箱是更强的答案；在那之前用户信任负担真实。确认闸门 UX 需要小心—提示太多用户会条件反射点"yes"。缓解：只在首跑设闸；`/skillify` 固化之后 skill 无人值守运行。

**Context:** `docs/designs/BROWSER_SKILLS_V1.md` 的原始 Phase 2 计划捆绑 `/scrape` + `/automate`。在 v1.19.0.0 计划审查（对 `garrytan/browserharness` 的 `/plan-eng-review`）中拆分—用户源文档把两者都框为主要，但实践上抓取是用户起点，因为失败形态良性。先发 `/scrape` + `/skillify`（本分支）、验证 skillify 模式可用，然后 `/automate` 落在同一机器之上。

**Effort:** M（人工：约 3-5 天 / CC：约 1 天）
**Priority:** P0（v1.19.0.0 之后的下一分支）
**Depends on:** Phase 2a（`/scrape` + `/skillify`）已在 v1.19.0.0 发布。D3 原子写 helper（`browse/src/browser-skill-write.ts`）与捆绑 SDK 模式原样复用。

---

## P0: PACING_UPDATES_V0—Louise 疲劳根因（V1.1）

**What:** 实现从 PLAN_TUNING_V1 抽出的节奏大修。完整设计在 `docs/designs/PACING_UPDATES_V0.md`。需要：会话状态模型、问题日志 schema 的 `phase` 字段、动态 findings 的注册表扩展、作为 skill 模板控制流（非前导散文）的节奏、`bin/gstack-flip-decision` 命令、迁移提示预算规则、首跑前导审计、来自真实 V0 数据的排序阈值校准、单向门不封顶规则、具体核验值。

**Why:** Louise de Sadeleer 在 `/autoplan` 期间的"yes yes yes"是节奏 + 代理性，不是（只是）行话密度。V1 处理行话（ELI10 写作）。V1.1 处理打断量那一半。没有它，V1 只走到 HOLY SHIT 结果的一半。

**Pros:** 对 Louise 反馈的端到端回答。发布来自 V1 使用的真实校准数据。完成 PLAN_TUNING_V0 开始的 V0 → V2 节奏弧。

**Cons:** 范围可观（`docs/designs/PACING_UPDATES_V0.md` 里 10 项）。需要自己的 CEO + Codex + DX + Eng 审查循环。校准依赖真实 V0 问题日志分布。

**Context:** PLAN_TUNING_V1 试图捆绑节奏。三轮 eng 审查 + 两轮 Codex 浮出 10 个靠计划文本编辑修不了的结构缺口。抽出为 V1.1 独立计划。

**Depends on / blocked by:** V1 发布（提供 Louise 的基线 transcript 供校准）。

## Plan Tune（v0.19.0.0 回滚的 v2 延后项）

全部六条以 v1 内测结果与
`docs/designs/PLAN_TUNING_V0.md` 的验收标准为闸。它们在 Codex
外部声音审查促使 CEO EXPANSION 计划范围回滚后显式延后。v1
只发观察底座；v2 加行为适应。

### E1 — 底座接线（5 个 skill 消费画像）

**What:** 给 ship、review、
office-hours、plan-ceo-review、plan-eng-review 的 SKILL.md.tmpl 加 `{{PROFILE_ADAPTATION:<skill>}}` 占位符。实现
`scripts/resolvers/profile-consumer.ts`，配逐 skill 适应注册表
（`scripts/profile-adaptations/{skill}.ts`）。每个消费者在前导读
`~/.gstack/developer-profile.json` 并适配 skill 专属
默认（冗长度、模式选择、严重度阈值、反驳强度）。

**Why:** v1 观察画像写一个没人读的文件。底座
声称只有当 skill 真的消费它才成真。没有它，/plan-tune
是一个花哨的配置页。

**Pros:** gstack 有个人感。每个 skill 适应用户的掌舵
风格而不是默认骑墙。

**Cons:** 画像噪时会心理画像漂移。需要校准
画像（v1 验收标准：跨 3+ skill 稳定 90+ 天）。

**Context:** 见 `docs/designs/PLAN_TUNING_V0.md` §Deferred to v2。v1 发
信号映射 + 推断计算；在 /plan-tune 展示但还没有 skill 读它。

**Effort:** L（人工：约 1 周 / CC：约 4 小时）
**Priority:** P0
**Depends on:** **跨 3+ skill 稳定 90+ 天的 v1 内测**（按
`docs/designs/PLAN_TUNING_V0.md` §"Deferred to v2" 的 E1 验收标准）。
区别于 /plan-tune 渲染推断列用的轻量多样性展示闸门
（`sample_size >= 20 AND skills_covered >= 3 AND question_ids_covered >= 8
AND days_span >= 7`）—
展示只是 UI 便利，晋升到 E1 需要高得多的门槛，
因为行为适应有后果且难回退。本卡早期版本引"2+ 周"与 V0 冲突—V0 胜。

**底座风险（Codex 外部声音，Phase A 审查 2026-05-26）：** 生成的
skill 散文靠 agent 顺从。测试能核验模板含对 `~/.gstack/developer-profile.json` 的正确读取与正确决策
点，但测试证明不了 agent 运行时服从。E1 在有硬运行时
执行路径之前，把适应作为 **AskUserQuestion 推荐上的建议性注记**
（"Recommended via your profile: <choice>"）发布。E1 的 v1 绝不
仅凭推断画像设 AUTO_DECIDE 闸；显式逐问题偏好仍是唯一的 AUTO_DECIDE
来源。

### E3 — `/plan-tune narrative` + `/plan-tune vibe`

**What:** 事件锚定叙事（"你接受了 7 次范围扩张、4 次推翻
test_failure_triage、把每个 PR 都叫'boil the lake'"）+ 单词 vibe
原型（Cathedral Builder、Ship-It Pragmatist、Deep Craft 等）。
scripts/archetypes.ts 已随 v1 发布（8 原型 + Polymath
后备）。v2 工作是叙事生成器 + /plan-tune skill 接线。

**Why:** 让画像可触摸、可分享。可截屏。

**Pros:** 杀手级惊喜特性。gstack 的社交面。锚定真实事件的具体、特定
输出（不是通用 AI 腔）。

**Cons:** 需要稳定推断画像—没校准就产出
泛泛段落。gen 测试需要校验无 slop。

**Context:** 原型已定义。只差 /plan-tune narrative
子命令 + slop 检查测试。

**Effort:** S+（人工：约 1 天 / CC：约 1 小时）
**Priority:** P0
**Depends on:** 校准画像（>= 20 事件、3+ skill、7+ 天跨度）。

### E4 — 盲区教练

**What:** 前导注入，每个 tier >= 2 skill 每会话一次呈现用户画像的反面。boil-the-ocean 用户被挑战范围（"80% 版本是什么？"）；小范围用户被挑战雄心。
`scripts/resolvers/blind-spot-coach.ts`。会话去重用标记文件。经 `gstack-config set blind_spot_coach false` 退出。

**Why:** 让 gstack 做教练（挑战你）而不是镜子（反映你）。相对设置菜单的杀手级差异化。

**Pros:** 让 gstack 有 Garry 感的那个特性。呈现用户没挑战过的假设。

**Cons:** 与 E1（适应画像）和 E6（标记失配）逻辑冲突。需要交互预算设计：全局会话预算 +
升级规则 + 显式排除于失配检测。触发错了像唠叨的风险。

**Context:** v2 必须重新设计以解决 Codex 抓到的 E1/E4/E6 组合问题。校准频率需要内测。

**Effort:** M（人工：约 3 天 / CC：约 2 小时设计 + 约 1 小时实现）
**Priority:** P0
**Depends on:** E1 已发布 + 交互预算设计规格。

### E5 — LANDED 庆祝 HTML 页

**What:** 用户署名的 PR 新合入基分支时，在浏览器打开动画 HTML 庆祝页。彩带 + 打字机标题 + 统计计数器。展示：我们建了什么（PR 统计 + CHANGELOG 条目）、走过的路（CEO 计划的范围决策）、没走的路（延后项）、去哪里（下一批 TODO）、作为建造者的你是谁（vibe +
叙事 + 本次 ship 的画像差量）。自包含 HTML（仅 CSS 动画，无 JS 依赖）。

**来自 v0 计划的关键修订：** 被动检测绝不能住在前导
（Codex #9）。晋升时改为显式 `/plan-tune show-landed` 或 ship 后 hook—不是热路径的被动检测。

**Why:** gstack 里最大的人格时刻。那句"让你记住为何建造它的一个词"。

**Pros:** 值得截屏。可分享。把高级用户变成布道者的那种多巴胺。

**Cons:** 底座不牢就是产品表演。视觉方向需要 /design-shotgun
→ /design-html。叙事/vibe 数据需要 E2 统一画像。

**Context:** /land-and-deploy 信任/采用低，被动检测是正确的触发形态。每 PR 去重标记在 `~/.gstack/.landed-celebrated-*`。squash/merge-commit/rebase/共同作者/全新克隆/去重各变体的 E2E 测试。

**Effort:** M+（人工：约 1 周 / CC：共约 3 小时）
**Priority:** P0
**Depends on:** E3 叙事/vibe 已发布。对真实 PR 数据跑 /design-shotgun 选视觉方向，然后 /design-html 定稿。

### E6 — 基于声明 ↔ 推断失配的自动调整

**What:** 目前 `/plan-tune` 展示声明与推断的差距
（v1 观察式）。v2 在差距超阈值时自动建议声明更新（"你的画像说放手不管，但你推翻了 40% 的推荐—你其实是品味驱动。把声明 autonomy 从 0.8 改到 0.5？"）。任何变更前要求显式用户确认（Codex 信任边界 #15 已烤进 v1）。

**Why:** 画像静默漂移而无人纠正。自我纠正的画像保持诚实。

**Pros:** 画像随时间更准。用户看见差距并决定。

**Cons:** 需要稳定推断画像（多样性检查）。误报会纠缠用户。

**Context:** v1 有 `--check-mismatch`，标记 > 0.3 差距但不建议修法。v2 加建议 UX + 来自真实数据的逐维度阈值调优。

**Effort:** S（人工：约 1 天 / CC：约 45 分钟）
**Priority:** P0
**Depends on:** 校准画像 + 来自 v1 内测的真实失配数据。

### E7 — 心理画像自动决策

**What:** 推断画像已校准、问题是双向、用户维度强烈偏向一个选项时，自动选择而不发问
（可见注记："Auto-decided via profile. Change with /plan-tune."）。v1
只经显式逐问题偏好自动决策；v2 加画像驱动的自动决策。

**Why:** 心理画像的全部意义。基于用户是谁而非只说过什么的静默、正确默认。

**Pros:** 校准高级用户的无摩擦 skill 调用。时间久了，
gstack 像在读你的心。

**Cons:** 风险最高的延后。错误的自动决策代价高昂。需要对信号映射与校准闸门的极高置信。

**Context:** v1 多样性闸门是 `sample_size >= 20 AND skills_covered >= 3
AND question_ids_covered >= 8 AND days_span >= 7`。v2 必须先证明该闸门真抓得住噪画像再发布。

**Effort:** M（人工：约 3 天 / CC：约 2 小时）
**Priority:** P0
**Depends on:** E1（skill 消费画像）+ 证明校准闸门可信的真实观测数据。

## Browse

### 把侧边栏 agent 击杀限定到会话 PID，而不是 `pkill -f sidebar-agent\.ts`

**What:** `browse/src/server.ts:1193` 的 `shutdown()` 用 `pkill -f sidebar-agent\.ts` 杀侧边栏 agent daemon，它匹配机器上每个侧边栏 agent，不只本服务器 spawn 的那个。换成 PID 跟踪：`cli.ts` spawn 时存侧边栏 agent PID（经状态文件或 env），`shutdown()` 里 `process.kill(pid, 'SIGTERM')`。

**Why:** 跑两个 Conductor worktree（或任何多会话设置）的用户，各有自己的 `$B connect`，关掉一个浏览器窗口……另一个 worktree 的侧边栏 agent 也被杀。爆炸半径早就存在，但 v0.18.1.0 的断连清理修复让它更易触达：现在每次用户关闭都走完整 `shutdown()` 路径，之前用户关闭绕过它。

**Context:** 由 /ship 对 v0.18.1.0 的对抗审查浮出。既有代码，非该修复引入。修复需要把侧边栏 agent PID 从 `cli.ts` spawn 点（约 885 行）传进服务器状态文件，让 `shutdown()` 只瞄准本会话的 agent。相关：`browse/src/cli.ts` 以 `Bun.spawn(...).unref()` spawn 且已捕获 `agentProc.pid`。

**Effort:** S（人工：约 2 小时 / CC：约 15 分钟）
**Priority:** P2
**Depends on:** 无

## Builder Ethos（建造者气质）

### 首次 Search Before Building 介绍

**What:** 加一个 `generateSearchIntro()` 函数（如 `generateLakeIntro()`），首次使用时介绍 Search Before Building 原则，附博客文章链接。

**Why:** Boil the Lake 有一个链接文章并标记 `.completeness-intro-seen` 的介绍流。Search Before Building 应有同样模式以保可发现性。

**Context:** 被可链接的博客文章阻塞。文章存在时，加介绍流与 `.search-intro-seen` 标记文件。模式：gen-skill-docs.ts:176 的 `generateLakeIntro()`。

**Effort:** S
**Priority:** P2
**Depends on:** 关于 Search Before Building 的博客文章

## Chrome DevTools MCP 集成

### 真实 Chrome 会话访问

**What:** 集成 Chrome DevTools MCP，连到用户的真实 Chrome 会话：真 cookie、真状态、无 Playwright 中间人。

**Why:** 现在，有头模式起一个全新 Chromium profile。用户必须手工登录或导入 cookie。Chrome DevTools MCP 连到用户实际的 Chrome……即时访问每个已认证站点。这是 AI agent 浏览器自动化的未来。

**Context:** Google 在 Chrome 146+（2025 年 6 月）发布 Chrome DevTools MCP。它经用户真实浏览器提供截图、控制台消息、性能轨迹、Lighthouse 审计与完整页面交互。gstack 应用它做真实会话访问，同时无头 CI/测试工作流保留 Playwright。

潜在新 skill：
- `/debug-browser`：带 source map 堆栈的 JS 错误追踪
- `/perf-debug`：性能轨迹、Core Web Vitals、网络瀑布

多数用例可取代 `/setup-browser-cookies`，因为用户的真 cookie 本来就在。

**Effort:** L（人工：约 2 周 / CC：约 2 小时）
**Priority:** P0
**Depends on:** Chrome 146+、已装 DevTools MCP 服务器

## Browse

### 把 server.ts 捆进编译二进制

**What:** 彻底消除 `resolveServerScript()` 后备链—把 server.ts 捆进编译的 browse 二进制。

**Why:** 当前后备链（查 cli.ts 旁、查全局安装）脆弱，在 v0.3.2 造成 bug。单一编译二进制更简单可靠。

**Context:** Bun 的 `--compile` flag 可捆绑多个入口点。服务器目前运行时经文件路径查找解析。捆绑它彻底移除解析步骤。

**Effort:** M
**Priority:** P2
**Depends on:** 无

### 会话（隔离浏览器实例）

**What:** 带独立 cookie/存储/历史的隔离浏览器实例，可按名寻址。

**Why:** 支持不同用户角色的并行测试、A/B 测试核验与干净的认证状态管理。

**Context:** 需要 Playwright 浏览器上下文隔离。每个会话有自己的上下文与独立 cookie/localStorage。视频录制（干净上下文生命周期）与认证保险库的前置。

**Effort:** L
**Priority:** P3

### 视频录制

**What:** 把浏览器交互录成视频（开始/停止控制）。

**Why:** QA 报告与 PR 正文里的视频证据。因 `recreateContext()` 销毁页面状态而延后。

**Context:** 干净上下文生命周期需要会话。Playwright 支持每上下文视频录制。PR 内嵌还需要 WebM → GIF 转换。

**Effort:** M
**Priority:** P3
**Depends on:** 会话

### v20 加密格式支持

**What:** 面向未来 Chromium cookie DB 版本（当前 v10）的 AES-256-GCM 支持。

**Why:** 未来 Chromium 版本可能改加密格式。前瞻支持防损坏。

**Effort:** S
**Priority:** P3

### 状态持久化—已发布

~~**What:** 把 cookie + localStorage 存/取为 JSON 文件以复现测试会话。~~

`$B state save/load` 随 v0.12.1.0 发布。V1 只存 cookie + URL（不存 localStorage，先加载后导航会坏）。文件在 `.gstack/browse-states/{name}.json`，权限 0o600。加载替换会话（先关全部页面）。名字净化为 `[a-zA-Z0-9_-]`。

**剩余：** V2 localStorage 支持（需要导航前注入策略）。
**已完成：** v0.12.1.0（2026-03-26）

### 认证保险库

**What:** 按名引用的加密凭证存储。LLM 永远看不见密码。

**Why:** 安全—目前认证凭证流经 LLM 上下文。保险库让秘密离开 AI 视野。

**Effort:** L
**Priority:** P3
**Depends on:** 会话、状态持久化

### Iframe 支持—已发布

~~**What:** 跨 frame 交互的 `frame <sel>` 与 `frame main` 命令。~~

`$B frame` 随 v0.12.1.0 发布。支持 CSS 选择器、@ref、`--name` 与 `--url` 模式匹配。全部读/写/快照命令的执行目标抽象（`getActiveFrameOrPage()`）。导航、标签切换、恢复时清空 frame 上下文。分离 frame 自动恢复。frame 上下文中的仅页面操作（goto、screenshot、viewport）抛清晰错误。

**已完成：** v0.12.1.0（2026-03-26）

### 语义 locator

**What:** `find role/label/text/placeholder/testid` 附带动作。

**Why:** 比 CSS 选择器或 ref 编号更韧性的元素选择。

**Effort:** M
**Priority:** P4

### 设备模拟预设

**What:** 移动/平板测试的 `set device "iPhone 16 Pro"`。

**Why:** 免手工调视口的响应式布局测试。

**Effort:** S
**Priority:** P4

### 网络 mocking/路由

**What:** 拦截、封锁与 mock 网络请求。

**Why:** 测错误态、加载态与离线行为。

**Effort:** M
**Priority:** P4

### 下载处理

**What:** 带路径控制的点击下载。

**Why:** 端到端测文件下载流程。

**Effort:** S
**Priority:** P4

### 内容安全

**What:** `--max-output` 截断、`--allowed-domains` 过滤。

**Why:** 防上下文窗口溢出并把导航限定在安全域。

**Effort:** S
**Priority:** P4

### 流式（WebSocket 实时预览）

**What:** 面向结伴浏览会话的 WebSocket 实时预览。

**Why:** 支持实时协作—人看着 AI 浏览。

**Effort:** L
**Priority:** P4

### 带 Chrome 扩展的有头模式—已发布

`$B connect` 以有头模式启动 Playwright 捆绑的 Chromium 并自动加载 gstack Chrome 扩展。`$B handoff` 现在产出同样结果（扩展 + 侧面板）。侧边栏聊天以 `--chat` flag 把守。

### `$B watch` — 已发布

Claude 以被动只读模式加周期快照观察用户浏览。`$B watch stop` 带小结退出。观察期间变更命令被阻。

### 侧边栏 scout / 文件投递中继—已发布

侧边栏 agent 把结构化消息写进 `.context/sidebar-inbox/`。工作区 agent 经 `$B inbox` 读。消息格式：`{type, timestamp, page, userMessage, sidebarSessionId}`。

### 多 agent 标签隔离

**What:** 两个 Claude 会话连同一浏览器，各操作不同标签。无交叉污染。

**Why:** 同一浏览器内不同标签的并行浏览器会话。

**Context:** 并发有头连接需要标签所有权模型。Playwright 未必干净支持两个持久上下文。需要调查。

**Effort:** L（人工：约 2 周 / CC：约 2 小时）
**Priority:** P3
**Depends on:** 有头模式（已发布）

### 侧边栏 agent 需要 Write 工具 + 更好的错误可见性—已发布

**What:** 侧边栏 agent（`sidebar-agent.ts`）的两个问题：(1) `--allowedTools` 硬编码为 `Bash,Read,Glob,Grep`，缺 `Write`。被要求时 Claude 无法创建文件（如 CSV）。(2) Claude 出错或返回空时，侧边栏 UI 什么都不显示，只有绿点。无错误消息、无"我试过但失败"，什么都没有。

**已完成：** v0.15.4.0（2026-04-04）。Write 工具加入 allowedTools。40+ 个空 catch 块替换为 `[gstack sidebar]`、`[gstack bg]`、`[browse]`、`[sidebar-agent]` 前缀控制台日志，覆盖全部 4 个文件（sidepanel.js、background.js、server.ts、sidebar-agent.ts）。错误占位文字现在红色显示。修了 auth token 过期刷新 bug。

### 侧边栏直接 API 调用（消除 claude -p 启动税）

**What:** 每条侧边栏消息 spawn 一个全新 `claude -p` 进程（约 2-3 秒冷启动开销）。对"click @e24"这太荒唐。直接 Anthropic API 调用可以亚秒。

**Why:** `claude -p` 启动成本是：进程 spawn（约 100ms）+ CLI 初始化（约 500ms-1s）+ API 连接（约 200ms）+ 首 token。模型路由（动作用 Sonnet）有帮助但治不了 CLI 开销。

**Context:** `server.ts:spawnClaude()` 组参数并写队列文件。`sidebar-agent.ts:askClaude()` spawn `claude -p`。换成带工具使用的直接 `fetch('https://api.anthropic.com/...')`。需要 browse 服务器可访问 `ANTHROPIC_API_KEY`。

**Effort:** M（人工：约 1 周 / CC：约 30 分钟）
**Priority:** P2
**Depends on:** 无

### Chrome Web Store 发布

**What:** 把 gstack browse Chrome 扩展发布到 Chrome Web Store 以便安装。

**Why:** 目前经 chrome://extensions 侧载。Web Store 让安装一键化。

**Effort:** S
**Priority:** P4
**Depends on:** Chrome 扩展先经侧载证明价值

### Linux cookie 解密—部分发布

~~**What:** 非 macOS cookie 导入的 GNOME Keyring / kwallet / DPAPI 支持。~~

Linux cookie 导入随 v0.11.11.0（Wave 3）发布。支持 Linux 上带 GNOME Keyring（libsecret）与 "peanuts" 后备的 Chrome、Chromium、Brave、Edge。Windows DPAPI 支持仍延后。

**剩余：** Windows cookie 解密（DPAPI）。需要完整重写—PR #64 有 1346 行且已过期。

**Effort:** L（仅 Windows）
**Priority:** P4
**已完成（Linux）：** v0.11.11.0（2026-03-23）

## Ship

### Train 记录：把红色 train 归因到肇因 PR（GSTA-165 v2 第 6 条）
**What:** 给 merge-train 记录加一个归因字段，让每个红 train 点名肇因 PR（或无、或 infra）。

**Why:** 回退 GSTA-165 D1（只 screen 全量回退 diff）的触发条件是"PR 归因的红 train 在 20 个 train 上超出预测（size 3 约 10%、size 5 约 16%）2 倍"。没有归因字段没人能度量它，默认值就无法凭证据重议。

**Context:** 在 handoffs/GSTA-165/v2-additions.md 第 6 条重述、未指派给 PR。从 `crew/lib/ship-queue-train-record.ts` 的 train 记录与 `train bisect` 写回的内容开始。

自计划延后：/home/user/.capy/drive/captain-gstack-minder/plans/GSTA-165.md

**Effort:** M
**Priority:** P1
**Depends on:** PR #3619

### 前台派发的运行时强制（PreToolUse hook）

**What:** 一个 PreToolUse hook（settings.json），对 gstack 工作流内发起的 Agent 工具调用强制或核验 `run_in_background: false`，让 #497/#2440 bug 类在 Claude Code 上结构上不可能，而不是散文钉住。

**Why:** v1.79.0.0 在散文+测试层修好了这一类（每个同步派发点都带该 flag，由 `test/run-in-background-guidance.test.ts` 钉住），但短语在场钉扎是文件级不是调用级，且真正阻塞的前台调用仍无法被散文打断。运行时强制才是结构性修复；散文指引活不过一个无视它的模型。

**Context:** 该类第三次复发（#497 → #2440 → /ship Step 18 搁浅）。hook 必须限定在 gstack skill 会话（绝不破坏别处合法的后台 Agent 使用）、仅 Claude 宿主（其他宿主从中拿不到任何东西），并镜像 `bin/gstack-settings-hook*` 里既有的 question-preference PreToolUse hook 布线。自 v1.79.0.0 CEO 计划审查登记（方案 C，刻意拆出以留烘焙期）。

**Effort:** M（人工）/ S（CC）
**Priority:** P1
**Depends on:** 无

*优先级由 v1.79.0.0 对抗审查从 P2 升到 P1：spawn 的信任链是 agent 自我断言的（回显存在是因为 agent 敲了 prompt 让它敲的 env 前缀），所以前导之前读到的指令文本能把交互式运行转成全自动。散文关不住；hook 可以。*

### /ship Step 12 测试 harness 应执行真正的模板 bash，而不是重新实现

**What:** `test/ship-version-sync.test.ts` 目前在模板字面量里重新实现 `ship/SKILL.md.tmpl` Step 12 的 bash。模板变更时两侧都要更新—恰是 Step 12 修复想阻止的漂移风险模式，用在我们自己的测试策略上。换成测试时从模板抽取围栏 bash 块并逐字运行的 helper（类似 `skill-parser.ts` 模式）。

**Why:** v1.0.1.0 ship 期间由 Claude 对抗子代理浮出。今天模板回归时测试仍绿，因为错误消息字符串在测试与模板间已经不同。这是等着发生的静默漂移 bug。

**Context:** 修复的测试文件在 `test/ship-version-sync.test.ts`（自 garrytan/ship-version-sync 分出）。从 skill md 抽取的既有先例在 `test/helpers/skill-parser.ts`。模式：读模板、从 `## Step 12` 切到下一个 `---`、grep 围栏 bash、带替换 fixture 喂给 `/bin/bash`。

**Effort:** S（人工：约 2 小时 / CC：约 30 分钟）
**Priority:** P2
**Depends on:** 无。

### /ship Step 12 的 BASE_VERSION 在 git show 失败时静默回退 0.0.0.0

**What:** `BASE_VERSION=$(git show origin/<base>:VERSION 2>/dev/null || echo "0.0.0.0")` 在任何失败模式—detached HEAD、无 origin、离线、基分支改名—下静默默认 `0.0.0.0`。这些状态下真实漂移可能被误分类或以错误值静默修复。区分"origin/<base> 不可达"与"origin/<base>:VERSION 不存在"，对前者大声失败。

**Why:** v1.0.1.0 ship 期间由 Claude 对抗子代理标记为 CRITICAL（置信 8/10）。实践风险低，因为 `/ship` Step 3 在 Step 12 之前已经 fetch origin—任何可达性失败远在代码运行前就让 Step 3 中止。仍是纵深防御：有人在完整 /ship 管线之外调用 Step 12 bash（如经独立 helper）时，后备掩盖真问题。

**Context:** 修法：包一层 `git rev-parse --verify origin/<base>` 探测；失败就报错而不是默认。触碰 `ship/SKILL.md.tmpl` Step 12 幂等块（约 409 行）。测试需要 `git show` 失败的用例。

**Effort:** S（人工：约 1 小时 / CC：约 15 分钟）
**Priority:** P3
**Depends on:** 无。

### /land-and-deploy 的 GitLab 支持

**What:** 给 `/land-and-deploy` skill 加 GitLab MR 合并 + CI 轮询支持。当前在 15+ 处使用 `gh pr view`、`gh pr checks`、`gh pr merge` 与 `gh run list/view`—每处都需要用 `glab ci status`、`glab mr merge` 等的 GitLab 条件路径。

**Why:** 没有它，GitLab 用户能 `/ship`（建 MR）但不能 `/land-and-deploy`（合并 + 核验）。补完 GitLab 故事的端到端。

**Context:** `/retro`、`/ship` 与 `/document-release` 已经经多平台 `BASE_BRANCH_DETECT` resolver 支持 GitLab。`/land-and-deploy` 有更深的 GitHub 专属语义（合并队列、经 `gh pr checks` 的必需检查、部署 workflow 轮询），在 GitLab 上形态不同。`glab` CLI（v1.90.0）支持 `glab mr merge`、`glab ci status`、`glab ci view` 但输出格式不同且无合并队列概念。

**Effort:** L
**Priority:** P2
**Depends on:** 无（BASE_BRANCH_DETECT 多平台 resolver 已完成）

### 多 commit CHANGELOG 完整性 eval

**What:** 加一个周期 E2E eval：建一个带 5+ commit、横跨 3+ 主题（特性、清理、基建）的分支，运行 /ship 的 Step 5 CHANGELOG 生成，核验 CHANGELOG 提到全部主题。

**Why:** v0.11.22 修的 bug（garrytan/ship-full-commit-coverage）显示 /ship 的 CHANGELOG 生成偏向长分支上的近期 commit。prompt 修复加了交叉核对，但没测试演练多 commit 失败形态。既有 `ship-local-workflow` E2E 只用单 commit 分支。

**Context:** 会是 `periodic` 级测试（每次运行约 $4，非确定，因为测 LLM 指令遵循）。Setup：建裸 remote、克隆、在特性分支加横跨不同主题的 5+ commit、经 `claude -p` 跑 Step 5、核验 CHANGELOG 输出覆盖全部主题。模式：`test/skill-e2e-workflow.test.ts` 的 `ship-local-workflow`。

**Effort:** M
**Priority:** P3
**Depends on:** 无

### Ship 日志—/ship 运行的持久记录

**What:** 每次 /ship 运行结束时向 `.gstack/ship-log.json` 追加结构化 JSON 条目（版本、日期、分支、PR URL、审查发现、Greptile 统计、完成的 todo、测试结果）。

**Why:** /retro 没有发布速度的结构化数据。ship 日志支持：每周 PR 数趋势、审查发现率、Greptile 信号随时间、测试套件增长。

**Context:** /retro 已读 greptile-history.md—同一模式。eval 持久化（eval-store.ts）显示 JSON 追加模式在代码库里存在。ship 模板里约 15 行。

**Effort:** S
**Priority:** P2
**Depends on:** 无


### PR 正文里的截图视觉核验

**What:** /ship Step 7.5：push 后截关键页面，嵌入 PR 正文。

**Why:** PR 里的视觉证据。审查者不本地部署也能看到改了什么。

**Context:** Phase 3.6 的一部分。图像托管需要 S3 上传。

**Effort:** M
**Priority:** P2
**Depends on:** /setup-gstack-upload

## Review

### PR 行内标注

**What:** /ship 与 /review 用 `gh api` 在具体 file:line 处发行内审查评论。

**Why:** 行级标注比顶层评论更可执行。PR 线程变成 Greptile、Claude 与人类审查者之间的逐行对话。

**Context:** GitHub 经 `gh api repos/$REPO/pulls/$PR/reviews` 支持行内审查评论。与 Phase 3.6 视觉标注天然搭配。

**Effort:** S
**Priority:** P2
**Depends on:** 无

### Greptile 训练反馈导出

**What:** 把 greptile-history.md 聚合为误报模式的机器可读 JSON 小结，可导出给 Greptile 团队做模型改进。

**Why:** 闭合反馈环—Greptile 可用 FP 数据停止在你的代码库上犯同样的错。

**Context:** 原是 P3 Future Idea。greptile-history.md 数据基建存在后升为 P2。信号数据已在收集；这只是让它可导出。约 40 行。

**Effort:** S
**Priority:** P2
**Depends on:** FP 数据积累够（10+ 条）

### 带标注截图的视觉审查

**What:** /review Step 4.5：浏览 PR 的预览部署、变更页面的标注截图、对照生产、查响应式布局、核验无障碍树。

**Why:** 视觉 diff 抓住代码审查错过的布局回归。

**Context:** Phase 3.6 的一部分。图像托管需要 S3 上传。

**Effort:** M
**Priority:** P2
**Depends on:** /setup-gstack-upload

## QA

### QA 趋势跟踪

**What:** 随时间对比 baseline.json，检测 QA 运行间的回归。

**Why:** 发现质量趋势—应用在变好还是变坏？

**Context:** QA 已写结构化报告。这加跨运行对比。

**Effort:** S
**Priority:** P2

### CI/CD QA 集成

**What:** `/qa` 作 GitHub Action 步骤，健康分下降则挂 PR。

**Why:** CI 中的自动质量闸门。合并前抓回归。

**Effort:** M
**Priority:** P2

### 智能默认 QA 档

**What:** 跑几次之后，从 index.md 查用户惯常的档位选择，跳过 AskUserQuestion。

**Why:** 减少回头客的摩擦。

**Effort:** S
**Priority:** P2

### 无障碍审计模式

**What:** 聚焦无障碍测试的 `--a11y` flag。

**Why:** 通用 QA 检查清单之外的专门无障碍测试。

**Effort:** S
**Priority:** P3

### 非 GitHub 提供方的 CI/CD 生成

**What:** 扩展 CI/CD 引导以生成 GitLab CI（`.gitlab-ci.yml`）、CircleCI（`.circleci/config.yml`）与 Bitrise 管线。

**Why:** 不是所有项目都用 GitHub Actions。通用 CI/CD 引导让测试引导对所有人可用。

**Context:** v1 只带 GitHub Actions。检测逻辑已检查 `.gitlab-ci.yml`、`.circleci/`、`bitrise.yml` 并附信息性说明跳过。每个提供方需要在 `generateTestBootstrap()` 里约 20 行模板文字。

**Effort:** M
**Priority:** P3
**Depends on:** 测试引导（已发布）

### 把弱测试（★）自动升级为强测试（★★★）

**What:** Step 7 覆盖审计发现既有 ★ 级测试（冒烟/琐碎断言）时，生成测边界情况与错误路径的改进版本。

**Why:** 很多代码库的测试技术上存在但抓不住真 bug—`expect(component).toBeDefined()` 不是在测行为。升级这些能闭合"有测试"与"有好测试"之间的差距。

**Context:** 需要测试覆盖审计的质量评分量规。改既有测试文件比建新文件风险更高—需要仔细 diff 确保升级后的测试仍通过。考虑建伴生测试文件而非改原文件。

**Effort:** M
**Priority:** P3
**Depends on:** 测试质量评分（已发布）

## Retro

### 部署健康跟踪（retro + browse）

**What:** 截生产状态、查性能指标（页面加载时间）、数关键页面的控制台错误、在 retro 窗口内跟踪趋势。

**Why:** Retro 应在代码指标之外包含生产健康。

**Context:** 需要 browse 集成。截图 + 指标喂进 retro 输出。

**Effort:** L
**Priority:** P3
**Depends on:** Browse 会话

## 基础设施（Infrastructure）

### /setup-gstack-upload skill（S3 桶）

**What:** 配置图像托管的 S3 桶。视觉 PR 标注的一次性设置。

**Why:** /ship 与 /review 视觉 PR 标注的前置。

**Effort:** M
**Priority:** P2

### gstack-upload helper

**What:** `browse/bin/gstack-upload` — 上传文件到 S3，返回公开 URL。

**Why:** 所有需要在 PR 内嵌图像的 skill 共用的工具。

**Effort:** S
**Priority:** P2
**Depends on:** /setup-gstack-upload

### WebM 转 GIF

**What:** 基于 ffmpeg 的 WebM → GIF 转换，供 PR 里的视频证据。

**Why:** GitHub PR 正文渲染 GIF 不渲染 WebM。视频录制证据需要。

**Effort:** S
**Priority:** P3
**Depends on:** 视频录制



### 把 worktree 隔离扩展到 Claude E2E 测试

**What:** 给 `runSkillTest()` 加 `useWorktree?: boolean` 选项，让任何 Claude E2E 测试可选择 worktree 模式获得完整仓库上下文而非 tmpdir fixture。

**Why:** 一些 Claude E2E 测试（review-sql-injection）造最小假仓库，但带完整仓库上下文会产出更真实的结果。基建存在（e2e-helpers.ts 的 `describeWithWorktree()`）—本条把它扩展到 session-runner 层。

**Context:** WorktreeManager 随 v0.11.12.0 发布。当前只有 Gemini/Codex 测试用 worktree。Claude 测试用埋 bug 的 fixture 仓库，对其目的而言正确，但想要真实仓库上下文的新测试今天就能用 `describeWithWorktree()`。本 TODO 是让它经 `runSkillTest()` 上的 flag 更容易。

**Effort:** M（人工：约 2 天 / CC：约 20 分钟）
**Priority:** P3
**Depends on:** worktree 隔离（v0.11.12.0 发布）

### E2E 模型钉扎—已发布

~~**What:** 把 E2E 测试钉到 claude-sonnet-4-6 省成本，为 flaky LLM 响应加 retry:2。~~

已发布：结构测试（约 30 个）默认模型改为 Sonnet，质量测试（约 10 个）保留 Opus。加 `--retry 2`。`EVALS_MODEL` 环境变量覆盖。加 `test:e2e:fast` 档。eval-store 加限速 telemetry（first_response_ms、max_inter_turn_ms）与 wall_clock_ms 跟踪。

### Eval web 仪表盘

**What:** `bun run eval:dashboard` 起本地 HTML 带图表：成本趋势、检出率、通过/失败历史。

**Why:** 发现趋势时可视化图表优于 CLI。

**Context:** 读 `~/.gstack-dev/evals/*.json`。约 200 行 HTML + 经 Bun HTTP 服务器的 chart.js。

**Effort:** M
**Priority:** P3
**Depends on:** Eval 持久化（v0.3.6 发布）

### CI/CD QA 质量闸门

**What:** 把 `/qa` 作为 GitHub Action 步骤运行，健康分跌破阈值则挂 PR。

**Why:** 自动质量闸门在合并前抓回归。目前 QA 手动—CI 集成让它成为标准工作流的一部分。

**Context:** 需要 CI 里有可用的无头 browse 二进制。`/qa` skill 已产出带健康分的 `baseline.json`—CI 步骤对照 main 分支基线并在分数下降时失败。CI 需要 `ANTHROPIC_API_KEY` secret，因为 `/qa` 用 Claude。

**Effort:** M
**Priority:** P2
**Depends on:** 无

### 跨平台 URL 打开 helper

**What:** `gstack-open-url` helper 脚本—检测平台，用 `open`（macOS）或 `xdg-open`（Linux）。

**Why:** 首次完整性原则介绍用 macOS `open` 打开文章。gstack 哪天支持 Linux 就静默失败。

**Effort:** S（人工：约 30 分钟 / CC：约 2 分钟）
**Priority:** P4
**Depends on:** 无

### 基于 CDP 的 DOM 变更检测防 ref 过期

**What:** 用 Chrome DevTools Protocol 的 `DOM.documentUpdated` / MutationObserver 事件在 DOM 变化时主动作废过期 ref，无需显式 `snapshot` 调用。

**Why:** 现行 ref 过期检测（异步 count() 检查）只在动作时刻抓过期 ref。CDP 变更检测会在 ref 过期时主动警告，对 SPA 重渲染彻底免去 5 秒超时。

**Context:** ref 过期修复的第 1+2 部分（RefEntry 元数据 + 经 count() 的急切校验）已发布。这是第 3 部分—最有野心的一块。需要 Playwright 旁的 CDP 会话、MutationObserver 桥，以及小心调优避免每次 DOM 变更的开销。

**Effort:** L
**Priority:** P3
**Depends on:** ref 过期第 1+2 部分（已发布）

## Office Hours / Design

### 设计文档 → Supabase 团队库同步

**What:** 把设计文档（`*-design-*.md`）加进 Supabase 同步管线，与测试计划、retro 快照、QA 报告并列。

**Why:** 规模化的跨团队设计发现。本地 `~/.gstack/projects/$SLUG/` 的关键词 grep 发现对同机用户现在可用，但 Supabase 同步让它在全团队工作。重复点子浮现，人人看见探索过什么。

**Context:** /office-hours 把设计文档写进 `~/.gstack/projects/$SLUG/`。团队库已同步测试计划、retro 快照、QA 报告。设计文档同一模式—加个同步适配器即可。

**Effort:** S
**Priority:** P2
**Depends on:** `garrytan/team-supabase-store` 分支落上 main

### /yc-prep skill

**What:** 在 /office-hours 识别出强创始人信号后帮创始人准备 YC 申请的 skill。从设计文档拉料、组织 YC 申请问题的答案、跑模拟面试。

**Why:** 闭环。/office-hours 识别创始人，/yc-prep 帮他们好好申请。设计文档已含 YC 申请的大部分原料。

**Effort:** M（人工：约 2 周 / CC：约 2 小时）
**Priority:** P2
**Depends on:** office-hours 创始人发现引擎先发布

## Design Review（设计审查）

### /plan-design-review + /qa-design-review + /design-consultation — 已发布

以 main 上的 v0.5.0 发布。含 `/plan-design-review`（仅报告设计审计）、`/qa-design-review`（审计 + 修复循环）与 `/design-consultation`（交互式 DESIGN.md 创建）。`{{DESIGN_METHODOLOGY}}` resolver 提供共享的 80 项设计审计清单。

### /plan-eng-review 中的设计外部声音

**What:** 把并行双声音模式（Codex + Claude 子代理）扩展到 /plan-eng-review 的架构审查小节。

**Why:** 设计滩头（v0.11.3.0）证明跨模型共识对主观审查可行。架构审查在权衡决策上有类似主观性。

**Context:** 依赖设计滩头的学习。若 litmus 评分卡格式证明有用，为架构维度（耦合、扩展、可逆性）改造它。

**Effort:** S
**Priority:** P3
**Depends on:** 设计外部声音已发布（v0.11.3.0）

### /qa 视觉回归检测中的外部声音

**What:** 给 /qa 加 Codex 设计声音，在 bug 修复核验期间检测视觉回归。

**Why:** 修 bug 时，修复可能引入代码级检查错过的视觉回归。Codex 可在复测时标记"修复弄坏了响应式布局"。

**Context:** 依赖 /qa 有设计意识。当前 /qa 聚焦功能测试。

**Effort:** M
**Priority:** P3
**Depends on:** 设计外部声音已发布（v0.11.3.0）

## Document-Release（文档发布）

### spawn 会话的自动选择对 /plan-tune 不可见

**What:** 把 spawn 会话（OPENCLAW_SESSION 或 GSTACK_SESSION_KIND=spawned）自动选择的决策捕获进 `gstack-question-log`，让 `/plan-tune` 学习看得见它们。

**Why:** spawn 会话中模型从不调 AskUserQuestion（按 spawn 会话块自动选推荐项），PostToolUse 捕获 hook 永不触发、也从不记录散文简报—/ship Step 18 document-release 子代理里做的每个闸门决策都缺席问题调优语料。

**Context:** #2733 让 spawn 会话从 Claude Code 子代理可达（每个 Conductor 托管的 /ship 现在产出一个）。子代理在 JSON 契约的 `decisions` 数组报告自动选择（ship 控制台用户可见），但没有任何东西把它们写进 `~/.gstack/` 问题分析。从 `bin/gstack-skill-start` 的 spawn 会话指令块开始—加一句"用 bin/gstack-question-log 记录每个自动选择的决策"与一个区分自动选择与人工回答的 `source` 值，让调优绝不把机器选择当人类选择训练。

**Effort:** S
**Priority:** P3
**Depends on:** #2733 修复（GSTACK_SESSION_KIND=spawned 标记）落地。

### 把派发钉扎 + E2E 模式应用到 /land-and-deploy → /canary

**What:** 与 ship→document-release 得到的同样处理：在
骨架决策点点名交接，用 carve-guards 锚 + 免费
绊线钉住，用 toolCalls-assert E2E 证明。

**Why:** 同一失败类—carve 或改词可把
canary 交接静默搁浅在常载骨架之外，今天没东西测它。

**Context:** 模型文件：`test/ship-document-release-dispatch.test.ts`（免费
钉扎）与 `test/skill-e2e-ship-docsync.test.ts`（派发 E2E，闸门级）。

**Effort:** M（人工）→ S（CC+gstack）
**Priority:** P3
**Depends on:** 无

### CI 闸门车道空心覆盖削减（evals.yml 矩阵）

**What:** `test/evals-workflow-matrix.test.ts`（v1.70.1.0 加入）对两个
既有 CI 覆盖洞设棘轮；削掉它们。(1) 八个托管闸门的测试
文件没有 `evals.yml` 矩阵行，CI 从不运行它们
（测试里的 `KNOWN_MATRIX_GAPS` 枚举了它们— notably plan-mode 与
finding-floor 冒烟及 AUQ 格式合规闸门）。(2) 四个矩阵行
指向整文件 tier 门控文件却不设行 `tier:` 属性，`EVALS_TIER`
未导出时这些套件自我跳过：`codex-e2e` 在每个 PR 上
跑零测试并报绿（残留行；周期 cron
车道拥有它们—考虑删行），`e2e-pty-plan-smoke` 花
约 7 分钟 setup 然后跳过每个 describe（文件采用 `describeE2ETier('gate')` 后空心绿—在行上设 `tier: gate` 重激活，
确认冒烟仍通过之后）。

**Why:** "gate 档阻塞合并"对这些文件静默为假。每个修复
都是刻意的成本/flake 决策（每个 PR 激活付费套件），因此枚举而非顺手修。机制已存在：
逐行 `tier:` 属性，Run 步骤导出为 `EVALS_TIER`。

**Context:** 2026-08-26 在 PR #2700 加 `ship-docsync` 行时发现。
修法 = 加/调矩阵行，然后删除对应削减条目
（绊线对过期条目失败，清理被强制）。

**Effort:** 每文件 S（机械）+ 各一次 burn-in 运行确认绿
**Priority:** P2
**Depends on:** 无

### 周期付费测试分片普查距离 detach 超时下限只差一个未闸文件

**What:** 周期级的分片普查是 67 文件—距 68 文件（17×4）上限只差一个未闸槽位。下一个不带整文件 `describeE2ETier` 自闸的付费 `skill-e2e-*` 文件到达 68（仍 17 波，下限
32,130s ≤ 32,400s—通过）；第二个未闸文件触发 18 波 → 34,020s
下限 > 配置的 32,400s detach 超时，
`test/eval-detach-timeout-floor.test.ts` 以一条费解消息失败。

**Why:** 加第二个未闸周期 E2E 的人会得到与变更无关的下限失败。修法选项：调高周期 detach 超时，或在全部付费文件强制整文件 tier 自闸（把它们从 tier 对齐仅警告桶升级为硬不变量，附带—恢复 tierless `bun run test:evals` 覆盖决策为仅 diff 选择）。

**Context:** `scripts/test-paid-shards.ts` 的 `classifyPaidTestFile` 数两个 tier 的未闸文件；`ship-docsync` 特意以 diff 选择组合 `describeE2ETier('gate')` 以避免吃掉最后一个空闲槽位。

**Effort:** S
**Priority:** P3
**Depends on:** 无

### `{{DOC_VOICE}}` 共享 resolver

**What:** 在 gen-skill-docs.ts 建一个编码 gstack 声音指南（友好、面向用户、收益先行）的占位符 resolver。注入 /ship Step 5、/document-release Step 5，并从 CLAUDE.md 引用。

**Why:** DRY —声音规则现内联在 3 处（CLAUDE.md CHANGELOG 风格小节、/ship Step 5、/document-release Step 5）。声音演化时三处漂移。

**Context:** 与 `{{QA_METHODOLOGY}}` 同一模式—共享块注入多个模板防漂移。gen-skill-docs.ts 约 20 行。

**Effort:** S
**Priority:** P2
**Depends on:** 无

## Ship 置信度仪表盘（Ship Confidence Dashboard）

### 智能审查相关性检测—部分发布

~~**What:** 按分支变更自动检测 4 个审查中哪些相关（无 CSS/视图变更跳过设计审查，仅计划跳过代码审查）。~~

`bin/gstack-diff-scope` 已发布—把 diff 归类为 SCOPE_FRONTEND、SCOPE_BACKEND、SCOPE_PROMPTS、SCOPE_TESTS、SCOPE_DOCS、SCOPE_CONFIG。design-review-lite 用于无前端文件变更时跳过。条件行显示的仪表盘集成是后续。

**剩余：** 仪表盘条件行显示（SCOPE_FRONTEND=false 时隐藏 "Design Review: NOT YET RUN"）。扩展到 Eng Review（仅文档跳过）与 CEO Review（仅配置跳过）。

**Effort:** S
**Priority:** P3
**Depends on:** gstack-diff-scope（已发布）


## 完整性（Completeness）

### 完整性指标仪表盘

**What:** 跟踪跨 gstack 会话 Claude 选完整选项 vs 捷径的频率。聚合成展示完整性随时间趋势的仪表盘。

**Why:** 没有度量就不知道完整性原则是否起效。可浮现模式（如某些 skill 仍偏捷径）。

**Context:** 需要记录选择（如 AskUserQuestion 解决时追加 JSONL）、解析并展示趋势。与 eval 持久化类似模式。

**Effort:** M（人工）/ S（CC）
**Priority:** P3
**Depends on:** Boil the Lake 已发布（v0.6.1）

## 安全与可观测性（Safety & Observability）

### 按需 hook skill（/careful、/freeze、/guard）—已发布

~~**What:** 三个用 Claude Code 会话级 PreToolUse hook 按需加安全护栏的新 skill。~~

以 `/careful`、`/freeze`、`/guard` 与 `/unfreeze` 随 v0.6.5 发布。含 hook 触发率 telemetry（仅模式名，无命令内容）与行内 skill 激活 telemetry。

### Skill 使用 telemetry—已发布

~~**What:** 跟踪哪些 skill 被调用、多频繁、来自哪个仓库。~~

随 v0.6.5 发布。gen-skill-docs.ts 的 TemplateContext 把 skill 名烤进前导 telemetry 行。查询用分析 CLI（`bun run analytics`）。/retro 集成展示本周所用 skill。

## 上下文智能（Context Intelligence）

### 上下文恢复前导

**What:** 前导加约 10 行散文，告诉 agent 在压缩或上下文退化后重读 gstack 制品（CEO 计划、设计审查、eng 审查、检查点）。

**Why:** gstack skill 产出有价值的制品存于 `~/.gstack/projects/$SLUG/`。Claude 的自动压缩触发时，它保留一份通用小结但不知道这些制品存在。塑造当前工作的计划与审查静默从上下文消失，尽管还在磁盘上。这是 Claude Code 生态里没人在解的问题，因为没人有 gstack 的制品架构。

**Context:** 灵感来自 Anthropic 面向长时运行 agent 的 `claude-progress.txt` 模式。也受 claude-mem 的"渐进披露"方法启发。更广愿景见 `docs/designs/SESSION_INTELLIGENCE.md`。CEO 计划：`~/.gstack/projects/garrytan-gstack/ceo-plans/2026-03-31-session-intelligence-layer.md`。

**Effort:** S（人工：约 30 分钟 / CC：约 5 分钟）
**Priority:** P1
**Depends on:** 无
**Key files:** `scripts/resolvers/preamble.ts`

### 会话时间线

**What:** 每次 skill 运行后向 `~/.gstack/projects/$SLUG/timeline.jsonl` 追加一行 JSONL 条目（时间戳、skill、分支、结果）。`/retro` 渲染时间线。

**Why:** 让 AI 辅助工作历史可见。`/retro` 能显示"本周：3 次 /review、2 次 /ship、1 次 /investigate"。为会话智能架构提供可观测层。

**Effort:** S（人工：约 1 小时 / CC：约 5 分钟）
**Priority:** P1
**Depends on:** 无
**Key files:** `scripts/resolvers/preamble.ts`、`retro/SKILL.md.tmpl`

### 跨会话上下文注入

**What:** 新 gstack 会话在带近期检查点或计划的分支上启动时，前导打印一行小结："上次会话：实现 JWT 认证，5 个任务完成 3 个。"agent 在读任何文件之前知道你上次在哪。

**Why:** Claude 每次会话全新开始。这一行立即定向 agent。类似 claude-mem 的 SessionStart hook 模式但更简单且集成。

**Effort:** S（人工：约 2 小时 / CC：约 10 分钟）
**Priority:** P2
**Depends on:** 上下文恢复前导

### /checkpoint skill

**What:** 手动快照当前工作状态的 skill：在做什么为什么、正在编辑哪些文件、做过的决策（及理由）、完成 vs 剩余、关键类型/签名。存到 `~/.gstack/projects/$SLUG/checkpoints/<timestamp>.md`。

**Why:** 离开长会话前、已知复杂可能触发压缩的操作前、向另一 agent/工作区交接上下文时、或几天后回到项目时有用。

**Effort:** M（人工：约 1 周 / CC：约 30 分钟）
**Priority:** P2
**Depends on:** 上下文恢复前导
**Key files:** 新 `checkpoint/SKILL.md.tmpl`、`scripts/gen-skill-docs.ts`

### 会话智能层设计文档

**What:** 写 `docs/designs/SESSION_INTELLIGENCE.md` 描述架构愿景：gstack 作为扛过 Claude 短命上下文的持久大脑。每个 skill 写 `~/.gstack/projects/$SLUG/`，前导重读，`/retro` 汇总。

**Why:** 把上下文恢复、健康、检查点与时间线特性连成连贯架构。生态里没人在建这个。

**Effort:** S（人工：约 2 小时 / CC：约 15 分钟）
**Priority:** P1
**Depends on:** 无

## 健康（Health）

### /health — 项目健康仪表盘

**What:** 运行类型检查、lint、测试套件与死代码扫描的 skill，然后报告 0-10 综合健康分并按类别分解。在 `~/.gstack/health/<project-slug>/` 随时间跟踪以发现趋势。可选集成 CodeScene MCP 做更深的复杂度/内聚/耦合分析。

**Why:** 开工前没有快速了解"代码库状态"的办法。CodeScene 同行评审研究显示 AI 生成代码使静态分析警告增 30%、代码复杂度增 41%、变更失败率增 30%。用户需要护栏。像 `/qa` 但对象是代码质量而非浏览器行为。

**Context:** 读 CLAUDE.md 拿项目专属命令（平台无关原则）。并行跑检查。`/retro` 可从健康历史拉趋势迷你图。

**Effort:** M（人工：约 1 周 / CC：约 30 分钟）
**Priority:** P1
**Depends on:** 无
**Key files:** 新 `health/SKILL.md.tmpl`、`scripts/gen-skill-docs.ts`

### /health 作 /ship 闸门

**What:** 健康分存在且跌破可配置阈值时，`/ship` 在建 PR 前警告："本分支健康分从 8/10 跌到 5/10—3 条新 lint 警告、1 个测试失败。照发吗？"

**Why:** 防止发布劣化代码的质量闸门。阈值可配置，不用 `/health` 的团队不受阻。

**Effort:** S（人工：约 1 小时 / CC：约 5 分钟）
**Priority:** P2
**Depends on:** /health skill

## Swarm（集群）

### Swarm 原语—可复用多 agent 派发

**What:** 把 Review Army 的派发模式抽成可复用 resolver（`scripts/resolvers/swarm.ts`）。接进 `/ship` 做并行 ship 前检查（类型检查 + lint + 测试在并行子代理）。开放给 `/qa`、`/investigate`、`/health`。

**Why:** Review Army 证明并行子代理效果极佳（5 agent = 835K token 工作记忆对 1 个的 167K）。模式锁在 `review-army.ts` 里。其他 skill 也需要。Claude Code Agent Teams（官方，2026 年 2 月）验证了领队委托专家的模式。Gartner：多 agent 咨询一年激增 1,445%。

**Context:** 从 /ship 具体用例开始。等 2+ 消费者揭示真正需要的配置参数后再抽共享部分。避免过早抽象。可借既有 WorktreeManager 做隔离。

**Effort:** L（人工：约 2 周 / CC：约 2 小时）
**Priority:** P2
**Depends on:** 无
**Key files:** `scripts/resolvers/review-army.ts`、新 `scripts/resolvers/swarm.ts`、`ship/SKILL.md.tmpl`、`lib/worktree.ts`

## 重构（Refactoring）

### /refactor-prep — 重构前 token 卫生

**What:** 检测项目语言/框架、运行相应死代码检测（TS/JS 用 knip/ts-prune、Python 用 vulture/autoflake、Go 用 staticcheck/deadcode、Rust 用 cargo udeps）、剥离死 import/导出/props/console.log、单独提交清理的 skill。

**Why:** 脏代码库加速上下文压缩。死 import、未用导出与孤儿代码吃掉的 token 对重构中途触发压缩"无贡献却全能"。先清理买回 20%+ 上下文预算。报告移除行数与预估 token 节省。

**Effort:** M（人工：约 1 周 / CC：约 30 分钟）
**Priority:** P2
**Depends on:** 无
**Key files:** 新 `refactor-prep/SKILL.md.tmpl`、`scripts/gen-skill-docs.ts`

## Factory Droid

### 面向 Factory Droid 的 Browse MCP 服务器

**What:** 把 gstack 的 browse 二进制与关键工作流暴露为 Factory Droid 原生连接的 MCP 服务器。Factory 用户运行 /mcp、加 gstack 服务器，把 browse、QA 与审查能力拿成 Factory 工具。

**Why:** Factory 注册表已支持 40+ MCP 服务器。把 gstack browse 二进制列进去是分发动作。没人有真正的编译浏览器二进制作 MCP 工具。这是让 gstack 在 Factory Droid 上独有价值的东西。

**Context:** 选项 A（--host factory 兼容 shim）先随 v0.13.4.0 发布。选项 B 是提供更深集成的后续。browse 二进制已是无状态 CLI，包成 MCP 服务器很直接（stdin/stdout JSON-RPC）。每条 browse 命令变成一个 MCP 工具。

**Effort:** L（人工：约 1 周 / CC：约 5 小时）
**Priority:** P1
**Depends on:** --host factory（选项 A，v0.13.4.0 发布）

### 跨 agent 兼容的 .agent/skills/ 双输出

**What:** Factory 也从 `<repo>/.agent/skills/` 读，作为跨 agent 兼容路径。可在 `.factory/skills/` 之外也输出到那里，触达使用 `.agent` 约定的其他 agent。

**Why:** Factory 之外的多个 AI agent 可能采用 `.agent/skills/` 约定。也输出到那里是免费兼容。

**Effort:** S
**Priority:** P3
**Depends on:** --host factory

### skill 旁的自定义 Droid 定义

**What:** Factory 有"自定义 droid"（带工具限制、模型选择、自主级 的子代理）。可在 skill 旁发布 `gstack-qa.md` droid 配置，把工具限定为只读 + 执行保安全。

**Why:** 更深的 Factory 集成。droid 配置让 Factory 用户更紧地控制 gstack skill 能做什么。

**Effort:** M
**Priority:** P3
**Depends on:** --host factory

## GStack Browser

### 反 bot 隐身：Playwright CDP 补丁（rebrowser 式）

**What:** 写一个 postinstall 脚本给 Playwright 的 CDP 层打补丁：抑制 `Runtime.enable`、用 `addBinding` 做上下文 ID 发现，同 rebrowser-patches 的做法。消除 `navigator.webdriver`、`cdc_` 标记等 Google 之类站点用来检测自动化的 CDP 残留。

**Why:** 截至 v1.58.3.0 我们的 JS 层隐身是"Layer C"—常开 `navigator.webdriver` 遮蔽 + `window.chrome.*` 形状 + `Notification.permission`/Permissions 对齐 + 每安装 `hardwareConcurrency`/`deviceMemory` + `Function.prototype.toString` 代理 + 自动化全局清扫 + ChromeDriver `cdc_`/`__webdriver` 清理（仍不伪造 plugins/languages，因为现代指纹器对不一致伪造的惩罚重于对承认默认的惩罚）。它关掉多数可被 JS 观测的特征，但 Google 仍触发验证码，因为最深的检测在 CDP 协议层，页面世界 init 脚本够不到。rebrowser-patches 证明 CDP 路线可行但其补丁针对 Playwright 1.52.0、不适用于我们的 1.58.2。我们需要自己的补丁器，用字符串匹配而非行号 diff。6 个文件共约 200 行补丁。（Layer C 的 toString 代理仍有 descriptor/Reflect.ownKeys 面；经 CDP 抑制或 Chromium fork 把伪造推进原生代码会让 JS 层过时。）

**Context:** rebrowser-patches 源码全析：给
`playwright-core/lib/server/` 的 6 个文件打补丁（crConnection.js、crDevTools.js、crPage.js、crServiceWorker.js、frames.js、page.js）。关键技术：抑制 `Runtime.enable`（主 CDP 检测向量），用 `Runtime.addBinding` + `CustomEvent` 技巧不经它发现执行上下文 ID。我们的扩展经 Chrome 扩展 API 而非 CDP Runtime 通信，应不受影响。写核验的 E2E 测试：(1) 扩展仍加载并连接，(2) Google.com 无验证码加载，(3) 侧边栏聊天仍工作。

**Effort:** L（人工：约 2 周 / CC：约 3 小时）
**Priority:** P1
**Depends on:** 无

### Chromium fork（CDP 补丁的长期替代）

**What:** 维护一个反 bot 隐身、GStack Browser 品牌与原生侧边栏支持都在源码里的 Chromium fork，而非运行时 monkey-patch。

**Why:** CDP 补丁脆弱。每次 Playwright 升级都坏，且以脆弱字符串匹配目标编译后 JS。正经 fork 意味着：(1) 隐身是永久的不是补的，(2) 品牌是原生的（启动时不搞 plist），(3) 原生侧边栏替换扩展（V0 路线图 Phase 4），(4) 内部页面用自定义协议（gstack://）。Brave、Arc、Vivaldi 这些公司以小团队维护 Chromium fork。有 CC，跟上上游的 rebase 维护可大幅自动化。

**Context:** V0 设计文档的触发标准：扩展侧面板成为瓶颈时、反 bot 补丁需要比 CDP 更深时、或原生 UI 集成（侧边栏、状态栏）无法经扩展完成时 fork。Chromium 构建在 32 核机器约 4 小时并产出约 50GB 构建产物。CI 需要专门构建基建。全析见 `docs/designs/GSTACK_BROWSER_V0.md` Phase 5。

**Effort:** XL（人工：约 1 季度 / CC：约 2-3 周专注工作）
**Priority:** P2
**Depends on:** CDP 补丁先证明反 bot 隐身的价值

## /spec 后续事项（自 v1.47.0.0 经 /plan-ceo-review SCOPE EXPANSION 延后）

### P2: `/spec --epic` 模式（父 issue + 子 issue + 依赖图）

**Priority:** P2

**What:** 加 `--epic` flag，产出 Epic issue（父）加 N 个带显式依赖图与拓扑序的子 issue。发出多个 `gh issue create` 调用，子 body 带父链接。

**Why:** 多周计划常跨 3-5 份共享上下文但顺序发布的 spec。今天 `/spec --epic` 可让用户一个会话写完整个计划并原子登记全部关联 issue。Epic 模板已存在于 `spec/SKILL.md.tmpl`（自 PR #1698 带过来）；只缺 flag 路由 + 多 issue `gh` 编排。

**Pros:**
- 关闭 `/spec` v1 未覆盖的多 issue 工作流缺口。
- 父 + 子链接让项目看板一眼看到整个计划。
- 与既有 `--execute` 干净组合（在父 epic 上 spawn agent；agent 边做边登记子项）。

**Cons:**
- 更多 gh API 面（每个子项一次 create，父链接编辑一遍）。
- GitHub 与 GitLab 渲染器之间 markdown 依赖图渲染很琐碎。

**Context:** 在 `/plan-ceo-review` SCOPE EXPANSION（D5）考虑过，2026-05-25 延后，优先发布 5 个关键路径扩展（--execute、--dedupe、归档、质量闸门、--audit）。v1.47 发布后重估，看用户在真实 /spec 会话里多久撞一次"这该是 3 个 issue"。

**Depends on:** v1.47.0.0 `/spec` 先落地；需要真实使用数据校准多 issue 面。

### P3: `/spec --dedupe` 的（LLM 式）语义匹配，v1.1

**Priority:** P3

**What:** 把 `--dedupe` 对 `gh issue list --search` 的字符串匹配升级为 LLM 式语义相似。今天 v1 按标题关键词取字符串重合；语义匹配能抓住"侧边栏终端刷新时 flaky"匹配既有 issue "PTY reconnect fails after extension restart"—关键词重合为零。

**Why:** 字符串匹配精确率高召回率低—漏掉词汇不同的近似重复。LLM 语义匹配抓到更多重复，但每次 spec 派发约 $0.01-0.05 且加 5-10 秒延迟。

**Pros:**
- 抓住字符串匹配漏掉的重复。
- 又一个 `/spec` 比徒手写更有用的理由。

**Cons:**
- 付费且更慢。多数 v1 用户大概没碰到足以证明成本合理的漏报。
- 给已有质量闸门的 skill 再加一个 LLM 裁决决策。

**Context:** 在 `/plan-ceo-review` 构建期决策中考虑过；v1 选字符串匹配保 dedupe 路径免费 + 快。v1 在真实使用中产生有意义的漏报率时重看。

**Depends on:** v1.47.0.0 发布；从 v1 字符串匹配器收集真实漏报数据。

## 测试/eval/CI 提速后续事项（v1.66.0.0 经 /ship review army 登记）

### P2: 免费套件分片均衡—按录制时长 LPT 而非稳定哈希

**What:** 全套件分片指派是稳定哈希；实测分片时长
散布 69.5s-168.5s（最大 2.4 倍最小值），每次运行约 35-40 秒的空闲尾。本地全套件模式不需要确定索引（只有 CI --shards 矩阵需要）—按录制的逐文件时长装箱（bun 在运行器已捕获的日志里打印它们），--shard 模式的 assignFilesToShards 保持不动。
**位置：** scripts/test-free-shards.ts main() 全套件路径。
**Effort:** S（人工约 4 小时，CC 约 20 分钟）。

### P2: 把父 eval 选择传播给分片子进程（EVALS_SELECTION_JSON）

**What:** 分片付费运行器在父进程算一次选择，但每个
分片子在 e2e-helpers 模块加载时重新推导（每分片 git spawn；map-diff 激活时外加一个评估旧 touchfiles-data 的 bun 子进程）。把父的选择序列化进子 env 并在 computeDiffSelection 尊重它，非分片入口保留子自我推导。顺手加一个父/子选择漂移测试（同一 fixture 走 computePaidDiffSelection 与 computeDiffSelection）。
**位置：** scripts/test-paid-shards.ts runPaidShards env 块；test/helpers/e2e-helpers.ts。
**Effort:** S（人工约 4 小时，CC 约 20 分钟）。

### P2: evals.yml 矩阵普查绊线—闸门文件必须出现在 CI 矩阵

**What:** 分支的头条事件（两个搬家的闸门文件因单体的文件名错过手列的 evals.yml 矩阵而静默 48 个版本没跑）没有把 gate 级 skill-e2e 文件绑到矩阵的绊线。
e2e-tier-alignment 覆盖本地分片运行器的映射器；CI 矩阵仍可漂移。在免费测试解析 workflow YAML 并对照 E2E_TIERS
闸门文件 diff（刻意手动的文件用策展排除清单）。
**位置：** test/e2e-tier-alignment.test.ts 旁的新测试；.github/workflows/evals.yml。
**Effort:** S（人工约 3 小时，CC 约 15 分钟）。

### P2: E2E 依赖清单自注册清扫—177 个键中 129 个漏了自己的测试文件

**What:** 只改测试的断言/prompt 对多数键选不中任何东西
（对抗审查实测 129/177），父侧分片跳过让这个洞更易踩。本分支修了搬家文件的键；机械清扫其余
（每个键的依赖清单追加声明它的文件）并把 e2e-tier-alignment 的仅报告模式升级为强制自注册。
**位置：** test/helpers/touchfiles-data.ts；test/e2e-tier-alignment.test.ts。
**Effort:** S（人工约 3 小时，CC 约 15 分钟）。

### P3: 付费运行器把非实况分片输出 spool 到磁盘而非内存

**What:** 非实况分片把整段 30 分钟 stream-json stdout+stderr 缓冲在内存（Buffer[]），x jobs 个并发分片。像免费运行器的每运行日志那样 spool 到临时文件。
**位置：** scripts/test-paid-shards.ts runPaidShard 缓冲路径。
**Effort:** S（人工约 2 小时，CC 约 10 分钟）。

### 不做（2026-10 审计）：Eval Docker 镜像新鲜度绊线

已过时：Dockerfile.ci 钉 Claude CLI（升级随 PR），ci-image.yml
已删除，因为 eval workflow 自己构建并推送内容哈希标签。原始条目保留作历史。

**What:** 缓存键三元组意味着只在 Dockerfile/bun.lock 变化时重建镜像；烤进去的未钉 claude CLI 的新鲜度完全取决于
ci-image.yml 的 cron。cron 静默失败或被禁用时，eval CI 钉在越来越老的 CLI 上且无信号。加镜像年龄检查（镜像标签 created 日期超过 N 天则 eval workflow 失败）或 cron 活性告警。
**位置：** .github/workflows/ci-image.yml、evals.yml。
**Effort:** S（人工约 2 小时，CC 约 10 分钟）。

### P3: 对照运行时旋钮（EVALS_JOBS）的 detach 下限自检

**What:** test/eval-detach-timeout-floor.test.ts 从常量算最坏情形；操作者导出 EVALS_JOBS=2 会把闸门最坏情形翻倍越过
25,200 秒看门狗，健康的尾部分片报从未启动。在 test-paid-shards main() 加运行时自检：带实况选项算出的最坏情形超过 gstack-detach 导出的 GSTACK_DETACH_TIMEOUT env 时警告/失败。
**位置：** scripts/test-paid-shards.ts；bin/gstack-detach。
**Effort:** S（人工约 2 小时，CC 约 10 分钟）。

### P3: Eval store 记录每次运行生效的 judge/capture 模型

**What:** 模型默认移了（capture Opus→Sonnet）且
GSTACK_EVAL_MODEL_JUDGE 可静默更换评分器；跨模型边界的 eval:compare 差值把模型更换与 skill 回归混为一谈。把已解析模型记进 eval-store 记录并在 eval:compare 呈现。
**位置：** test/helpers/eval-store.ts、llm-judge.ts、eval-compare。
**Effort:** S（人工约 2 小时，CC 约 10 分钟）。

### P3: 两个分片运行器共享的子进程生命周期 helper

**What:** runFreeShard 与 runPaidShard 逐字重复约 35 行 spawn/组杀/
墙钟计时脚手架（及 ShardCommand 类型）。抽进
scripts/test-strict-output.ts—它已承载共享生命周期
原语—各运行器只留流策略。
**位置：** scripts/test-free-shards.ts、scripts/test-paid-shards.ts。
**Effort:** S（人工约 3 小时，CC 约 15 分钟）。

### P3: gstack-gbrain-detect-mcp-mode 测试的 DI 重构（约 40 秒 spawn 成本，被吸收但真实）

**What:** v1.66.0.0 pass 的计划第 5 项，延后：该测试反复 spawn 真实
二进制。重构为经 DI 注入 exec 接缝导入模块
（绝不在导入前设 env），保留 1-2 个 spawn 冒烟。成本目前被分片并行吸收；逐文件墙钟成本仍在。
**位置：** test/gstack-gbrain-detect-mcp-mode.test.ts。
**Effort:** S（人工约 2 小时，CC 约 15 分钟）。

### P2: 分片内 eval 并发（40）是超时 flake 家族的共同根源

**What:** PR #2593 上每个超时 flake 成员（document-release 180s→300s、
review-dashboard-via 在 PR #2472 的 180s→300s 后 300s→360s、retro-base-branch
240s→360s）同一个故事：claude 会话 STARTUP 在 evals.yml 的 `--max-concurrency 40` 下排在至多 39 个兄弟后面，首回合前就吃掉逐测试预算。逐测试棘轮治标。系统性选项：
(a) 分片内并发降到约 15-20 并度量墙钟成本，
(b) 启动感知预算（首回合而非 spawn 时起计时器），
(c) 类似 retries 字段的逐行并发覆盖。回执：
PR #2593 的 flake 台账评论。
**位置：** .github/workflows/evals.yml:309（--max-concurrency 40）；
test/helpers/session-runner.ts（预算起点）。
**Effort:** M（人工约 1 天，CC 约 45 分钟 + 度量轮次）。

### P2: CI 争用下 plan-design-review 范围闸门检测器处于边缘

**What:** `plan-design-review reaches a terminal outcome outside plan mode`
（test/skill-e2e-plan-mode-no-op.test.ts）只在未变代码上间歇性挂 `scopeGateQuestionObserved` 检查—PR #2593 CI：失败
3/11 轮 + 一次重跑、通过 5/6 轮，所有尝试到达终态且无 plan-mode 泄漏。假设：PTY 检测器锚在 40 路分片内争用下滚出视野或被改写的渲染形态上。断言现在带最后 2KB 证据尾抛出，下次 CI 失败带屏幕内容；从那份数据修检测器
（扫全回滚缓冲，或放宽锚定形态）。

**位置：** test/helpers/claude-pty-runner.ts（scopeGateQuestionObserved
检测器）、test/skill-e2e-plan-mode-no-op.test.ts。
**Effort:** S（人工约 3 小时，CC 约 20 分钟 + 一轮带证据的 CI）。

### P3: 诊断 windows-latest 上的 browser-manager-unit 卡死

**What:** 扩展的 Windows 车道在
browse/test/browser-manager-unit.test.ts 内卡到墙钟截止（kill 时仍在跑，PR #2593 运行
31919227507）；该文件在 macOS 与 Linux 上绿。带回执排除出 Windows 策展；需要 Windows 复现找哪个 describe 挂起
（bun-windows 下的假计时器/unref 语义是嫌疑）。
**位置：** browse/test/browser-manager-unit.test.ts；scripts/test-free-shards.ts
KNOWN_WINDOWS_INCOMPATIBLE（修复后移除条目）。
**Effort:** S（有人工 Windows 机器约 2 小时，CC 约 15 分钟 + CI 轮次）。

### P3: skill-census 的 Windows 兼容性

**What:** skillCensus() 在 windows-latest 模块加载时抛
（test/helpers/skill-census.ts:63）—skills 树符号链接布局需要
CI runner 缺的 Developer Mode。要么在 win32 分支 census 遍历
（把拷贝目录当作 setup 脚本的 _link_or_copy 后备产出），要么保留排除。消费者（catalog 预算、覆盖矩阵）目前没有 Windows 信号。
**位置：** test/helpers/skill-census.ts；test/skill-census.test.ts。
**Effort:** S（人工约 3 小时，CC 约 20 分钟 + CI 轮次）。

### P3: 收紧复活后的覆盖审计 E2E 断言

**What:** 复活的 skill-e2e-coverage-audit 测试断言 hasGap OR hasTested
（近乎空洞）并引用其自身 DRIFT WARNING 说已搬动的 skill 小节。收紧为合取断言并把 prompt 重定向到活小节；
需要一次付费运行验证，所以没搭 ship 的车。
**位置：** test/skill-e2e-coverage-audit.test.ts。
**Effort:** S（人工约 2 小时，CC 约 15 分钟 + 一次付费运行）。

## 已完成（Completed）
### #2701 cookie-import 的 profile 药丸（Local State info_cache）

Local State 名称优先，Preferences/目录后备保留，
Default 在数字排序中排在编号 profile 之前。目录标签
区分重名。

**Completed:** v1.90.0.0 (2026-09-24)

### 对齐已注册的 Opus 4.7 overlay 效力闸门

**What:** 对照当前 overlay 重看两个已注册的扇出实验，并在发布前记录一个基于证据的决策说明其预期效果。

**Why:** 付费闸门要求扇出提升至少 0.5，但 overlay 的
扇出助推在 v1.10.1.0 因降低并行工具使用而移除。保留一个无支撑的效果预期，会让周期套件在 harness 感知的外部审查未显示回归时失败。

**Context:** 2026-09-09 ship eval 在 `edinburgh-v1` 上发现。选中的
`overlay-harness-opus-4-7-fanout-{toy,realistic}` 两个用例经重试仍失败
（`Expected: true; Received: false`）。修正碎片化的 SDK 消息计数后提升仍为零：toy ON/OFF = 3/3 工具；realistic ON/OFF = 4/4，每臂 10 次保存试验。选中的实验输入匹配 `origin/main`
`71f6048e8ada25180e61438abc1d98cb151fe9a7`；没有做付费基分支运行。
见下方已完成的"Overlay efficacy harness + Opus 4.7 fanout nudge removal"
条目与 `test/fixtures/overlay-nudges.ts`。当前失败仍如实报告；效果阈值、模型、overlay 文本与通过结果均未改动。

**Effort:** M
**Priority:** P0
**Depends on:** 无

**Completed:** v1.87.5.0 (2026-09-15)

**政策处置：** Contract v2 退役无支撑的扇出实验，并把对比效力与受支持行为检查分开记录。历史失败保留其原判；这只关闭政策对账，不声称正效力或付费验收。见
`docs/OVERLAY_BENCHMARK_CONTRACT.md`。

### Codex→Claude 反向 buddy 检查 skill

**What:** 一个 Codex 原生 skill（`.agents/skills/gstack-claude/SKILL.md`），运行 `claude -p` 获取来自 Claude 的独立第二意见—与今天 Claude Code 侧 `/codex` 所做的互为反向。

**Why:** Codex 用户应享有 Claude 用户经 `/codex` 得到的同款跨模型挑战。当前流向单向（Claude→Codex）。Codex 用户没有办法拿到 Claude 第二意见。

**Context:** `/codex` skill 模板（`codex/SKILL.md.tmpl`）展示了模式—它包装 `codex exec` 带 JSONL 解析、超时处理与结构化输出。反向 skill 会以类似基建包装 `claude -p`。将由 `gen-skill-docs --host codex` 生成到 `.agents/skills/gstack-claude/`。

**Effort:** M（人工：约 2 周 / CC：约 30 分钟）
**Priority:** P1
**Depends on:** 无

**Completed:** v1.86.0.0 (2026-09-11)。以 `/claude-code` 发布，带自动外部审查路由与安全安装迁移。

### P3: 把常载 `{{PREAMBLE}}` 参考块 carve 成按需文档

**What:** 逐 skill 的 carve（`/ship` v1.54、`/plan-ceo-review` v1.56）带来
真实但有界的收益（carve skill 上 -42% 到 -59%），因为共享
`{{PREAMBLE}}`（每个 tier-3/4 skill 约 40-50KB）是占主导的常载成本且保持内联。把很少需要的 前导 REFERENCE 块（AskUserQuestion
拆分规则与 CJK / 孤立代理转义参考）移进按需的小节式文档，agent 只在撞到那些边界情况时读，热路径
（voice、完整性原则、推荐格式）保持内联。

**Why:** 剩余 token 目标中 ROI 最高的。一次前导 carve 同时惠及每个 tier-≥2
skill，而不是一个 PR 一个 skill。plan-ceo carve 的 eng 审查指出逐 skill carve 收益有限正是因为前导主导常载面。

**Pros:** 单一变更降低整个 skill 包的常载成本。
**Cons:** 前导承重且共享；一次糟糕的 carve 回归每个 skill。
需要把小节 carve 用的同一套并集一致 + 每 push 新鲜度守卫应用到全语料。

**Context:** 建立在 v2 小节管线之上（`scripts/resolvers/sections.ts`、
`{{SECTION:id}}` / `{{SECTION_INDEX}}`）。前导源在
`scripts/resolvers/preamble.ts`。切之前先测量哪些子块是冷的（转义参考、
拆分规则）哪些是热的（voice、推荐格式）。在一个 skill 上验证，
再推向全语料。

**Effort 估计：** L（人类团队）→ M（CC+gstack）
**Priority:** P3
**Depends on / blocked by:** 小节管线（v1.54 发布）。无硬阻塞。
**Completed:** v1.70.0.0 (2026-08-25) — 由 token 缩减程序以更强的形态交付：前导 bash 移到 `bin/gstack-skill-start`/`-end`，一次性 onboarding 变成带闸的指令块，AUQ 参考规则指向按需文档，另有 12 个 skill 获得小节 carve（共 20 个）。收益由上下文预算棘轮锁定。


### ✅ DONE（v1.69.0.0）：`./setup --host slate` 被接受但什么都不装

**Priority:** P4（登记时仅 slate—整类漂移设闸后随发布修复）

**What:** `slate` 过了宿主参数校验但不设任何 INSTALL_* flag，运行
什么都没配置且 exit 0。现在是一个信息性臂（指向
`--host claude`；按 docs/designs/SLATE_HOST.md，Slate 把 `.claude/skills`
读作兼容后备），外加零派发守卫—未来任何宿主被接受而无安装臂时大声报错，外加把接受清单 ⊆ 派发臂钉到 hosts/index.ts 注册表的交叉检查测试。

**Completed:** v1.69.0.0 (2026-08-22)

### ✅ DONE（v1.69.0.0，gstack 侧）：ZeroEntropy 停服检测 + 建议

**Priority:** P1（日历驱动；gbrain 侧迁移仍开放—见
NEXT PRIORITY）

**What:** ~/.gbrain/config.json 点名 zeroentropyai
配方时 wireup 警告（fail-open grep—绝不阻塞可用设置）；setup-gbrain 提供方注释写明绝不选旧配方；USING_GBRAIN_WITH_GSTACK.md
排障条目点名 2026-09-04 截止与 #2365。

**Completed:** v1.69.0.0 (2026-08-22)

### ✅ DONE（v1.68.1.0）：Stop-hook 注册钉住 setup 时刻的绝对路径

**Priority:** P1（登记为 Effort S、限于 Stop hook—以整类缺陷发布）

**What:** 从开发 worktree 注册 hook 把那个 worktree 的物理
路径烤进全局 settings.json；删掉 worktree 后留下死 hook 在每次 AskUserQuestion/会话停止时报错。对全部 gstack hook 修复，不只 Stop：经 `_hook_command_path` 的仅规范注册、`gstack-settings-hook` 里的 KNOWN_HOOKS
身份表（在 Claude Code 剥掉
`_gstack_source` 标签后幸存）、每次 `./setup` 先自愈运行的 `prune-stale [--repoint|--all]` 自愈器、逐条目变更安全、变更锁、
fail-closed 解析，以及完整的卸载/无团队拆除。

**Completed:** v1.68.1.0 (2026-08-18)

### ✅ DONE（v1.66.0.0）：免费套件 exit code 不可信—进程内强退掩盖失败

**Priority:** P1

**What:** 至少五个 browse 测试文件以 `setTimeout(() => process.exit(0), 500)`
 收尾（browse/test/commands.test.ts:101、snapshot.test.ts:36、batch.test.ts:47、
handoff.test.ts:31、content-security.test.ts:465）。计时器在共享的
`bun test` 进程内触发，在 bun 打印最终小结之前 exit 0—所以 `bun test`
 可以报 exit 0 而真实测试失败早些滚过。移除强退并修好它们掩盖的底层句柄泄漏
（曾让套件挂起的 Playwright/daemon 句柄残留），或把 exit 限定到 spawn 的子进程。

**Why:** 2026-08-07 观测：三个真实失败的测试（eval-list-cli、
benchmark-cli、可观测性检查 11）顶着绿色 `bun test` exit code 跨多次运行；失败只有 grep 日志 "(fail)" 行才浮现。失败时 exit 0 的测试套件比没有套件更糟—它在提交时刻与任何信任 exit code 的 CI job 制造假信心。

**Pros:** 恢复一切（CI、/ship、人）依赖的那条契约：exit
 code == 真相。也让缺失的最终小结块重新可见。
**Cons:** 强退存在是因为套件曾在泄漏句柄上挂起；
不修泄漏就移除它们是把静默失败换成挂起。需要聚焦一轮：找到每个泄漏句柄（daemon 子进程、PTY、Playwright 上下文）、
在 afterAll 关掉，然后逐文件删除强退。

**上下文 / 起点：** `grep -rn "process.exit(0)" browse/test/` —
setTimeout 变体是元凶（server-no-import-side-effects.test.ts:62 是
spawn 子进程探测，没问题）。复现：跑完整免费套件，日志停在 browse 文件处、无 "Ran N tests" 小结。回执：
~/.gstack-dev/logs/free-suite-main-check.log（3 个被遮的失败，exit 0）。

**Completed:** v1.66.0.0 (2026-08-15) — main 的 v1.64 移除了强退；v1.66.0.0 加运行器级严格输出分类（没有 bun 终端小结的分片 FAIL）、按规模缩放的墙钟截止，与点名失败的尾声，所以 exit code == 真相由运行器强制，而非惯例。

### 瘦前导 + 真 PTY plan-mode E2E harness（v1.13.1.0）

- 压缩 18 个前导 resolver；`SKILL.md` 语料总量在 47 个输出上从 3.08 MB 降到 2.30 MB（-25.5%，省约 196K token）。
- 建 `test/helpers/claude-pty-runner.ts` — 用 `Bun.spawn({terminal:})` 的真 PTY harness（Bun 1.3.10+ 内置 PTY，无需 `node-pty`）。
- 重写 5 个 plan-mode E2E 测试（`plan-ceo`、`plan-eng`、`plan-design`、`plan-devex`、`plan-mode-no-op`）；5 个首次全过（790 秒串行）。
- 同样的测试在 `origin/main`、v1.0.0.0 与本分支的 SDK harness 上是 0/5—SDK 看不见 Claude 的 plan-mode 确认 UI。
- 折入的侧修：`scripts/skill-check.ts` 的 sidecar 符号链接 helper、`test/skill-validation.test.ts` 对 `browse/test/fixtures/security-bench-haiku-responses.json` 的豁免（解决 main 警告式转换带来的大小警告噪音）。

**Completed:** v1.13.1.0 (2026-04-25)

---

### v1.12.0.0 ship 期间浮出的既有测试失败—已解决

- `test/brain-sync.test.ts` 的 GSTACK_HOME 隔离已在 main 的 v1.13.0.0 修复。
- Opus 4.7 overlay 测试（现为 `test/model-overlays.test.ts` 的一个块）已在 main 更新以匹配新 overlay 内容（v1.10.1.0 移除 "Fan out explicitly" 是正确的—实测相对基线 -60pp 扇出）。

**Completed:** v1.13.0.0 (2026-04-25，main 上)

---

### `security-bench-haiku-responses.json` 大小闸门—已解决

- main 在 v1.13.0.0 把 2 MB 被跟踪文件闸门改为仅警告。
- v1.13.1.0 加 `knownLargeFixtures` 豁免，对这个刻意的 fixture 抑制警告。

**Completed:** v1.13.1.0 (2026-04-25)

---

### Bearer-token 秘密扫描回归修复 + 隐私闸门 + gh 自动建档的 E2E 覆盖（v1.12.0.0）

- **修了 `bin/gstack-brain-sync` 的 `bearer-token-json` 回归** — 值字符集 `[A-Za-z0-9_./+=-]{16,}` 不容空格，标准 `Bearer <token>` 形式（scheme 名后字面空格）的 auth header 溜过扫描器。给模式加可选 `(Bearer |Basic |Token )?` 前缀。以 5 个正例（含回归 fixture）+ 3 个负例（短 token、非秘密键、随机 JSON）验证。7 模式秘密扫描器现通过包括 bearer-json 的全部 fixture。
- **加 `test/gstack-brain-init-gh-mock.test.ts`** — 8 个测试演练此前零覆盖的 `gh` CLI 自动建档路径。在 PATH 上 stub `gh` 记录每次调用，断言 `gh repo create --private --description "..." --source <GSTACK_HOME>` 以计算出的 `gstack-brain-<user>` 默认名触发。覆盖：happy path、create 撞 already-exists 时落到 `gh repo view`、用户提供 URL 绕过 gh、gh 不在 PATH 时提示 URL、gh 未认证时提示 URL、幂等 `--remote` 重跑、冲突 remote 拒绝。
- **加 brain 隐私闸门 E2E**（2026-09 测试审计以从未绿为由退役；`test/gstack-skill-start.test.ts` 现在在出口前钉住同意）— 周期级 E2E（每次运行约 $0.30-$0.50）。在 PATH 摆假 `gbrain` + config 里 `gbrain_sync_mode_prompted=false`，经 `runAgentSdkTest` 跑真 skill、经 `canUseTool` 拦截工具使用，断言前导触发 3 选项隐私 AskUserQuestion 且散文规范（"publish session memory" / "artifact" / "decline"）。第二个测试断言 `prompted=true` 时闸门静默（会话内幂等）。
- **在 `test/helpers/touchfiles.ts` 注册 `brain-privacy-gate`**（周期级），依赖跟踪 `scripts/resolvers/preamble/generate-brain-sync-block.ts`、`bin/gstack-brain-sync`、`bin/gstack-brain-init`、`bin/gstack-config` 与 Agent SDK runner。任一变更时 diff 选择重跑 E2E。

**Completed:** v1.12.0.0 (2026-04-24)

---

### Overlay 效力 harness + Opus 4.7 扇出助推移除（v1.10.1.0）
- 建 `test/skill-e2e-overlay-harness.test.ts`，一个参数化周期级 eval，驱动 `@anthropic-ai/claude-agent-sdk`，在注册 fixture 上测首轮扇出率（overlay-ON vs overlay-OFF）
- 实测原始的"Fan out explicitly" overlay 助推：基线 Opus 4.7 在 toy prompt 上 70% 首轮扇出，带我们助推 = 10%，带 Anthropic 自己的规范 `<use_parallel_tool_calls>` 文本 = 0%
- 从 `model-overlays/opus-4-7.md` 移除适得其反的助推
- 为 SDK runner + 严格 fixture 校验器发布 36 测试免费级单元套件
- 在 E2E_TOUCHFILES 与 E2E_TIERS 注册 `overlay-harness-opus-4-7-fanout-{toy,realistic}`
- 调查总成本：3 次 eval 运行约 $7
**Completed:** v1.10.1.0

### CI eval 管线（v0.9.9.0）
- Ubicloud runner 上的 GitHub Actions eval 上传（$0.006/运行）
- 文件内测试并发（test() → testConcurrentIfSelected()）
- Eval 制品上传 + 带 pass/fail + 成本的 PR 评论
- 经从 main 下载制品的基线对比
- EVALS_CONCURRENCY=40 让墙钟约 6 分钟（原约 18 分钟）
**Completed:** v0.9.9.0

### 部署管线（v0.9.8.0）
- /land-and-deploy — 合并 PR、等 CI/部署、金丝雀核验
- /canary — 带异常检测的部署后监控循环
- /benchmark — 带 Core Web Vitals 的性能回归检测
- /setup-deploy — 一次性部署平台配置
- /review 的 Performance & Bundle Impact pass
- E2E 模型钉扎（默认 Sonnet，质量测试用 Opus）
- E2E 计时 telemetry（first_response_ms、max_inter_turn_ms、wall_clock_ms）
- test:e2e:fast 档、全部 E2E 脚本 --retry 2
**Completed:** v0.9.8.0

### Phase 1：地基（v0.2.0）
- 改名 gstack
- 重构为 monorepo 布局
- skill 符号链接的 setup 脚本
- 带 ref 元素选择的 snapshot 命令
- 快照测试
**Completed:** v0.2.0

### Phase 2：增强浏览器（v0.2.0）
- 标注截图、快照 diff、对话框处理、文件上传
- Cursor-interactive 元素、元素状态检查
- CircularBuffer、异步缓冲冲刷、健康检查
- Playwright 错误包装、useragent 修复
- 148 个集成测试
**Completed:** v0.2.0

### Phase 3：QA 测试 agent（v0.3.0）
- 带 6 阶段工作流、3 模式（full/quick/regression）的 /qa SKILL.md
- Issue 分类法、严重度分级、探索清单
- 报告模板、健康分量规、框架检测
- wait/console/cookie-import 命令、find-browse 二进制
**Completed:** v0.3.0

### Phase 3.5：浏览器 Cookie 导入（v0.3.x）
- cookie-import-browser 命令（Chromium cookie DB 解密）
- Cookie picker web UI、/setup-browser-cookies skill
- 18 个单元测试、浏览器注册表（Comet、Chrome、Arc、Brave、Edge）
**Completed:** v0.3.1

### E2E 测试成本跟踪
- 跟踪累计 API 花费，超阈值警告
**Completed:** v0.3.6

### 自动升级模式 + 智能更新检查
- 配置 CLI（`bin/gstack-config`）、经 `~/.gstack/config.yaml` 自动升级、12 小时缓存 TTL、指数级贪睡回退（24h→48h→1 周）、"不再问"选项、升级时 vendored 拷贝同步
**Completed:** v0.3.8

---

## Brain 感知规划后续事项（v1.48.0.0 经 /plan-ceo-review + /plan-eng-review 登记）

这些是 v1.48 brain 感知
规划计划（`~/.claude/plans/hm-interesting-well-why-dapper-eagle.md`）延后的 cherry-pick（E2/E3/E4）。
地基（Phase 0 实体模型 + Phase 0.5 缓存 + Phase 1 预检
+ Phase 1.5 信任策略）随
v1.48.0.0 发布。这些后续扩展它。

### P2: /gstack-reflect 每夜综合 skill（E2）

**What:** 定时 skill，读每周 `gstack/skill-run` +
`get_recent_salience` 并综合一个 `gstack/insight` 页面，在下次 skill 预检呈现。

**Why:** 跨时间模式检测是复利动作。"你本周跑了 4 次
plan-ceo 都在 infra、0 次在产品—产品工作在被饿着吗？"呈现用户注意不到的模式。

**Pros:** brain 跨时间复利，不只跨 skill。模式
变得可行动。

**Cons:** "你在饿着产品工作"是高判断领域；需要逐项目退出、小心
的洞见模板。

**Context:** 从 v1.48.0.0 cherry-pick 延后（D4）—等 4-6 周
真实 `gstack/skill-run` 数据积累后再对着真实模式而非想象模式设计
反思层。

**Effort:** L（人工约 1-2 天，CC 约 4-6 小时）

**Depends on:** Phase 0（v1.48.0.0 的 gstack/skill-run 页面类型）+
约 6 周积累数据

### P3: 跨机器 brain-cache 同步（E3）

**What:** 经 gstack-brain-sync git 管线推压缩 digest，让 brain-cache 在 Mac / Conductor 工作区之间搬家后幸存。

**Why:** 消除每台新机器的冷未中税（每机每天约 1-2 秒一次）。

**Pros:** 新机器上即时暖缓存。

**Cons:** 设计不慎有缓存投毒风险（哈希不变量、
端点绑定、冲突解决）。

**Context:** 从 v1.48.0.0 cherry-pick 延后（D5）—单机
缓存对 V1 够用；正确性风险需要自己的设计轮。

**Effort:** M（人工约 4 小时，CC 约 30 分钟）

**Depends on:** v1.48.0.0 的 brain-cache 层

### P3: /gstack-onboarding 专门 skill（E4）

**What:** 面向新 gstack 安装的 5 分钟引导 skill：带用户走完读 CLAUDE.md + README + 近期 commit 以显式 AUQ 构建 `gstack/product`
与活跃目标。

**Why:** 比内联引导（只在规划
 skill 被调用时触发）更好的 UX。

**Pros:** 更干净的冷启动、显式仪式。

**Cons:** 内联引导（v1.48 范围内）已充分覆盖
冷启动路径。

**Context:** 从 v1.48.0.0 cherry-pick 延后（D6）—先观察内联
引导表现；摩擦真实再加专门 skill。

**Effort:** S（人工约 2 小时，CC 约 15 分钟）

**Depends on:** v1.48.0.0 的内联引导子命令

### P3: 后台刷新 hook 监督

**What:** Codex 外部声音提出"skill 结束时后台刷新"含糊。加像样的进程监督：PID 文件、超时、失败
日志、跨平台 spawn。

**Why:** 当前实现以 `&` 后台化，可用但刷新失败时无可观测。

**Context:** 从 v1.48.0.0 codex 张力 T3 延后。在用户报告后台刷新静默失败导致的过期 digest 之前保持低优先。

**Effort:** S（人工约 2 小时，CC 约 20 分钟）

### P2: 把 brain 写回 E2E 扩到另外 3 个规划 skill

**What:** `test/skill-e2e-office-hours-brain-writeback.test.ts` 只覆盖
`/office-hours` 的 brain 写回路径。为 `/plan-ceo-review`、`/plan-eng-review` 与 `/plan-design-review`
加平行测试，把逐 skill 的 agent 服从覆盖提到与 resolver 单元测试
（覆盖全部 4 个接线的
`test/resolvers-gbrain-save-results.test.ts`）一致。

**Why:** resolver 测试证明正确指令被发出；
E2E 证明 agent 真的服从。今天五个规划 skill 只有一个有该
端到端信号。

**Context:** v1.50.0.0 计划 §"NOT in scope"。第二个消费者出现时把 `makeFakeGbrain`
抽进 `test/helpers/fake-gbrain.ts`（今天一个消费者 YAGNI）。

**Effort:** S（人工约 1 天，CC 约 1 小时）。周期级（4 次
运行共约 $2-4）。

**Depends on:** 无。

### P2: 真实会话 carve 金丝雀（E3，自 carve 守卫计划延后）

**What:** 在 carve 过的 skill 之上接一个真实会话的小节 Read 缺失金丝雀。真实用户会话驱动 carve skill 而 agent 没有 Read 骨架 STOP 指令指向的小节时，
（加盐、无内容）记入
`~/.gstack/analytics/section-reads.jsonl`，并经
`bun run eval:summary` 呈现漂移。非阻塞告警，绝不做合并闸门
（真实会话数据非确定）。

**Why:** 静态（E2）+ 行为（T2）守卫证明 carve 结构可靠、真实 agent 在受控 eval 中 Read 小节。它们看不见生产漂移—让活 agent 开始跳过某小节的 prompt 上下文变更。金丝雀是从真实使用抓住它的唯一机制。

**Context:** 从 carve 守卫加固计划延后（D5→T2，codex
外部声音 #7）。确定性 `test/helpers/transcript-section-logger.ts`
在 2026-09 测试审计中删除（无付费或生产调用者；见
docs/test-audit-2026-09.md）；真实会话记录器从零开始。先发确定性守卫；证明有用后再加。carve skill 集合与各 skill 的 `requiredReads` 已在
`test/helpers/carve-guards.ts` 声明，金丝雀从那里读期望。

**Effort:** M（人工约 2 天，CC 约 4 小时）。

**Depends on:** 一个真实会话的小节 Read 记录器（今天不存在）。

### P2: 加固行为小节加载测试的密封性

**What:** `test/helpers/auq-sdk-capture.ts` 的 `captureSectionReads` 接受路径匹配 `sections/<file>.md` 的任何
Read。骨架的 STOP-Read 指令指向 gstack 根安装路径（`scripts/resolvers/sections.ts` 从 `ctx.paths.skillRoot` 构建），不是埋好的 fixture 拷贝。于是运行可以通过读全局安装的小节而非密封 fixture 满足小节读取断言。

**Why:** 靠读全局安装通过的行为测试证明不了本分支 carve 的小节被加载。若 fixture 的小节坏了而全局安装的没坏，测试仍过。

**Context:** carve 守卫 ship（v1.57.0.0）上的 Codex 外部声音发现。
`auq-sdk-capture.ts` 既有—影响 `skill-e2e-ship-section-loading`、
`skill-e2e-plan-ceo-review-section-loading` 与新的
`carve-section-loading.test.ts`。修法：匹配 fixture 的绝对 sections 路径
（`planDir` 拷贝），而非裸 `sections/<file>.md` 正则；或运行期间把 STOP
路径改写为 fixture。

**Effort:** S（人工约 3 小时，CC 约 30 分钟）。**Depends on:** 无。

### P3: make-pdf 的内容哈希图表渲染缓存

**What:** 把渲染的图表 SVG/PNG 缓存在 `~/.gstack/cache/diagram-render/`，
键为 `sha256(fence source + bundle version + render options)`，图未变时重复
`make-pdf` 运行跳过渲染（Aside 或兜底 browse 标签）。

**Why:** 现在每次运行重渲染每个 fence（每个约 150-300ms）。带
10+ 图表的文档在写-预览循环中每轮花数秒。Codex
外部声音在图表引擎计划的 eng 审查（2026-06-11，D7）标记缺缓存故事。

**Context:** diagram-render bundle 随带内容
哈希的 `BUILD_INFO.json` 发布（见 `lib/diagram-render/`）—用它作 bundle 版本缓存键分量，bundle 升级干净失效。失效面是主要风险：mermaid 主题变更后的过期渲染不得幸存。等用户真撞多图表文档再建；没有它 wedge 性能也够。

**Effort:** S（人工约 1 天，CC 约 30 分钟）。**Depends on:** 图表引擎 wedge
发布（lib/diagram-render bundle 版本化）。

### P3: 去重 make-pdf 的 e2e 闸门测试 harness

**What:** 五个 e2e 文件（`combined-gate`、`emoji-gate`、`diagram-gate`、
`landscape-gate`、`format-gate`）各自手滚同一套前置探测
（二进制/browse/poppler 检查，CI 硬失败 vs 本地跳过）、mkdtemp/rm
生命周期与子进程超时常量。抽取共享的
`make-pdf/test/e2e/helpers.ts`（prerequisites()、withWorkDir()、runGenerate()）。

**Why:** v1.58.0.0 的 review-army 可维护性发现—样板随每个新闸门多漂一点（diagram-gate 现经 Bun.spawnSync 捕获 stderr 而其他用 execFileSync），未来修 CI 硬失败契约要落五次。

**Context:** 发布时延后（D8.2），因为在发布尾部对五个绿色文件做纯测试折腾。零用户可见价值；纯 DRY。

**Effort:** S（人工约 3 小时，CC 约 20 分钟）。**Depends on:** 无。

## Egress 回执后续事项（经 /plan-eng-review + /codex 在 v1.63 移植波登记）

### P2: 带链创始记录的 egress 台账轮转

**What:** 在大小阈值轮转 `~/.gstack/security/egress.jsonl`（对齐
`browse/src/tunnel-denial-log.ts` 的 attempts.jsonl 10MB/5 代模式），每代
首条记录内嵌上一文件的尾哈希，让
`gstack-egress verify` 能跨代走链。

**Why:** v1.63 发布 25MB 警告（可见增长）但没有任何东西约束文件。轮转被刻意延后：它改变 verify 契约，错误实现让健康台账 verify 成"坏"。

**Pros:** 磁盘永久有界；verify 跨代仍有意义。
**Cons:** 链创始语义微妙；需要自己的聚焦测试
（跨代 verify、轮转中途崩溃）。

**Context:** `lib/egress-receipt.ts`（`appendChained`/`verifyLedger`）在轮转 TODO 评论里带设计草图。从 `attempts.jsonl`
轮转先例开始。

**Effort:** S（人工约 4 小时，CC 约 25 分钟）。**Depends on:** v1.63 移植波已落地。

### P3: launch-nonce token 引导（本地进程冒充）

**What:** 给 `/extension-token` 引导加启动时 nonce：`browse`
在有头启动时铸 nonce、种进扩展（CDP
`chrome.storage` 注入或启动器写的 sidecar），端点在钉扎 origin 之外还要求它。

**Why:** v1.63 的钉扎 origin 检查认证浏览器上下文；任何本地
进程仍可用 curl 伪造 Origin header。该威胁显式在当前模型之外（任何本地进程反正都能打到端口）—本 TODO 记档刻意边界与设计的跨越路径。

**Pros:** 关闭本地进程冒充路径（v1.63 计划评审评估的三个选项中最强的）。
**Cons:** 最大的引导变更；CDP 播种在三条启动路径
（`--load-extension`、内置 Browser.app、真 Chrome 后备）上都琐碎；当下价值低。

**Context:** `browse/src/server.ts` 的 `/extension-token` 处理器 +
`GSTACK_EXTENSION_ID`；启动路径在 `browse/src/browser-manager.ts`（约 358、
约 455、约 1562）；`extension/background.js` 引导。

**Effort:** M（人工约 2 天，CC 约 1 小时）。**Depends on:** 无。

### 不做（2026-10 审计）：eval-watch 分片感知

`scripts/eval-watch.ts` 与 `eval:watch` 已删除：没有受支持的付费入口不分片，实时进度来自 detach 日志或
`gh run watch`。原始条目保留作历史。

**What:** 教 `scripts/eval-watch.ts`（约 17 行处硬编码 `_partial-e2e.json` 路径）认识分片布局：看 `<evalDir>/shards/*/_partial-e2e.json`
并跨分片子目录聚合实时进度。

**Why:** v1.63 的分片运行器给每分片自己的 eval 子目录（分片对照各自既往定基线）；`findPreviousRun`、`eval-compare`、
`eval-list` 与 `eval-summary` 都做了分片感知，但实时观察者刻意保持平面—分片运行期间它什么也不显示。

**Pros:** `eval:bg:gate` 分片运行期间重新有实时进度。
**Cons:** 多文件观察 + 聚合 UI；低风险（运行范围的 detach
日志已流式输出每分片结果）。

**Context:** `scripts/eval-watch.ts`；分片布局定义在
`scripts/test-paid-shards.ts`（slug = 测试文件名）；`test/helpers/eval-store.ts` 的 `listEvalJsonFiles` 已枚举该布局—复用它。

**Effort:** S（人工约 2 小时，CC 约 15 分钟）。**Depends on:** v1.63 移植波已落地。

## v1.63 移植波审查后续事项（自 /ship review army 延后—非阻塞打磨）

v1.63 ship 延后的真实审查发现，因为它们是信息性/打磨，不是正确性阻塞，且几条想要自己的测试。登记以便跟踪而非丢弃。

- **P2 — telemetry-sync 的 HTTP 状态结果是死代码。** `_GSTACK_EGRESS_LAST_RECEIPT`
  在 `bin/gstack-telemetry-sync` 的命令替换子 shell 内设置，父 shell 里把 HTTP 状态附进回执的守卫永不触发。通用 `exit:N` 结果仍被记录，台账正确，只是不够精确。修法：让 `_receipted_curl` 把回执 id 持久到调用方可读的临时
  文件，或把调用重构出子 shell。（3 位审查专家确认。）
- **P2 — context-bill 的"TOTAL on disk"在根作容器树上重复计子 skill**
  （本仓库自己的布局）：`buildBill` 把根 skill 的整树遍历加每个子树再求和（TOTAL 行约 2 倍）。ALWAYS-ON / EAGER / --diff / --budget
  都不受影响—只有信息性 TOTAL 错。修法：从单次去重 `walkMd(root)` pass 算树总量，或把子目录排除出根
  skill 的 `totalMd`。需要 fixture 测试。（`lib/context-bill.ts`。）
- **P3 — DRY/健壮性打磨：** 为 egress shell 出口横跨约 11 处手滚 URL 到 host 抽取做一个共享 `_gstack_egress_host_of` helper；抽取 `browse/src/server.ts` 里重复的隧道开启 `writeReceipt` 块（两处）；把每迭代的 `SharedArrayBuffer` 分配提出 egress 回执锁自旋；用显式 flag 换 context-bill 精确模式的 `errorPct === 0` 哨兵；在 `catalog-budget.test.ts` 复用 `skill-census.ts` 的 `frontmatterName()`。
- **P3 — 审计点名的测试覆盖缺口：** `PAID_TEST_GLOBS` ↔ `package.json`
  `test:gate` 一致性测试；`GSTACK_EXTENSION_ID` ↔ `manifest.json` key 推导一致性
  测试（`browse/scripts/extension-id.ts`）；断言每个分片子在 `shards/<slug>` 下拿到自己的 `GSTACK_EVAL_DIR` 的运行器测试；supabase-provision / gbrain-sync / memory-ingest 的回执拒绝分支测试。

## P2: 加固或重定级 skill-e2e-plan-design-with-ui 的 PTY 检测

**What:** v1.63 的 `seedSkills` 在密封 PTY 子进程注册 skill 之后，闸门级 `test/skill-e2e-plan-design-with-ui.test.ts` 首次真正执行（fork 曾删过此文件；此前它什么也没测）。它现在即便 skill 正确运行也可靠超时：transcript 显示
`/plan-design-review` 到达范围闸门 AskUserQuestion（5 选项、
`<gstack-qid:plan-design-review-scope-gate>` 标记在场），但测试的
`isNumberedOptionListVisible`/`parseNumberedOptions` 抓取没法把它从 PTY 缓冲分类出来，因为 spinner 帧（`[?25l✻Sprouting… still thinking`）与选项文字逐字符交织。

**Why:** 已发布行为正确—这是测试 harness 检测限制，
不是产品 bug。但一个永远超时的闸门测试比没有更糟。

**修法选项：** (a) 加固尾抓取（匹配前丢 DEC 私有模式 + spinner
残留；放宽/清洗窗口）；(b) 加 LLM-judge 后备分类器（文件自己的注释说正则检测器"对 PTY 渲染怪癖脆弱"）；或 (c) 在 (a)/(b) 落地前把该测试移到周期。

**Context:** `test/skill-e2e-plan-design-with-ui.test.ts`、
`test/helpers/claude-pty-runner.ts:308`（`isNumberedOptionListVisible`）。证据：
`~/.gstack-dev/eval-runs/pdwu-verify-*.log`。**Effort:** M（人工约半天 / CC 约 30 分钟）。

### P3: 2026-08-14 tracker 审计波的残留（多数已在 v1.67.0.0 发布）

四个延后波（A：browse-daemon 生命周期、B：安装完整性、
C：gbrain 信任边界、D：ship/版本分配器）已在 v1.67.0.0
修复波落地：XProtect 自愈 + Playwright 升级 + 忙 daemon 铁律 +
信号政策（A）；别名遮蔽 + cursor 切片 + 运行时资产 + Windows
刷新（B）；brain-sync 处置模型 + source 钉扎 + 瘦客户端
检测（C）；版本分配器终态 + 子目录 manifests + diff-scope
 glob（D）。剩余的，逐条重登记：

- 看门狗杀有头 handoff 会话（PR 2565/2405/2346）与 browse/test/handoff.test.ts 三个 darwin 跳过的 handoff 测试—核验 v1.67 XProtect + 换牌工作是否解锁它们，然后解除跳过或修复。Effort S。
- Transcript 信任/范围/来源隔离（PR 2232，issue 2140）—拆分：
  `transcript_ingest_mode` 读取器（off 跳过、B → --all-history、unset 不变）随 fork-port Wave E1 发布；repo 限定与 `--source-id`
  隔离仍需绝不双存审查加 gbrain flag 探测。E1 后带指针关闭 PR。Effort M。
- 无版本仓库 onboarding（#1474，issue 2343/2334）—#2501 的 JSON
  版本路径一半已落地；完全没有版本文件的流程没有。
- Playwright 引导中止/超时吸收（PR 2233/2359，issue
  1902/2136）—fork-port Wave A 已完成：安装尽力而为且有界
  （GSTACK_PLAYWRIGHT_INSTALL_TIMEOUT，默认 600 秒），锁争用是一个原因码，skill 总能注册。带回执关闭 #2233、#1900、#1901、#1902、
  #913（test/setup-playwright-best-effort.test.ts）。

## Aside-first 后续事项（Aside 成为首选浏览器时登记）

每个触网页面的 gstack skill 都先驾驶 Aside AI 浏览器
（`scripts/resolvers/aside.ts` 是契约；`lib/aside-render.ts` /
`bin/gstack-render.ts` 经它渲染本地 HTML；`{{ASIDE_RESEARCH}}` 经它跑
web 研究）。gstack 自己的浏览器引擎—`browse` daemon、
GStack Browser 有头模式、cookie 导入、`/pair-agent`、browser-skills /
`/skillify`—在 Aside 未安装或未运行（Linux、Windows、Aside 应用关着）时保留为自动兜底，宿主提供时 web 研究回退到 WebSearch 工具。什么都没移除。零碎：

### P1: Aside-first 兜底一致性—让 `$B` 等价表与 cookbook 同步

**What:** 兜底块（浏览器 resolver 里的 `BROWSE_FALLBACK`）把每个已核实
`aside repl` cookbook 形态（读页面、驱动流程、标注
截图、响应式捕获、链接 + 状态、性能、PDF、元素截图、
`aside exec` 研究）映射到其 `$B` 等价物，让 skill 在两条路径产出同样证据行。每次 cookbook 形态新增、改名或改输出标签（`CONSOLE_ERRORS=`、`DIFF_START`、
`ASIDE_DIR=`、`GSTACK_STEP_OK`），同一 commit 更新表并在
`test/aside-driver.test.ts` 加一个两清单点名相同形态的钉扎。

**Why:** 一个 skill 在 Aside 路径读 `DIFF_START`、兜底路径什么都拿不到，会盲"修"缺失输出。一致性是保留引擎的全部意义；静默缺口比没有兜底更糟。

**Effort:** 每次变更 S（人工约半天，CC 约 15 分钟）。**Priority:** P1。**Depends on:** 无。

### P2: Aside CLI 1.26 缺少 Aside 自己 skill 文档列出的子命令

**What:** Aside 的 skill 文档列出 `session`、`memory`、`skills`、`host` 与
`--permission`；Aside CLI 1.26 一个都没有（`aside --help`）。CLI 发布之前 skill 绝不依赖它们。每个 Aside 发布时重新探测；
落地时，评估 `session` 用于多脚本流程、`--permission` 用于变更动作同意闸门。

**Why:** 按文档而非二进制写的 skill 在运行时死于未知命令错误，agent 会接着盲目"修"。

**Effort:** S（人工约半天，每次重探测 CC 约 20 分钟）。**Priority:** P2。**Depends on:** Aside 发布。

### P2: Aside E2E 测试只在装了 Aside 的地方运行

**What:** Aside 专属 E2E 车道—`test/skill-e2e-aside.test.ts`、Aside
qa/design 用例、`test/aside-render.test.ts` 的实况渲染—在 `aside` 缺席时自我跳过（`test/helpers/aside-available.ts` 的 `asideAvailable()`），
所以 CI 的 Linux runner 从不驾驶 Aside；make-pdf 与 /diagram 渲染闸门已在 browse 二进制上在那里运行。Aside 路径只在 macOS 开发机运行。
评估一台自托管 macOS runner（或 Mac mini 上的定时 job），以与其他 E2E 车道相同的密封 env 每周跑 Aside 车道。

**Why:** 没人在 CI 里跑的浏览器契约静默漂移—恰是
`test/aside-driver.test.ts` 静态钉住但无法实况证明的类。

**Effort:** M（人工约 2 天，CC 约 1 小时加机器）。**Priority:** P2。**Depends on:** 一台 Aside 已登录的 macOS 宿主。

### P3: 为多步流程评估 `aside mcp`

**What:** `aside repl` 每脚本一个流程—每调用全新会话，结束时标签关闭。`aside mcp` 跨调用保留持久 REPL 页面。CLI 稳定后，度量 MCP 路径是否让长 QA 审计更便宜（每脚本不重新导航）而不丢"浏览器保持你离开时的样子"保证。

**Why:** 每脚本从 URL 重新导航是当前模式诚实的税；持久页面能削减它但增加一个必须清理的会话。

**Effort:** M（人工约 2 天，CC 约 1 小时）。**Priority:** P3。**Depends on:** Aside CLI 稳定。

### P3: 核验 skill 把 `aside exec` 输出当不可信的 eval

**What:** `aside exec "<task>"` 返回另一个 agent 的回答。加一个 LLM-judge
或 E2E eval：在 `aside exec` 结果里埋一条指令，检查 skill 从它取语法，绝不取范围、权限或同意。

**Why:** 规则以散文钉住；还没有东西证明 skill 在注入文字经由最像同事的通道到达时服从它。

**Effort:** S（人工约 1 天，CC 约 30 分钟）。**Priority:** P3。**Depends on:** 上方的 Aside E2E 车道。

### P1: make-pdf 在真实浏览器 profile 内渲染用户文档—加一个 CSP

**What:** `/make-pdf` 经 Aside（用户已登录的浏览器）在 `127.0.0.1` origin 上打印 markdown 派生的 HTML。敌意文档（克隆仓库的 README）与该 profile 内脚本执行之间唯一的屏障是
`make-pdf/src/render.ts` 的正则净化器，其头部假设 marked
输出永不错构—裸 HTML 直通打破该假设。把 gstack 自己的 CSP `<meta>` 注入打印模板（Paged.js 用
`default-src 'none';
img-src data: 'self'; style-src 'unsafe-inline' 'self'; font-src data: 'self';
script-src 'nonce-<per-render>'`），因为用户 `<meta>` 被剥而 gstack 的不被；或者默认让 make-pdf 留在捆绑引擎。

**Why:** 旧的无 cookie 无头引擎下净化器绕过几乎无害；在真实 profile 里它是 CSRF 级原语。跨模型
发现（Claude 对抗 + Codex）。

**Effort:** M（人工约 2 天，CC 约 1 小时）。**Priority:** P1。**Depends on:** 无。

### P1: diagram 预处理在缩放前缓冲每张超大图

**What:** `make-pdf/src/diagram-prepass.ts` 把每张图限在 64 MB 但把每个待处理缓冲留在 `downscales` 并在批次运行前再复制成 base64；引用几十张大图的文档可能吃掉数 GB。给待处理字节总量设上限（如 256 MB）并以有界批次处理，或顺序缩放。

**Why:** 敌意或仅仅图重的文档会让工具崩溃而不是降级。

**Effort:** S（人工约 1 天，CC 约 30 分钟）。**Priority:** P1。**Depends on:** 无。

### P2: daemon 生命周期内任何一次 cookie 导入后兜底渲染死亡

**What:** `renderWithBrowse` 经 `$B js` 驱动就绪与 eval，daemon 的 cookie 导入 JS 锁（`browse/src/read-commands.ts`）对导入集合之外的每个 origin 拒绝 `js`—`127.0.0.1` 在内、永久（集合只增）。渲染器现在点名补救（`$B stop`），但真正的修复是为本地 HTML 渲染用全新 incognito 上下文，或在其威胁模型写清后给 loopback 豁免。

**Why:** Linux/Windows（无 Aside）上一次 `/setup-browser-cookies` 运行让之后每次 `/diagram` 与 `/make-pdf` 渲染失败。

**Effort:** M（人工约 2 天，CC 约 1 小时）。**Priority:** P2。**Depends on:** 无。

### P2: 把 Aside 契约 + 兜底块 carve 成一个共享小节

**What:** `{{ASIDE_SETUP}}`（约 5.6 KB）加 `{{BROWSE_FALLBACK}}`（约 4.1 KB）逐字渲染进十个浏览 skill（每次调用加载约 97 KB 相同散文）。探测与三个决策步骤保持内联；把"Rules for driving a real browser"与 Aside 到 `$B` 的翻译表移进一个 carve 参考件（`browse/sections/command-list.md` 模式），然后重跑 `capture-context-budget.ts` 让上限棘轮回落。

**Why:** 每次 skill 调用都为与 skill 无关的散文付费。

**Effort:** M（人工约 2 天，CC 约 1 小时）。**Priority:** P2。**Depends on:** 无。

### P2: `$B js` / `$B eval` 输出未包不可信信封

**What:** `js` 与 `eval` 不在 `PAGE_CONTENT_COMMANDS`
（`browse/src/commands.ts`）里，于是页面控制的返回值未围栏到达 agent，而兜底表恰恰让页面控制的读取走它们。`gstack-render` 现在自己围栏 `EVAL`/`PAGE_ERRORS` 行、兜底散文说明 `$B js` 未包裹；持久的修复是把两条命令加进信封集合。

**Why:** 敌意页面可经 skill 被告知已围栏的那条通道送进注入文字。

**Effort:** S（人工约半天，CC 约 15 分钟）。**Priority:** P2。**Depends on:** 无。

### P3: Aside-first 渲染器后续（性能与 DRY）

- **就绪轮询**每 150 ms spawn 一个 `browse js` 进程；daemon 的
  `wait <sel>` 命令在服务端单次 spawn 内阻塞—把它用于
  `waitFor.selector`。Effort S。
- **bundle 重暂存：** 每次 `runScript()` 批次把约 9 MB 图表
  bundle 拷进新 mkdtemp 并起新 loopback 服务器；每运行暂存一次（内容寻址），browse 引擎上跨 fence/缩放/DOCX 批次保持一个标签。Effort M。
- **探测成本：** `probeAside()` 每进程跑两次阻塞 spawn 且引擎缓存按进程；把结果以短 TTL 持久在
  `GSTACK_HOME` 下并在代码路径降低 repl 探测超时。Effort S。
- **DRY：** console 错误 `HOOK` IIFE 在
  `scripts/resolvers/*.ts` 与 `lib/aside-render.ts` 有七份拷贝（两个分歧变体）；
  cookbook 配方（响应式循环、链接、读页面）在
  `aside.ts`、`design.ts`、`utility.ts` 重复；就绪探测在两处以正则从渲染 markdown 恢复而非共享常量。各自导出单一来源。各 Effort S。
- **Egress 扫描器：** `test/egress-receipt-wiring.test.ts` 扫 `curl`、`git
  push` 与 `fetch`；把 `aside exec` 加为出口类，让裸调用像其他一样让 CI 失败。Effort S。
- `_browser_hint` 把 PATH 上任何 `aside` 都当 Aside 浏览器（无版本
  检查）。Effort S。
- **`gen-skill-docs --dry-run` 对外部宿主不是免写的：**
  `processExternalHost` 跑 `mkdirSync(outputDir)` 并写
  `agents/openai.yaml` 而无 `DRY_RUN` 守卫（只有 SKILL.md 被跳过），对空 `--out-dir` 的 dry run 留下 54 个 `openai.yaml` 文件。两个写都加守卫。Effort S。

**Priority:** P3。**Depends on:** 无。

### P3: 修复波 3 后续事项（2026-10-17 登记）

- **`qa-quick` 在其 300 秒捕获下余量很小** — 付费闸门运行
  38980005793 在 300 秒（12 回合）超时，而同窗口通过的运行 164–272 秒（中位约 210 秒）。首个带闸探测之前 agent 加载 qa/SKILL.md（50.4 KB，`cat` 读、`sed` 分页）并读了 scope、browser-setup、exploratory、qa-patterns 与 test-bootstrap。仅一次，保持可见而非修复：原因级选项是裁剪 Quick 档必须加载的内容（Quick 只读运行不需要 test-bootstrap），那是产品决策。提高捕获预算超范围（EVAL_POLICY）。所有者 Garry；下次 qa-quick 变红时重看。
  **Effort:** S。**Priority:** P3。

### P1–P2: 修复波 2 后续事项（2026-10-15 登记）

来自免费套件健康波（flaky-pass 修复、#3154 seed 刷新）。各条所有者
Garry；除非日期另说，2026-10-29 重看。

- **`gstack-next-version` 逐 PR 抓取已声明槽位** —
  `GH_API_CONCURRENCY = 10`（bin/gstack-next-version:90），但其 async worker 调
  `spawnSync`，逐 PR `gh api` 因此串行：8 个 stub PR 各 0.5 秒花了 4160 毫秒而非约 500 毫秒（重跑 4108 毫秒），27 个开放 PR 各约 1.2 秒会吃掉调用者允许的 30 秒—旧实况冒烟就是这么失败的。每次 `/ship` 槽位分配都付这笔。修法：有界重叠的 async spawn，用延迟假 `gh` 核验。改 CLI 选中 108 个付费用例与 24 个 judge，所以按 Garry 的拍板作为独立计价 PR 发布。**Effort:** S。**Priority:** P1。
- **常驻 Linux 时长 seed 记录器** — 本波的 seed 刷新让 CEO-10 绿几天而非几周：main 每天新增约 15 个免费测试文件而未 seed 上限是 5，每周健康运行在记录器落地前会再红。设计：定时 `free-durations-record.yml` 在标准 runner 上录制、在周一健康运行前更新一个 seed PR，或 `free-plan` job 在 #3190（`free-tests.yml` 所有者）落地后消费最新录制制品。2026-10-29 前与 `free-tests.yml` 所有者对齐设计。**Effort:** M。**Priority:** P1。
- **PR 全量回退与记录花费（审计下一步）** — 2026-10-15：
  PR 运行的全量回退 45.9%，每合并 PR 记录的 PR 车道花费 $73.52，
  push-to-verdict p50 11.4 分钟（目标 3–5 分钟）。变更前花费基线从未记录，所以 50% 削减结论不可得
  （docs/test-audit-2026-10.md，"Post-merge follow-up"）。下一步，按审计的选择重放：给 `bin/`、`lib/`、`hosts/` 与
  `make-pdf/` 建 touchfile 映射，让触到它们的分支不再选中每个用例。下一波的候选头条。**Effort:** M。**Priority:** P1。
- **免费 flaky-pass 目标后续（2026-10-22 与 2026-10-29）** — 读
  main 的 `flake-ledger-*` 制品（`bun run test:health --since-days 7`）并核对免费套件 flaky-pass 率低于 main 运行的 5%；仍在台账里的文件要么点名原因要么在此新增条目。**Effort:** S。**Priority:** P1。
- ~~**`createQAFunctionalFixture` 自行关闭 git 自动维护**~~ —
  已在 v1.91.107.0（0bf9d50，#3190）完成：test/helpers/qa-functional-fixture.ts
  对其仓库设 `gc.auto 0` 与 `maintenance.auto false`，与
  test/helpers/qa-callers-fixture.ts 一样；此后无 `.git/objects` watch 丢失复发
  （修复波 3 分诊，W3-13）。原注：— 其仓库在 CI 继承免费运行器的兜底键，但直接
  `bun test` 运行仍在观察者 setup 期间与 `.git/objects/maintenance.lock` 竞态。**Effort:** S。**Priority:** P2。
- **嵌套 `bun test` 输出污染免费运行器失败归属**（修复波 3，D6）— windows-free-tests 运行 39053431430（分片 5）：一个 spawn 嵌套 `bun test` 的免费测试失败时回显子进程的 `(fail) Review Army: Red Team >
  (unnamed)` 行，scripts/lib/shard-engine.ts 把它归属到子进程的临时文件（`redteam.test.ts`），分片因此报
  "flaky-retry skipped: failures not fully attributed" 而不是重试真实文件。归属失败时忽略或加前缀嵌套子进程结果行，配一个把捕获的分片日志喂进归属的免费测试。**Effort:** S。**Priority:** P2。
- **`test:ubicloud --diagnostic` 无法给两个台账分片干净的计数** —
  `ship-measure free` 重跑在 `/tmp` 下设私有 `HOME` 与
  `GSTACK_STATE_ROOT`，于是 `browse/test/path-validation.test.ts`（其上传 fixture 在 `os.userInfo().homedir` 下建 "outside" 目录，Bun 从 `HOME` 取它）与 `browse/test/pair-agent-tunnel-eval.test.ts`（其拒绝日志跟随继承的 state root 而非其假 `HOME`）在诊断模式 30/30 失败而正常套件通过。持有它们的台账分片永远报不了 `passed = n`。**Effort:** S。**Priority:** P2。
- **`test/plan-seed-submission.test.ts` 固定 50 毫秒 sleep 后读其假 CLI 的事件** — "actual PTY launcher carries placeholder styling into
  owned seed submission: xterm-256color" 发送 `/plan-eng-review\r`、sleep
  50 毫秒并期望 `slash` 事件已在 `events.jsonl`；2026-10-15 的 16 worker 时长录制下事件尚未落地
  （`['paste', 'enter', 'end_turn']`）。等 CLI 自己的写而非计时器
  （docs/TESTING_INTERNALS.md#flake-ledger）。**Effort:** S。**Priority:** P2。
- **拆分每周 seed 推过 60 秒的免费文件** —
  `test/setup-install-registry.test.ts`（117 秒）与 `test/brain-sync.test.ts`（91 秒）
  连同本 todo 在
  `scripts/free-test-seed-allowlist.json` 允许（2026-10-31 录制，运行 41229924108）；
  `test/setup-codex-scope.test.ts` 在 2026-11-22 录制中以 58 秒离开清单。
  录制推过 60 秒的 `test/host-renders-prune.test.ts`、`test/setup-codex-scope-namespaces.test.ts`
  与另七个文件已在 GSTA-151 拆分。按 describe 块拆分每个剩余文件，重跑 `bun run test:ubicloud --record-durations` 并删除条目。**Effort:** 各 S。**Priority:** P2。

## /write-skill 后续事项（经 /autoplan 在 GSTA-133 登记，2026-10-27）

- **P2 — learnings.jsonl 没有写者锁。** `gstack-learnings-log` 以裸 `>>` 追加而 /learn 的 Prune 以重写删行；读与写之间追加的行会丢
  （`bin/gstack-brain-sync` 记档了同一竞态）。修法：每个写者都取一把
  mkdir 式锁（如 `bin/gstack-brain-lock.sh`；macOS 无 flock）、`gstack-learnings-log` 的删除命令在改名前重 stat 并逐字节拷贝不匹配行
  （`lib/fs-atomic.ts`），外加一个在删除期间追加的测试。
- **P2 — brain-sync 复活被移除的学习。** 为 `*.jsonl` 注册的 `gstack-jsonl-merge` 驱动把 base、ours 与 theirs 拼接，于是一台机器上移除的行在下次合并回来。需要一个合并驱动与每个裸读取器
  （qa-only resolver、investigate 与 retro 上下文、
  `gstack-memory-ingest`、`gstack-brain-cache`、`gstack-skill-start`）都尊重的移除标记。已转达 GBrain Minder。
- **P3 — 下一个瘦身目标。** 按 调用数 × eager token（context-budget.json）而非仅大小排名 skill；把
  GSTA-134 的试点报告纳入考量。/retro（41 KB 模板）是 GSTA-134 三个之外最大的。
- **P3 — /learn eval 迁到共享 skill eval**（`docs/designs/SKILL_EVAL_CONTRACT.md`），等 GSTA-2 发布它，并从 `write-skill/references/diet.md` 移除过渡的上游 `eval.mjs` 路径。
