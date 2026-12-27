> **中文汉化版** · 上游：[morluto/rea](https://github.com/morluto/rea) · 原文件：`.agents/skills/reverse-engineer-anything/references/javascript-applications.md` · License: MIT
> 翻译日期：2026-12-27 · 同步状态：上游 HEAD（2026-12-27 快照）· AI 辅助翻译 + 人工校对
> 术语以 [GLOSSARY.md](../../../../../GLOSSARY.md) 为准；代码块、命令与 frontmatter 字段名保持原文。本文件为翻译作品，非上游官方中文版。

# JavaScript 与 Electron 应用产物

对需要可读源码恢复的已捕获或已打包 JavaScript，按宿主支持情况选择工作流：

- **受支持的 Linux x64 宿主（可用集成恢复）：** 用 `recover_javascript_sources`，带绝对 `path` 且不给 `output_directory`。需要时在 `additional_paths` 提供相关的运行时/共享/懒加载文件，然后对返回的 `analysis_input` 目录一并分析。每个输入保留自己的快照、digest 与字节区间来源；输入与恢复出的代码绝不执行。恢复需要调用方在 Linux x64 上自备 Wakaru 与 `prlimit`；见[恢复指南](https://github.com/morluto/rea/blob/main/docs/guides/javascript/javascript-recovery.md)。
- **不受支持的宿主（例如 Windows）：** 恢复工具已产出 modules 目录时，对该目录用 `analyze_javascript_application`。见[不受支持宿主上的手动恢复](https://github.com/morluto/rea/blob/main/docs/guides/javascript/javascript-recovery.md#unsupported-hosts-and-manual-recovery-example-windows)。

对操作者提供的 ASAR 或已提取目录树，直接使用 `analyze_javascript_application`。问题涉及已知源码路径且所连 schema 宣告 `source_paths` 时，选定已清点的确切路径，如 `["package.json", "main.js", "preload.js"]`。配套的 manifest 或 source map 要显式包含；依赖不会被隐式分析。REA 保留完整的产物清单与身份，但只读取并分析选定文件的源文本。结果与摘要记录 `source_selection`；范围之外的文件及其关系保持未知，因此部分应用覆盖不代表选定的源失败。两条静态应用 CLI 路由都可重复 `--source-path`；选择太长塞不进一条命令时，用 `--source-paths-json` 配 JSON 文件。问题需要完整应用分析时省略选择；`source_paths: []` 是无效值，不是"不过滤的请求"。`detail: "summary"` 减少交付量，并不减少分析工作量。

要在打包的 `app.asar` 中定位成员路径，调用 `open_binary` 后用 `detail: "summary"` 调 `inspect_artifact`。用 `normalized_result.parent_evidence_id` 配 `inspect_analysis_view` 找成员路径。把选定路径作为 `source_paths` 传给 `analyze_javascript_application`。收窄源选择会减少分析工作量。清单仍会检查整个归档。

重签名后未打包伴随文件与其声明的 digest 不一致、且你打算保留这些矛盾时，给 `inspect_artifact`、`analyze_javascript_application` 与 `extract_artifact` 传 `integrity_policy: "record-and-continue"`。默认的 `fail` 策略在操作遇到矛盾时返回 `artifact_integrity_mismatch`，包括初始清单。

ASAR 头/索引准入默认 16 MiB / 16777216 字节；准入错误会指名 `asar.max_header_bytes` 及其界限（最多 256 MiB）。用该设置、`action: "set"` 与足够的字节调 `update_analysis_settings`，然后重试同一整档请求。不需要任何检查或重启 REA。`REA_ASAR_MAX_HEADER_BYTES` 为未来的 REA 进程播种。`source_paths`、`detail` 与 `max_heap_mb` 不能绕过或抬高头准入。运行时 JavaScript 超时/堆默认同样可编辑；显式的每调用 `analysis_timeout_ms` 与 `max_heap_mb` 优先。

精确的 `#alias` 说明符经由导入器所在包的 `imports` 映射解析到包内文件；嵌套的 `node_modules` 包使用自己的映射。通配、递归与外部包的导入目标保持未解析，并带有该限制。大小未知或很大且所连 schema 宣告 `detail` 时，请求 `detail: "summary"`。它返回一条带独立 ID 的 `inspect_analysis_view` Evidence 记录，以及指向完整保留应用分析的 `normalized_result.parent_evidence_id`。Source map 内容属于该静态分析。读取发现、覆盖、限制与未知项，然后跟进某个未答的具体问题。没有 `detail` 的旧服务器在放得下时内联返回完整应用 Evidence。

所连 schema 宣告 `max_heap_mb` 与 `analysis_timeout_ms` 时，它们选定隔离源分析器的 old-space 堆与每源截止时间。默认 1024 MiB 与 300000 ms。它们不改变 MCP 进程堆或客户端的工具截止时间。宿主超时且无 REA 输出时，用[截止时间恢复指南](connection-and-recovery.md#distinguish-client-and-server-deadlines)，而不是抬高服务器预算。Bun 宿主的 REA 不强制堆选择；Windows 上它改为把分析器提交内存限制到该选择加 512 MiB 运行时预留。资源受限的分析会保留已完成的静态事实，并报告带具体未知范围的部分语义覆盖；这不代表源文件畸形。重试某个源之前先检查这些限制。展开的关系超出父级可用内存时，检查该文件的 modules 条目视图中的保留 `static_analysis` 与 `semantic_module_analysis`。即使图链接未知，这些事实仍然可用。累计结果耗尽可能在每个文件检查完之前停止分析；清单与剩余未知范围可以区分该情形。源分析开始之后的超时或取消，会在同一会话保留部分 Evidence。返回的 `error.details.partial_observation` 引用可直接提供给 `inspect_analysis_view`。SDK 在本地取消时，先从 Evidence bundle 取回其记录的 ID，再检查部分分析。

## 清点路由候选而不返回应用图

宣告的 schema 支持 `view` 时，用 `detail: "summary"` 配 `view: {kind: "javascript-routes", collection: "routes", fields: ["path", "confidence"], limit: 20}`。同一视图也适用于对已选定捕获源的 `analyze_web_bundle`。完整源 Evidence 被保留；用其 `parent_evidence_id` 配 `inspect_analysis_view` 取 `summary`、`routes`、`occurrences`、`sources` 或 `unknowns`。请求更多字段之前先过滤并批量 ID，并跟随 `coverage.next_offset`。CLI 选择需要 `--evidence_output` 保存完整记录。静态模式、推断的部署基址、启发式系统分类与不可用的源，都不能确立路由可达性或完整的应用路由分母。见[路由清单指南](https://github.com/morluto/rea/blob/main/docs/javascript-route-inventory.md)。

对已捕获的端点观测与推断事实，`analyze_web_bundle` 也接受 `detail: "summary"` 配 `view: {kind: "web-bundle", collection: "endpoints", limit: 32}`。后续的 `endpoints`、`inferences` 或 `summary` 页从保留的父级读取。请求细节之前先过滤；追溯来源时保留 `source_index` 连同父 ID 与 collection，并请求 `location` 或 `basis`。翻页耗尽不代表 producer 完整：检查 `completeness`、结构化的 `source_unknowns` 与限制。端点候选始终是推断，不是确认的网络行为。

## 读取单个模块而不重复分析

在同一连接上，用实际返回的父 ID 作为 `source.evidence_id`。下述 ID 是占位符，要替换为返回值。模块的 node ID 尚未知时，先对身份翻页再选条目。页只返回 node ID、路径与角色；选一个有用的页大小，另一页有意义时跟随 `coverage.next_offset`：

```json
{
  "source": {
    "kind": "retained-evidence",
    "evidence_id": "ev_ACTUAL_PARENT_ID"
  },
  "view": { "kind": "page", "collection": "modules", "offset": 0, "limit": 16 }
}
```

按其确切的 `node_id` 与记录的角色选定相关页条目：

```json
{
  "source": {
    "kind": "retained-evidence",
    "evidence_id": "ev_ACTUAL_PARENT_ID"
  },
  "view": {
    "kind": "item",
    "collection": "modules",
    "selector": { "node_id": "jag_node_ACTUAL_NODE_ID" }
  }
}
```

模块页包含 asset、bundled 与 source 模块角色，所以一条路径可以标识多个条目。仅在唯一性已确立时用 `selector.path`；返回的 node ID 让你无需完整清单即可证明唯一。有歧义时，从页或错误的候选中选定匹配的 node ID。另一页有意义时跟随 `next_offset`。条目暴露该模块节点记录的观测、身份、哈希、导出与源区间；不包含每条子语法观测、相关边或原始源文件。条目中缺失某个事实，不代表整个应用中不存在。

要获取规范身份与保留的源区间计数，用类型化引用页代替逐个读完整条目：

```json
{
  "source": {
    "kind": "retained-evidence",
    "evidence_id": "ev_ACTUAL_PARENT_ID"
  },
  "view": {
    "kind": "javascript",
    "collection": "modules",
    "projection": "references",
    "where": { "path": "main.js", "kind": "javascript-module" },
    "offset": 0,
    "limit": 16
  }
}
```

过滤器匹配确切的保留字符串；省略过滤器即包含所有值，`path: null` 表示不可用的路径，`path: ""` 表示记录到的空路径。行保留规范的 `identity`，`basis` 中保留各自不同的观测支持状态。`retained_source_range_count` 统计保留的源区间观测，不是运行时导入或唯一引用点。用行的 `node_id` 配上面的条目视图可取确切位置与完整支撑观测。跟随 `coverage.next_offset`；翻页耗尽只描述匹配的保留行。得出否定结论之前，检查 `source_coverage` 中的源选择、部分/未知图覆盖与未知计数。

## 只追踪剩余的问题

在父应用 Evidence 上用 `trace_application_feature` 追踪一个字面 node ID、路由、字符串、API、IPC 通道、模块或原生导出。指向种子入边的关系选 `incoming`，出边选 `outgoing`，两者都需要时选 `both`。追踪遍历包含包含（containment）关系，因此再窄的种子也可能扩展出许多节点；双向追踪可能触及无关的兄弟模块。模块条目或页已能回答问题时，优先用它。不要把所有到达的节点都当作该功能的参与者。广泛追踪时传 `view: {"kind": "feature-trace", "collection": "paths"}`（或 `summary`）以保留完整追踪并先读终端路径；需要时用 `inspect_analysis_view` 以确切的 `where.node_ids` 对 `nodes` 或 `edges` 翻页。

服务器宣告支持时复用保留的父 Evidence，或内联提供完整 Evidence。只在产物 digest 完全一致时才纳入 Hopper 或 Ghidra Evidence。

## 恢复超大显示

超大响应会报告 `resource_constraint` 与 `details.resource: "transport"`。复用 `details.reported_limits.evidence_reference` 配 `inspect_analysis_view` 取摘要、单个模块或模块身份的稳定分页。`export_evidence_bundle` 把完整的规范会话写到调用方选定的文件。这些工作流保留原始 Evidence 与覆盖；广泛的后续操作同样可能超出封帧。

客户端也可以在其文本信封内截断成功结果而不报 REA `resource_constraint`。把截断提示或不完整 JSON 当作显示限制；不要声称已检查完整记录。会话仍开着时复用已知父 ID 取更小的视图，或把完整 Evidence 导出到选定文件。父 ID 已从预览中丢失时，用先前的分析摘要或显式账本条目恢复它；不要编造 ID，也不要只为重现同样的显示而重跑分析。

BrowserWindow preferences、preload 与 contextBridge 表面、IPC 注册、utility 进程与原生绑定请求是静态语法观测。只有唯一且精确的字面 IPC 通道匹配才支持推断配对。动态或有歧义的通道保持未解析。请求的 `.node` 成员不是已验证的原生导出。绝不从静态分析声称运行时可达性、注册、默认值或策略执行。

版本比较：每个版本分析一次，然后调用 `compare_application_versions`。只接受其 digest、source-map、结构指纹或非模块语义匹配。模块序号与压缩名不是持久身份。只有对侧覆盖完整时才报告新增或移除；否则报告未知。

当问题问的是某个确切导出可调用物的返回对象形状如何变化时，每个版本分析一次，然后带上显式模块路径与导出名调用 `compare_javascript_export_shapes`。在同连接上用两个分析调用返回的 ID，或完整的内联 Evidence 记录。只通过该工具唯一且精确的字面判别量接受变体配对。把 `unknown` 当作"该名字未被观测到"之前，先读 `property_inventories` 与每个变化的 `presence`：清单会列出观测到的属性名，即使值未知，且每个配对或未配对变体都有 `source_range`。数组空洞与因变更失效的槽位不是观测到的属性。父级覆盖完整时，仅凭在场与否的 `added`/`removed` 与未解析值无关地独立报告。引用比较 Evidence 并报告 JSON Pointer 变化；动态值、有歧义的变体与不完整的父属性覆盖保持未知。这是静态推断，不是运行时行为。需要运行时语义时，对相关应用版本运行行为探测，并通过可用的浏览器、Electron 或进程工作流捕获。

## 复用应用 Evidence

所连服务器宣告时，应用 trace 与 compare 工具的应用输入（`application`，或 `left`/`right`）接受完整内联 Evidence 或 `{"kind":"retained-evidence","evidence_id":"ev_<64 lowercase hex characters>"}`。`inspect_analysis_view` 在 `source` 中使用同样的保留引用形式，或可移植内联 Evidence，以投影摘要、模块页或带其记录观测的单个模块。此记法是模板：用实际返回的 ID 替换。4.1.0 之前的版本只接受完整内联 Evidence。使用 producer 在同一 MCP 连接上返回的确切 ID。解析不运行分析、不选 provider；发现保持内联。摘要或检查回复中选定完整的 `normalized_result.parent_evidence_id`。原生观测数组与运行时调和的 `static_layers[].analysis` 与 `runtime_observations[]` 在宣告处同样接受精确引用。宣告 `--evidence-bundle` 的 CLI 工作流从显式选定的 bundle 解析这些输入。要结束调查或做检查点，遵循[完成任务](../SKILL.md#finish-the-task)。保留是有界的、在内存中且从不静默驱逐；`binary_session.investigation` 报告预算。缺失引用自带其 ID 与恢复指引。

要查精确的文件/原生元数据或处理缺口，用 `view: {kind: "javascript-facts", where: {paths: ["package.json"]}, property_keys: ["name", "operation", "analysis_status"], limit: 32}`。行保留规范的节点/观测身份与原始 Evidence。路径匹配 Evidence 产物路径/源区间位置；缺失的属性保持省略，源覆盖与翻页耗尽相互独立。批量传路径并只选需要的属性键；完整 Evidence 仍可通过导出访问。名字未知时选择加入 `include_available_property_keys: true`；它为每条返回观测列出原始键，不带未选的值。组合事实时保持每行的节点/观测身份成对。
这些行选择应用图观测；语义关系与语义未知记录仍留在完整父 Evidence 与 trace 工具中。
