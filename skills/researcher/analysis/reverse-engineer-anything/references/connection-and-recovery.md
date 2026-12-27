> **中文汉化版** · 上游：[morluto/rea](https://github.com/morluto/rea) · 原文件：`.agents/skills/reverse-engineer-anything/references/connection-and-recovery.md` · License: MIT
> 翻译日期：2026-12-27 · 同步状态：上游 HEAD（2026-12-27 快照）· AI 辅助翻译 + 人工校对
> 术语以 [GLOSSARY.md](../../../../../GLOSSARY.md) 为准；代码块、命令与 frontmatter 字段名保持原文。本文件为翻译作品，非上游官方中文版。

# 连接与任务恢复

仅在出现已观测到的连接、命令、审批或 provider 阻塞时阅读本指南。始终围绕用户的目标与问题。说明是什么阻碍了操作以及下一步该做什么；修复后继续调查。

下述命令使用已安装的 `rea`。不可用且获取 REA 已获授权时，使用 `SKILL.md` 中的包调用方式。以所连服务器的 schema 与已装 CLI 的帮助为准，不要假设仓库 main 与旧版本暴露相同的参数。工具名前缀属于客户端：在其实际工具列表与服务器关联中确认规范的 REA 操作，再断定它不存在。仅凭共享前缀不能确立审批通配符覆盖哪台服务器。见[客户端工具名与发现](https://github.com/morluto/rea/blob/main/docs/getting-started/client-configuration.md#client-tool-names-and-discovery)。

## 依据观测到的故障选择补救

| 观测                                                             | 含义与下一步                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| --------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 当前会话中没有 REA 工具                                          | 若 REA 以客户端插件方式安装，参照下文插件章节。否则用 `rea doctor --client codex --json` 检查注册。仅安装 skill 不会注册 MCP。                                                                                                                                                                                                                                                                                                                        |
| 注册缺失、畸形或过期                                             | 准备有范围限定的 setup 计划；只应用已授权的变更并保留备份。                                                                                                                                                                                                                                                                                                                                                                                           |
| 注册一致但没有已连接工具                                         | 重启/重连客户端。doctor 检查注册；它无法确立当前 agent 的连接。重连失败时检查客户端的启动错误。                                                                                                                                                                                                                                                                                                                                                       |
| MCP 连接断开或 REA 无法启动                                      | 遵循[恢复阶梯](#recovery-ladder)。doctor 自身无法恢复活连接。                                                                                                                                                                                                                                                                                                                                                                                        |
| `MCP tool call requires approval, but approval policy is never`  | Codex 在 REA 执行前拒绝了该调用。不要为此客户端策略决定安装引擎或重复 setup。见下文审批章节。                                                                                                                                                                                                                                                                                                                                                         |
| REA 返回 `provider_unavailable` 或不可用工具条目                 | 读取该操作的 provider 诊断或 `binary_session.result.tool_availability`。展开每组的工具名，除非组级覆盖，否则继承共享客户端要求。使用该操作的可用性、原因与修复建议；完整的工具目录不代表每个操作都可用。`{"detail": "complete"}` 只用于 provider 诊断。                                                                                                                                                                                                  |
| 子 shell 中缺少 `rea`，或 Node 不兼容                            | 检查实际的 shell PATH 与启动器/运行时。prefix 安装可能不在登录 shell 的 PATH 中；这不代表 MCP 注册损坏。                                                                                                                                                                                                                                                                                                                                              |

客户端无法启动其 shell/沙箱 helper 或读取已安装 skill 时，检查其启动诊断。例如 CODEX_HOME 在 `/tmp` 下时，Codex 可能拒绝 helper 别名；改用 OS 临时目录之外的已授权 profile。REA setup 无法修复客户端的执行器。保留沙箱，不要为了让分析命令跑通而悄悄禁用它。

静态 JavaScript 与普通 ZIP 清单既不需要 Hopper 也不需要 Ghidra。HAR 检查是离线的，不需要活浏览器。原生反编译、Android 分析与固件提取各有自备前提。受支持的清单/静态证据能回答部分问题时就用它，不可用的证据另行说明。不要替换成别的目标。普通 shell 工具得到的观测要如实标注；只有真正的 REA 输出才是 REA Evidence。

## 区分客户端与服务器截止时间

宿主消息如 `timed out awaiting tools/call` 且没有 REA 结果，意味着客户端的截止时间在结果到达前到期。它不能确立 REA 已完成、已成功取消或已释放全部资源。不要原样重复该分析。仅在有用时检查可用的会话/provider 状态与保留的 Evidence；空闲的 `binary_session` 不证明每个无目标操作都已停止。绝不编造缺失的 Evidence 引用。

让宿主工具的截止时间覆盖执行、取消/清理与响应投递。Codex 中的设置是 `mcp_servers.<server-id>.tool_timeout_sec`，单位是**秒**，不是 `startup_timeout_sec`。按实际操作预算与余量取值，不要用万能超时。见[官方 MCP 配置参考](https://learn.chatgpt.com/docs/extend/mcp?surface=cli)。仅在授权范围内应用配置变更，保留无关条目与备份；按宿主要求重连/重启。配置不可编辑时，报告所需的设置，或使用已授权的 CLI 回退。不要悄悄扩大权限或更换目标。

REA 返回 `provider_timeout` 则意味着**服务器/provider**到达其截止时间。在[恢复阶梯](#recovery-ladder)规则下遵循其 `remediation.action`，复用可访问的部分 Evidence，并在重试前解决已报告的不完整清理。只调高客户端截止时间改变不了这个服务器预算。对静态 JavaScript，`analysis_timeout_ms`（CLI `rea analyze-javascript-application <path>
--analysis-timeout-ms <milliseconds>`）以**毫秒**控制每个源的启动、分析与传输截止时间。任务允许时增大该预算或减少语义工作量 / 选定已清点的精确 `source_paths`；见[源选择](javascript-applications.md#javascript-and-electron-application-artifacts)。每源预算并不约束整个多源应用的耗时。部分 Evidence 检查可以避免重算；读取器不可用本身不是阻止一次已修正静态分析重试的理由。`rea analyze <path>` 简写对静态 JavaScript ASAR 或目录目标同样接受 `--analysis-timeout-ms`。

参数无效时，用所连工具当前的输入 schema 或已装 CLI 的命令帮助。目录过期就刷新；不要从旧 skill 猜字段，也不要为修一个字段而返回整个目录。重试前修正所有被报告的字段。

## 恢复阶梯

遵循返回的修复建议。仅当那段文本明确推荐修改时才改请求字段或 `REA_*` 设置。文中说该值在启动时读取，才重启 REA。"某控件不会提高上限"的表述不是修改它的建议。不要发明设置。除非修复建议这么说，宿主内存与 `NODE_OPTIONS` 不会提高 REA 准入。

- MCP 连接断开：仅当该调用可安全重复或已知未开始执行时重试一次。它可能已改变目标或再次失败时，告知用户 REA 连接失败并请其重启 MCP 客户端。不要为断连本身运行 `rea doctor`。
- REA 无法建立连接：重试一次，然后告知用户并请其重启 MCP 客户端。REA 无法启动或重启后工具仍缺失时运行 `rea doctor`。启动失败返回同样结果时不要重试。
- `cleanup_incomplete`，或错误详情中有保留的清理归属者：重试那个确切的清理归属者。该归属者确认释放之前，不要启动需要那些资源的新工作。重复原始调用不属于这次重试。
- 容量，结果为 `resource_constraint` 且 `retryable` 为 true：等待活动准入结束，然后在报告的限额内重试。不要为腾出槽位重启 REA。
- `configuration_invalid`：错误报告 `update_mode: "runtime"` 时，对该设置调 `update_analysis_settings`。报告 `update_mode: "parameter"` 时，修改该调用的参数；setter 不接受它。否则在启动 REA 的环境（shell 或 MCP 注册）中修正所指名的设置，再启动 REA。运行 `rea doctor` 查看 `runtime-configuration:` 检查。注册必须携带新设置时对该客户端重跑 `rea setup`，然后重连。
- `invalid_request`：按当前 schema 修正被报告的字段。不要原样重复调用。

### 目标失败

出现 `details.failure_kind` 时用它识别失败，用顶层 `retry_class` 决定是否重复调用。用 `details.path` 识别受影响的输入，用 `details.reason` 向用户解释失败。REA 7.0 用 `details.failure_kind` 取代了 `details.format_failure`。例如 `unsupported_target` 可以标识 `malformed` 或 `truncated` 的输入。`host_io_failed` 结果标识 I/O 失败。部分结果先读报告的覆盖与限制，再决定是否需要更多工作。

- `changed`（`artifact_changed`，`retry_class: "same_call"`）：输入在读取期间变化。等待其稳定后带退避重试。
- `integrity`（`target_integrity_mismatch`，`retry_class: "never"`）：校验和或 digest 不匹配。重新获取新副本后再试。
- `artifact_operation_failed` 且 `details.integrity_check: "admitted-identity"`：选定目标已不再匹配会话打开时的那个。确认意图中的目标并重新打开，再重试该操作。

## REA 以客户端插件方式安装

Claude Code、Codex 或 Cursor Marketplace 插件拥有自己的 `rea` 服务器与本 skill。doctor 的 `--client` 与 `--skill` 检查以及 `rea setup` 只读写 setup 归属的状态，因此对插件-only 安装它们报告 `missing`，执行 setup 反而会加出第二个 `rea` 服务器。本 skill 由插件加载、或客户端列出 `rea` 插件时，不要为缺失的工具准备 setup 计划。改为：

- 用客户端自己的列表确认插件已安装并启用：Claude Code 中的 `claude plugin list` 与 `/mcp`，Codex 中的 `codex plugin list`，Marketplace 安装看 Cursor 的插件设置。
- 重启或重连客户端，工具仍缺失时读取其对 `rea` 服务器的启动错误。Claude Code 与 Codex 启动插件捆绑的运行时；构建缺失或版本不匹配需要重装，或从源码开发时全新构建。Cursor Marketplace 安装按插件 `mcp.json` 中固定的版本启动 `npx`。下载失败需要能访问那个已发布版本。
- 通过所连服务器的 `binary_session.result.tool_availability` 检查分析引擎。shell 中运行 `rea doctor --provider <id> --json` 报告的是该 shell 的环境，可能与客户端给插件服务器的环境不同。仍要通过包运行器执行时，用插件 manifest 服务器条目固定的版本（`rea-agents@<version>`），不要用 `@latest`，以匹配插件启动的服务器。

仅当用户想要 setup 归属的注册而不是插件时，才用下文的 setup 修复，并先移除或停用插件。

### 更新客户端插件

- 在 Claude Code 中，打开 `/plugin`，选 **Installed**，选 **rea**，然后选 **Update now**。
- 在 Codex CLI 中，REA 安装自 REA Git marketplace 时，运行 `codex plugin marketplace upgrade rea`，然后运行 `codex plugin add rea@rea`。
- 在 Cursor 中，让编辑器窗口获得焦点以便 Marketplace 刷新 REA。在 **Settings → Plugins** 中确认 REA 已启用。

客户端应用更新后，启动新 agent 以加载新 skill 与服务器。

## 需要时修复注册

对 Codex：

```bash
rea doctor --client codex --json
rea setup --client codex --dry-run --json
```

使用当前受支持客户端的 ID：`claude_code`、`claude_desktop`、`codex`、`cursor`、`codebuddy`、`cline`、`gemini_cli`、`windsurf`、`devin`、`opencode`、`antigravity`、`copilot_cli`、`commandcode`、`qwen_code`、`kimi`、`vscode`、`trae`、`workbuddy`、`lm_studio`、`grok_build`、`omp`、`pi`、`hermes`、`qoder`、`droid`、`zcode`、`dsh`、`freebuff`、`cline_vscode`、`cline_vscode_insiders`、`cline_vscodium`、`cline_cursor`、`cline_windsurf`、`kiro`、`mastracode`、`zed`、`amp`、`mcporter`、`fx`、`junie`、`goose`、`kilo`、`muse`、`vibe` 或 `grok_bot`。不确定时先检查 `doctor --json` 再选范围。`grok_bot` 使用聊天注册步骤而非本地 `mcp.json`。对 VS Code 当前的 Copilot harness，选 `copilot_cli` 或 `github-copilot`。`vscode` 与 `vscode_local` 拼法选择已弃用的 Local harness。不支持的客户端，用选定安装的绝对运行时与入口脚本做手动 stdio 注册，或继续走 CLI。从目标项目之外的可信目录获取软件包。注册使用包运行器期间，保持该安装及其运行时可用。

展示计划中确切的路径、备份、变更与捆绑 skill 替换。该具体范围未获授权时先取得写入批准，再用 `rea setup --client codex --yes` 应用同一范围。仅在单独需要且明确批准时加 `--install-hopper`。不要安装或升级无关前提。重启/重连后确认工具确实出现，再恢复原任务。工具仍缺失时检查启动失败原因，而不是在 setup 里循环。

## Codex 工具审批独立于 REA 就绪状态

REA 工具没有权限授予握手。Codex 仍可能要求审批，因为某操作会创建归属资源、启动 helper 或有清理效果。已宣告的工具或成功的 doctor 结果都不能推翻该客户端策略。仅 `workspace-write` 解决不了 MCP 审批拒绝，`approval_policy = "never"` 也不代表每个 MCP 工具都已预批准。

交互审批可用时，对请求的操作使用客户端的审批流程。无人值守运行时，执行环境允许就走已授权的 CLI 工作流，或报告被阻塞的操作与继续所需的审批。不要重试同一个被拒调用、悄悄扩大审批，或把 MCP 效果改写成只读。

运营者明确想在一次性的 Codex profile 中预批准具名操作时，当前 Codex 支持按工具配置。例如开与关分析会话可以独立限定：

```toml
[mcp_servers.rea.tools.open_binary]
approval_mode = "approve"

[mcp_servers.rea.tools.close_binary]
approval_mode = "approve"
```

使用真实的服务器 ID，且只批准其效果已获认可的操作；本例不批准检查、提取或运行时执行。写配置前展示拟议的修改并保留无关条目与备份。托管策略可以约束客户端设置。已装客户端支持的设置见 [Codex 配置参考](https://learn.chatgpt.com/docs/config-file/config-reference)。这是可选的恢复手段，不是每个 REA 任务的前提。

## 修复可编辑的 REA 限额

预算拒绝返回 `details.refusal` 或 `details.limit` 时，用报告的控件与 `remediation.action` 决定下一步。

- `fixed_ceiling`：遵循报告的收窄建议。可调值已在最大值、或 `required_value` 超过该最大值时，同样要收窄请求或换更小的输入。
- 每调用的 `parameter` 或可调 `control`：在报告的范围内传更大的值，存在 `required_value` 时至少取该值。
- 可编辑的 `rea-runtime` 设置：用 `update_analysis_settings`，`changes` 条目指名 `setting`、`action: "set"` 与 `value`。`rea-invocation`：在下一个命令上传报告的 `parameter`，或在启动前设置报告的 `environment`。

运行时默认只影响新工作；显式的每调用参数优先，被选中时必须直接修正。Reset 恢复启动值。更新在目标 close/open 后保留，REA 重启后消失。它们不改宿主截止时间、响应缓冲、注册或固定限额。见[限额与恢复](https://github.com/morluto/rea/blob/main/docs/reference/limits-and-recovery.md#what-agents-do)。

## 通过已安装的 CLI 继续

仅当启动器失败时才检查命令环境：

```bash
command -v rea
command -v node
node --version
rea --version
```

子 shell 丢失 prefix 安装时，在 PATH 上用受支持的既有 Node，按已知安装路径调用公共启动器。避开内部 `dist/cli.js` 入口或全局工具链变更。shell 解析不了 `rea` 时，MCP 可能仍有自己的有效启动器。

对用户提供的 JavaScript 目录树或 ASAR，在已授权工作区选定输出文件，先保存完整 Evidence 再读视图：

```bash
rea analyze-javascript-application /absolute/path/to/app --detail complete --json > app-evidence.json
rea inspect-analysis-view '{"source":{"kind":"evidence-file","path":"app-evidence.json"},"view":{"kind":"summary"}}'
```

第一条命令把完整 Evidence 写入磁盘。第二条读取该文件并打印摘要。模块页或条目用同一文件源，视图取自 [JavaScript 配方](javascript-applications.md)。保留图覆盖、限制与未知项。原生 CLI 分析仍需要其选定的引擎，所有 CLI 操作都沿用宿主的执行权限。
