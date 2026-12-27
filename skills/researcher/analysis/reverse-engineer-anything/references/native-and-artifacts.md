> **中文汉化版** · 上游：[morluto/rea](https://github.com/morluto/rea) · 原文件：`.agents/skills/reverse-engineer-anything/references/native-and-artifacts.md` · License: MIT
> 翻译日期：2026-12-27 · 同步状态：上游 HEAD（2026-12-27 快照）· AI 辅助翻译 + 人工校对
> 术语以 [GLOSSARY.md](../../../../../GLOSSARY.md) 为准；代码块、命令与 frontmatter 字段名保持原文。本文件为翻译作品，非上游官方中文版。

# 原生、托管与打包产物

在同一 MCP 连接上做发布比较时，保留每个目标的 `list_procedures` Evidence，并在切换目标或 `close_binary` 后复用其确切 ID。交接或新进程则导出完整 bundle 并在其上导入，包括其源闭包。`reset_investigation` 显式清除保留记录；可选的 `save_path` 在清除前对其做检查点。`match_native_functions` 配对唯一的确切名称，并在提供时配对完整的观测体字节。复用可选的同上下文 `list_names`、`procedure_info`、`read_bytes` 与既有的 `analyze_function` 档案作为 `left_observations`/`right_observations`；MCP `analyze_function` 摘要回复贡献的是其 `parent_evidence_id` 作为 `retained-evidence` 引用，而不是摘要本身。避免仅为匹配而反编译每个函数。其摘要为 `inspect_analysis_view` 的 `function-matches` collection（`matches` 与 `functions`）保留父级。选定列、批量 ID 并对单个事实分页；别名保持未解析。未配对的观测不证明新增/移除。既有匹配的档案对为 `compare_functions` 提供输入；否则只分析选定的配对。

用 `find_changed_behavior` 聚合已完成的比较，选定每个比较的确切 `retained-evidence` ID，而不是重发完整记录。内联比较 Evidence 仍被接受。引用属于当前服务器：交接后导入包含源闭包的原始 bundle。不要替换档案 ID 或摘要视图。静态差异始终只是行为候选，运行时行为除非另行观测否则未知。

匹配表示拒绝时，检查 `details.limit` 并用 `update_analysis_settings` 抬高 `native.matching_representation_bytes`，再重试不变的 MCP 请求。CLI 启动种子：`REA_NATIVE_MATCHING_REPRESENTATION_BYTES`。默认 96 MiB；策略范围 1 字节到 1 GiB，不约束进程 RSS。保留完整清单：拆分它们会改变全局的名字/函数体唯一性。

## Apple 应用资源

用 `open_bundle_resources` 配选定的应用路径，然后用 `inspect_plist`、`decode_interface_builder`、`inspect_asset_catalog` 或 `inspect_keyed_archive`。资源会话读取应用但不解析 `CFBundleExecutable`、不启动深度 provider。保留 `resource_root` 来源、按报告保留的每资源哈希，以及可执行身份为 null；目录路径不是可执行 digest。关闭或切换根之前导出保留的 Evidence。二进制分析快照不适用。切换到可执行分析用 `open_binary`；释放任一会话种类用 `close_binary`。

四个匹配的 CLI 命令直接接受应用路径。应用内的归档用 `inspect-keyed-archive APP_PATH RELATIVE_ARCHIVE_PATH`。plist 与编译后的资产/Interface Builder 工具的宿主要求仍然适用；仅资源会话不确立 provider 可用性。

## 桌面安装目录

提供了安装目录且其运行时未知时，用 `inspect_desktop_application` 配其绝对路径。默认 MCP 摘要交付保留完整 Evidence。用 `inspect_analysis_view` 的 `desktop-application` kind 读 `files`、`omissions`、`candidates`、`components` 或 `next_probes`，选定确切路径、批量文件/遗漏 ID 或家族，且只要所需字段与页。摘要的 `probe_issues` 保留计数与有边界的预览。选 `has_issues: true` 的文件配 `path`、`read_status`、`issues` 字段，可直接取确切失败；预览文本是显示数据，`file_id` 才选定完整事实。保留源覆盖、读取区间身份与未知项；目录快照身份不是每个文件内容的 digest。组件路径标记不确立运行时存在。要精简 CLI 输出，用 `inspect-desktop-application PATH --detail summary --evidence_output BUNDLE`。见[桌面安装](https://github.com/morluto/rea/blob/main/docs/desktop-applications.md)。

## 发布暴露

问题是已发布的 `.app`、安装目录、ASAR 或可执行文件的静态分析能恢复什么时，用 `audit_release_exposure`（`rea audit-release-exposure PATH`）。每项检查有稳定 id、状态、其背后的观测与固定修复建议。未知与未评估的检查保留在报告中。报告不确立应用是安全的。

`text.credential_markers` 只报告规则 id 与位置。匹配的字节、预览、长度与匹配字节的哈希一律省略。

`native.hardening`、`macho.hardened_runtime` 与 `android.manifest` 不在此评估。它们的下一步是 `inspect_binary_hardening`、`inspect_signature` 与 `inspect_android_package`。

见[发布暴露](https://github.com/morluto/rea/blob/main/docs/release-exposure.md)。

## Go 构建元数据

问题涉及内嵌的编译器版本、模块/依赖版本、本地替换、构建设置，或未以 NUL 结尾打包的静态 Go 字符串字面量时，对显式本地 ELF、PE 或 Mach-O（universal 文件需要 `architecture`）用 `inspect_go_binary`。传 `include_string_literals: true`（`--include-string-literals`，可选 `max_string_literals` / `--max-string-literals`）从只读数据恢复有界的、推断的字对齐 `(ptr, len)` UTF-8 字符串切片，并通过 `go` 的 `string_literals` 视图分页。不需要 `open_binary`、Go 安装或运行目标。CLI 等价形式是 `inspect-go-binary PATH`。保留产物 SHA-256、原始文件区间、带帧的模块字节以及每行未解析的模块文本。缺失记录是未知项，不是非 Go 二进制的证明；观测到的元数据不为其声明背书，静态 `(ptr, len)` 字符串恢复不含编译器内联的栈/立即数字符串，也不证明运行时可达性。函数、源码与类型恢复是另一个原生分析问题。要扫描器用，把保留的父级用 `inspect_analysis_view` 的 `cyclonedx` kind 投影。该文档是 CycloneDX 1.6，不读取目标字节，并把 `compositions` 声明为不完整或未知。见 [CycloneDX 依赖](https://github.com/morluto/rea/blob/main/docs/guides/native/cyclonedx-view.md)。

## 模型文件

不需要模型运行时即可检查本地 GGUF v2/v3 与 safetensors 声明，用 `inspect_model_artifact`（`inspect-model-artifact PATH`）。仅头部模式不读权重、不确立整文件身份。`hash: "full"` 显式流式读取全部字节。保留的 `model-artifact` 视图对 `metadata`、`tensors` 与派生的 `types` 分页，支持确切的批量过滤器与选定字段。数组保留类型化计数与八元素预览；省略的值、未知类型与运行时行为保持显式。见[模型文件](https://github.com/morluto/rea/blob/main/docs/model-artifacts.md)。

## IL2CPP 元数据

问题涉及程序集 image、名称、成员归属、字符串字面量、命名空间或索引区间时，对显式本地 Unity `global-metadata.dat`（版本 24、27、29、31 与 39）用 `inspect_il2cpp_metadata`。不需要 `open_binary`、Unity 安装或运行目标。CLI 等价形式是 `inspect-il2cpp-metadata PATH`。MCP 默认给计数，完整 Evidence 保留。通过 `inspect_analysis_view` 查询 `sections`、`images`、`types`、`methods`、`fields`、`properties`、`events`、`parameters` 或 `string_literals`；用确切名称、批量索引与选定字段。行索引按产物 SHA-256 与 collection 限定；页偏移统计过滤后的匹配。parameters 支持批量 `method_indices` 直接读一个方法的参数。没有成员 collection 的历史报告保留未知计数，而不是空清单。保留产物 SHA-256 与索引宽度。未识别的 magic 可能意味着加密且不受支持，而不是已解密。把名称链接到 `GameAssembly` 或 `UnityFramework` 代码地址仍是另一个原生分析问题。见 [IL2CPP 元数据](https://github.com/morluto/rea/blob/main/docs/il2cpp-metadata.md)。

## Rust 依赖元数据

PE 或 ELF 库的导出包含 `uniffi_<namespace>_fn_*`、`ffi_<namespace>_uniffi_contract_version` 或 `UNIFFI_META_*` 时，用 `inspect_uniffi_library`：它把这些导出分组为对象（以其 free/clone 函数命名）、构造器、方法、函数与回调接口，并从常量返回体读取契约版本与校验和。它恢复名称，不恢复参数或返回类型。两个对象名都可能拥有的方法会列在更长名下并计数；不要把该归属当成已确认。见 [UniFFI 库](https://github.com/morluto/rea/blob/main/docs/guides/native/uniffi-libraries.md)。

问题涉及内嵌在 `.dep-v0`（Mach-O：`__DATA,.dep-v0`；WebAssembly：自定义节）中的 cargo-auditable crate 列表时，对显式本地 ELF、PE、Mach-O（universal 文件需要 `architecture`）或 WebAssembly core 模块用 `inspect_rust_binary`。不需要 `open_binary`、Rust 安装或运行目标。CLI 等价形式是 `inspect-rust-binary PATH`。保留产物 SHA-256、包顺序、依赖索引与节文件区间。缺失节是 null 元数据，不是二进制没有依赖的证明。省略的包 kind 保持 null。WebAssembly 在 `32 | 64 | null` 字长上报告 `bits: null`；null 表示容器未声明字长，不得强转为数字。ELF、PE 与 Mach-O 始终是 32 或 64。`wasm32-wasip2` 输出等组件不受支持。rustc 提交哈希是从只读数据或 WebAssembly 数据节中的 `/rustc/<40-hex>/` 路径推断的，其本身不识别编译器。把保留的父级用 `inspect_analysis_view` 的 `cyclonedx` kind 投影为一份 CycloneDX 1.6 文档。构建类包是 `scope: excluded`。见 [Rust 二进制](https://github.com/morluto/rea/blob/main/docs/rust-binaries.md)与 [CycloneDX 依赖](https://github.com/morluto/rea/blob/main/docs/guides/native/cyclonedx-view.md)。

## Maven POM 与 Gradle 模块元数据

问题涉及声明的坐标、依赖 scope 与排除、BOM 或平台约束，或未解析的属性与父引用时，对显式本地 Maven `pom.xml` 或 Gradle `.module` 文件用 `inspect_maven_gradle_metadata`。不需要 `open_binary`、Maven、Gradle 或仓库访问。CLI 等价形式是 `inspect-maven-gradle-metadata PATH`。保留产物 SHA-256、按原样拼写的版本与 `unresolved` 条目。不执行插值与继承。缺失版本不是已解析的 BOM 选择。见 [Maven POM 与 Gradle 模块元数据](https://github.com/morluto/rea/blob/main/docs/maven-gradle-metadata.md)。

## PE Authenticode 证书表

问题涉及 Authenticode 证书表、WIN_CERTIFICATE 类型，或内嵌的 PKCS#7 签名者与 X.509 身份字段时，对显式本地 PE32/PE32+ 镜像用 `inspect_pe_certificates`。不需要 `open_binary`、Windows SDK 或运行目标。CLI 等价形式是 `inspect-pe-certificates PATH`。保留产物 SHA-256、表文件区间、载荷哈希、原始有效时间拼写，以及签名者使用该形式时的 `subject_key_identifier_hex`。缺失 `IMAGE_DIRECTORY_ENTRY_SECURITY` 目录是观测到的该表缺失，不是镜像在所有 catalog 或 overlay 意义上未签名的证明。签名、链、时间戳与 Authenticode digest 覆盖保持未观测。见 [PE Authenticode 证书表](https://github.com/morluto/rea/blob/main/docs/pe-certificates.md)。

## PE 导入与延迟加载表

问题涉及导入的 DLL 与函数名、序号、延迟加载描述符或 pefile 导入哈希时，对显式本地 PE32/PE32+ 镜像用 `inspect_pe_imports`。不需要 `open_binary`、Windows SDK 或运行目标。CLI 等价形式是 `inspect-pe-imports PATH`。保留产物 SHA-256、目录文件区间、原始 DLL 拼写与 ILT/IAT RVA。缺失 `IMAGE_DIRECTORY_ENTRY_IMPORT` 目录是观测到的该表缺失，不是镜像从未通过其他表或 overlay 导入 API 的证明。有界快照、已加载的 IAT 内容与导出转发解析保持未观测。见 [PE 导入与延迟加载表](https://github.com/morluto/rea/blob/main/docs/pe-imports.md)。

## Windows Shell Link 快捷方式

问题涉及记录的目标路径、参数、工作目录、图标位置、卷序列号、网络共享名、ExtraData 块或 Tracker droid 标识符时，对显式本地 `.lnk` 文件用 `inspect_windows_shortcut`。不需要 `open_binary`、Windows SDK、COM 或运行目标。CLI 等价形式是 `inspect-windows-shortcut PATH`。保留产物 SHA-256、FILETIME 原始十进制、IDList 类型字节与 ExtraData 签名。未知的 IDList 项与 ExtraData 签名保持原始状态并带 SHA-256；不会被猜测。Version-1 UUID 的 MAC 与时间戳值标注为派生。缺失可选节是该结构观测到的缺失。见 [Windows Shell Link 快捷方式](https://github.com/morluto/rea/blob/main/docs/guides/native/windows-shortcut.md)。

## Windows Prefetch 文件

问题涉及记录的程序执行时，对本地 `.pf` 文件用 `inspect_artifact`。不需要 Windows 宿主、活动端点或程序执行；CLI 等价形式是 `inspect-artifact PATH`。识别依据是未压缩的版本 DWORD 加 `SCCA` 前缀（v17、v23 与 v26 共享），或 `MAM` 压缩容器，文件名无关紧要。v17 与 v23 的根报告记录的可执行名、其小写十六进制名字哈希、运行计数、观测大小旁的 `declared_file_bytes`，以及是否存在 last-run FILETIME。时间戳值、卷列表与预读文件列表不解码，留在限制中而非空值；运行计数记录的是 prefetching，不是用户运行过程序。报告一次出现（根），没有可打开的成员。MAM 容器标为 `unsupported`，完整 MAM 头不解码。见 [Windows Prefetch 文件](https://github.com/morluto/rea/blob/main/docs/guides/native/windows-prefetch.md)。

## PE TLS 回调与加载配置

问题涉及通过 TLS 回调在入口点之前运行的代码，或加载配置中的安全 cookie、SafeSEH、CFG、EH-continuation 与 XFG 声明时，对显式本地 PE32/PE32+ 镜像用 `inspect_pe_load_config`。不需要 `open_binary`、Windows SDK 或运行目标。CLI 等价形式是 `inspect-pe-load-config PATH`。保留产物 SHA-256、目录与回调数组的文件区间，以及十六进制字符串形式的回调 VA。声明 `Size` 之外的字段为 `null`。Guard 标记缓解携带 `evidence_kind: "inferred"`；执行保持未观测。见 [PE TLS 回调与加载配置](https://github.com/morluto/rea/blob/main/docs/pe-load-config.md)。

## PE x64 异常目录函数范围

问题是无 PDB 时函数从哪开始到哪结束，或某 provider 的过程清单是否与编译器记录一致时，对显式本地 x64 PE32+ 镜像用 `inspect_pe_unwind_ranges`。CLI 等价形式是 `inspect-pe-unwind-ranges PATH`。主条目开始函数；链式条目是 `primary_index` 所指条目的片段，不是独立函数。叶函数没有条目，因此缺失条目不代表缺失。比较 provider 地址减 `image_base` 与 RVA。见 [PE x64 异常目录函数范围](https://github.com/morluto/rea/blob/main/docs/guides/native/pe-unwind-ranges.md)。

## MFC 类与保存文件格式

问题是 MFC 程序有哪些 C++ 类，或哪些代码读写其文档文件时，对显式本地 PE 镜像用 `inspect_mfc_classes`。CLI 等价形式是 `inspect-mfc-classes PATH`。从 `kind: "serializable"` 开始，把 `image_base` 加到 RVA 后，用选定的深度分析 provider 分析每个 `serialize` 地址。文档类也可以在没有 schema 号的情况下在 `Serialize` 中保存数据，因此 `serialize_shared_by` 为 `0` 的类也要检查。把 `ambiguous` 或 `other-types` 的 vftable 链接当作候选，不当作该类自己的函数。见 [MFC 类](https://github.com/morluto/rea/blob/main/docs/guides/native/mfc-classes.md)。

## Mach-O 函数起点与代码内数据

问题是链接器记录了哪些地址为函数起点，或代码内哪些字节是跳转表或字面量数据时，对显式本地 thin Mach-O 或 universal Mach-O 的一个 slice 用 `inspect_macho_function_starts`。universal 文件传 `architecture`。CLI 等价形式是 `inspect-macho-function-starts PATH`。起点是来自 `LC_FUNCTION_STARTS` 的绝对 VM 地址（相对 `__TEXT` vmaddr 的 ULEB128 增量）。data-in-code 条目给出偏移、长度、种类（`DICE_KIND_DATA`、`JUMP_TABLE8`、`JUMP_TABLE16`、`JUMP_TABLE32`、`ABS_JUMP_TABLE32` 或数字种类），以及拥有该地址的函数起点。用 `offset` 与 `limit` 分页。计数覆盖每一条目。剥离后的镜像仍可携带这些表。读取器不反汇编。见 [Mach-O 函数起点与代码内数据](https://github.com/morluto/rea/blob/main/docs/guides/native/macho-function-starts.md)。

## PE overlay

问题涉及附加在镜像之后的字节：镜像在磁盘上何处结束、是否存在 overlay、该区段中多少是 Authenticode 证书表时，对显式本地 PE32/PE32+ 镜像用 `inspect_pe_overlay`。不需要 `open_binary`、Windows SDK 或运行目标。CLI 等价形式是 `inspect-pe-overlay PATH`。保留产物 SHA-256、镜像结束位置与每个区间的文件偏移和大小。`certificate_table` 指完全位于 overlay 内的安全目录。未通过证书表检查（如未对齐的偏移）的安全目录，或起于镜像内而止于 overlay 的安全目录，留在其他区间中并追加一条限制。每个其他区间带 SHA-256、固定 4096 字节的香农熵样本、前 16 字节，且仅在既有识别器命名了格式时给出前导格式。不识别加壳程序。签名、链与 digest 覆盖不验证。镜像内部的节 slack 不报告为 overlay。镜像结束位置使用每节声明的 PointerToRawData 加 SizeOfRawData；加载器 512 字节取整的指针按节记录，不会缩短该结束位置。见 [PE overlay](https://github.com/morluto/rea/blob/main/docs/guides/native/pe-overlay.md)。

## 二进制加固

问题涉及 PIE 或 ASLR、NX、RELRO、栈保护或 FORTIFY 迹象、控制流标志或剥离状态时，对显式本地 ELF、PE 或 Mach-O 文件用 `inspect_binary_hardening`。不需要 `open_binary`、pwntools 或运行目标。CLI 等价形式是 `inspect-binary-hardening PATH`。universal Mach-O 文件每个 slice 返回一个 image。缺失导入是 `unknown`，不是省略了该保护的证明。Authenticode 与 Mach-O 代码签名的行报告在场与否，不报告有效性。`hardened_runtime` 保持 unknown 并指名 `inspect_signature`。见[二进制加固](https://github.com/morluto/rea/blob/main/docs/binary-hardening.md)。

## ELF note 表

问题涉及 PT_NOTE/SHT_NOTE 归属者或受支持的 note 元数据时，对显式本地 ELF32/ELF64 镜像用 `inspect_elf_notes`。把 FDO 包与 dlopen 字段当作 producer 声明。不需要 `open_binary` 或运行目标。CLI 等价形式是 `inspect-elf-notes PATH`。保留产物 SHA-256、表文件区间、描述符哈希与原始归属者拼写。缺失表是这些声明观测到的缺失，不是镜像从未在其他容器中携带 note 的证明。见 [ELF note 表](https://github.com/morluto/rea/blob/main/docs/elf-notes.md)。

## DWARF 编译单元

问题涉及编译单元的源文件、编译目录、producer、语言或 split-DWARF `dwo_name` 时，对显式本地 ELF、Mach-O 或 PE 镜像用 `inspect_dwarf_units`。不需要 `open_binary` 或运行目标。CLI 等价形式是 `inspect-dwarf-units PATH`。`.dSYM` bundle 传 bundle 内的 DWARF 文件；bundle 本身不被打开。universal Mach-O 需要 `architecture`。保留产物 SHA-256、节文件区间与每单元问题。缺失 `.debug_info` 只描述本文件，不确立独立的调试文件缺失。部分覆盖包括声明了但未读取的 `.debug_info`，如无法解码的节或 `.dwo` 对象。存在的 `.gnu_debuglink` 会被指名而不解码。子 DIE、类型、行表与位置表达式不读取。见 [DWARF 编译单元](https://github.com/morluto/rea/blob/main/docs/guides/native/dwarf-units.md)。

## ELF 调试文件

问题涉及 `.gnu_debuglink`、`.gnu_debugaltlink`、GNU build-id，或某个选定文件是否匹配该链接时，对显式本地 ELF32/ELF64 镜像用 `inspect_elf_debug_link`。不需要 `open_binary` 或运行目标。CLI 等价形式是 `inspect-elf-debug-link PATH`，可选 `--candidate-path`。保留产物 SHA-256、debuglink CRC32、build-id 十六进制与返回的查找路径字符串。这些字符串不被打开，同目录路径不列出。仅对已选择的文件传 `candidate_path`。裁决比较 debuglink CRC32 与 GNU build-id；alt 文件的 build-id 不属于该比较。命名节缺失只有在节名完整时才是观测到的缺失。`.gnu_debugdata` 的 xz 载荷不解码。见 [ELF 调试文件](https://github.com/morluto/rea/blob/main/docs/guides/native/elf-debug-link.md)。

## ELF 动态依赖

问题涉及 needed 库、SONAME、rpath / runpath、GNU 符号版本或未定义的动态导入时，对显式本地 ELF32/ELF64 `ET_EXEC` 或 `ET_DYN` 镜像用 `inspect_elf_dependencies`。不需要 `open_binary`、动态加载器或 `ldd`。CLI 等价形式是 `inspect-elf-dependencies PATH`。保留产物 SHA-256、`DT_NEEDED` 顺序与重复项、按原样拼写的搜索路径 token、解码的 `DT_FLAGS` / `DT_FLAGS_1`、`PT_INTERP`、GNU 版本名，以及 `.gnu.version` 指名 verneed 记录时的 `library@version` 拼接。`$ORIGIN`、`$LIB` 与 `$PLATFORM` 不展开。缺失 `PT_DYNAMIC` 是该清单观测到的缺失，不是镜像从未在其他容器中需要库的证明。可重定位对象用 `inspect_kernel_module`。core dump 用 `inspect_recorded_crash`。见 [ELF 动态依赖](https://github.com/morluto/rea/blob/main/docs/elf-dependencies.md)。

## ELF 与 Mach-O 初始化器函数

问题是哪些函数在 `main` 之前或退出时运行：ELF 的 `DT_PREINIT_ARRAY`、`DT_INIT`、`DT_INIT_ARRAY`、`DT_FINI`、`DT_FINI_ARRAY` 与遗留的 `.ctors`/`.dtors`，或 Mach-O 的 `__mod_init_func`、`__init_offsets` 与 `__mod_term_func` 时，对显式本地 ELF 或 Mach-O 镜像用 `inspect_native_initializers`。universal Mach-O 传 `architecture`。CLI 等价形式是 `inspect-native-initializers PATH`。PIE 槽位经 RELATIVE、RELR 与节重定位解析，Mach-O 槽位经 chained fixups 解析。保留每个条目的 `resolution`：`unresolved` 表示该值未确立，`unresolved_import` 指名外部符号。用 `offset` 与 `limit` 分页。见 [ELF 与 Mach-O 初始化器函数](https://github.com/morluto/rea/blob/main/docs/guides/native/native-initializers.md)。

## ELF unwind 函数范围

问题涉及经受 `strip` 存活的函数起点与长度、哪些函数有 LSDA，或哪些范围没有确切符号时，对显式本地 ELF32/ELF64 镜像用 `inspect_elf_unwind_ranges`。不需要 `open_binary` 或运行目标。CLI 等价形式是 `inspect-elf-unwind-ranges PATH`。保留产物 SHA-256、FDE 起止、所在节、确切符号名、CIE 索引、LSDA 与 personality。默认页最多 64 个范围。存在时把 `page.next_offset` 作为 `offset` 传入，或显式设 `limit`。缺失 `.eh_frame` 是该声明及 `PT_GNU_EH_FRAME` 观测到的缺失，不是镜像没有函数的证明。头部不一致是一条限制，不丢弃已解码的范围。`.debug_frame` 报告在场与否，不解码。CFA 指令只计数不求值。间接 EH 指针不解引用。见 [ELF unwind 函数范围](https://github.com/morluto/rea/blob/main/docs/guides/native/elf-unwind-ranges.md)。

## Apple IPS 崩溃报告

问题涉及崩溃元数据、异常与终止事实、线程、usedImages、无损寄存器或有据可查的崩溃类别时，对显式本地 Apple `.ips` 文件用 `inspect_apple_ips`。不需要 `open_binary`、Xcode、atos 或运行目标。CLI 等价形式是 `inspect-apple-ips PATH`。保留产物 SHA-256、作为字符串的 `bug_type`、大写的镜像 UUID，以及超出 IEEE-754 范围的整数字面量。只有 `bug_type` `"309"` 会产生崩溃主体；其他 DiagnosticReports 类型不返回崩溃结果。为把报告镜像按 UUID 与架构匹配到 slice，为一个本地 Mach-O 或 dSYM 选择 `join_path`。保留选定的产物身份、slice 事实与未连接原因；已连接的静态地址不解析函数名或 dSYM 符号。见 [Apple IPS 崩溃报告](https://github.com/morluto/rea/blob/main/docs/apple-ips.md)。

## Apple 隐私清单

问题是 App Store Connect 为何因隐私清单或 required-reason API 拒绝应用，或应用声明了哪些数据与跟踪时，用 `inspect_privacy_manifests`。选择整个应用或 IPA，让每个 framework 与 extension 都与自己的清单比较。CLI 等价形式是 `inspect-privacy-manifests PATH`。SDK 资源 bundle 中的声明不覆盖其链接进入的可执行文件。不要把 `not_established` 报告为缺失声明，也不要把 `declared_without_import` 报告为错误。见 [Apple 隐私清单](https://github.com/morluto/rea/blob/main/docs/guides/apple/privacy-manifests.md)。

## Apple 描述文件

问题是应用被允许做什么、其 profile 覆盖哪些设备或证书、何时过期，或其 entitlements 为何不匹配时，用 `inspect_provisioning_profile`。选择 app bundle 或 IPA 而不是其中的 profile，结果才会同时比较签名的 entitlements。CLI 等价形式是 `inspect-provisioning-profile PATH`。不要把 `not-in-allowlist` 报告为应用无法启动的证明，也不要把分发种类报告为应用如何被交付的证明。见 [Apple 描述文件](https://github.com/morluto/rea/blob/main/docs/guides/apple/provisioning-profiles.md)。

## Linux 内核模块

问题涉及 `.modinfo` 的 license、vermagic、alias、depends 或 parm 字符串、`__versions` 或 `CONFIG_EXTENDED_MODVERSIONS`（`__version_ext_names` 与 `__version_ext_crcs`）符号 CRC、`__ksymtab_strings` 与 `__kcrctab` / `__kcrctab_gpl` 导出，或附加的模块签名尾部时，对显式本地 ELF32/ELF64 可重定位对象用 `inspect_kernel_module`。不需要 `open_binary`、Linux 宿主或 `modinfo` 程序。CLI 等价形式是 `inspect-kernel-module PATH`。保留产物 SHA-256、键顺序、重复键、CRC 十六进制与节文件区间。节名已知时，缺失节是观测到的缺失，不是模块从未携带该元数据的证明。`.gnu.linkonce.this_module` 报告在场与否；`struct module` 保持未知，因为其布局随内核版本变化。`struct kernel_symbol` 的 PREL32 与指针重定位不解析。__ksymtab_strings 按节序报告，不指派符号、命名空间或 GPL 可见性角色。未经证实的 __kcrctab* 布局保留节区间与 digest，不带解码后的 CRC 条目。PKCS#7 区间及其 SHA-256 是观测到的；证书、签名者与 digest 覆盖保持未验证。缺失尾部不是模块在其他容器中未签名的证明。gzip、xz 与 zstd 整文件容器不受支持，并指名 `external_decompression` 为下一步：用外部编解码工具解压到单独文件，再对该文件调用 `inspect_kernel_module`。见 [Linux 内核模块](https://github.com/morluto/rea/blob/main/docs/kernel-modules.md)。

## Linux 内核构建配置

问题是它是什么内核版本或如何被配置时，对显式本地内核镜像（`vmlinux` ELF、原始 arm64 `Image`、x86 `bzImage`/`zImage` 或 `configs.ko`）用 `inspect_kernel_build_config`。不需要 `open_binary`、Linux 宿主或 `extract-ikconfig`。CLI 等价形式是 `inspect-kernel-build-config PATH`；传 `name` 取一个确切的 `CONFIG_*` 选项，`offset`/`limit` 翻页其余。保留 banner 版本、构建者与编译器、config 的 SHA-256 与选项计数，以及每个条目的值种类（`y`、`m`、`string`、`number`、`empty`、`not_set`）。config 只有在 `IKCFG_ST` 后紧跟有效的 gzip 成员与 `IKCFG_ED` 时才被接受，因此普通的 `IKCFG_ST` 字符串不是 config。`space: "inflated_payload"` 的偏移是解压后 bzImage 载荷中的位置，不是文件偏移。缺失 config 只描述被搜索的字节；内核可能在构建时未启用 `CONFIG_IKCONFIG` 或将其作为模块。被截断的载荷是不完整，不是缺失。带帧但无法解码、CRC 错误或含非 config 文本的 blob 是 `malformed`，不是缺失。xz、lz4、lzma、zstd、bzip2 与 lzo 载荷不受支持并指名 `external_decompression`：用外部工具解压，再对结果调用 `inspect_kernel_build_config`。见 [Linux 内核构建配置](https://github.com/morluto/rea/blob/main/docs/guides/native/kernel-build-config.md)。

## CPython pyc 文件

问题涉及头部 magic、PEP 552 源哈希或时间戳、嵌套代码对象名或字节码身份时，对显式本地 CPython 3.7–3.15 `.pyc` 用 `inspect_python_pyc`。不需要 `open_binary`、Python 安装或运行目标。CLI 等价形式是 `inspect-python-pyc PATH`。保留产物 SHA-256、16 字节头部字段、嵌套代码名与字节码 SHA-256。字节码不反编译。解码出的头部不证明对应的 `.py` 存在。见 [CPython pyc 检查](https://github.com/morluto/rea/blob/main/docs/python-pyc.md)。

## Debian 软件包

问题涉及 ar 成员、control 身份、关系备选项、维护者脚本在场情况或 data.tar 清单时，对显式本地 `.deb` 用 `inspect_deb_package`。不需要 `dpkg`、软件包安装或运行目标。CLI 等价形式是 `inspect-deb-package PATH`。保留产物 SHA-256、debian-binary 版本、解析出的关系运算符与架构限定符、脚本解释器行及其字节长度，以及 md5sums 路径在场情况。脚本文本不返回，且绝不执行。gzip、zstd、xz 与未压缩成员可解码；bzip2 与 lzma 成员不受支持。软件包签名不验证。缺失的可选字段保持 null。见 [Debian 软件包检查](https://github.com/morluto/rea/blob/main/docs/deb-package.md)。

## Erlang BEAM 文件

问题涉及 IFF chunk、原子名、导出、导入、lambda 或 Code 头时，对显式本地 `FOR1`/`BEAM` 文件（原始或 gzip 压缩）用 `inspect_erlang_beam`。不需要 `open_binary`、Erlang 安装或执行字节码。CLI 等价形式是 `inspect-erlang-beam PATH`。保留产物 SHA-256、chunk 字节区间、从 1 起算的原子索引与原始原子拼写。缺失的可选表保持 null。只取少量事实时，用 `detail: "summary"` 配 `beam` 视图选定 collection、确切名称/索引与字段；后续页从 `parent_evidence_id` 或完整 Evidence bundle 读取。同名的导出保留每个 arity 与原始原子索引。CLI 摘要交付需要 `--evidence_output`。null 表计数与解码出的空表保持区分。见 [Erlang BEAM 文件](https://github.com/morluto/rea/blob/main/docs/erlang-beam.md)。

## Python wheel

问题涉及 wheel 声明了什么（名称、版本、依赖、兼容标签、入口点）、它携带哪些模块与原生扩展，或其成员是否与自己的 `RECORD` 一致时，对显式本地 `.whl` 用 `inspect_python_wheel`。不需要 `open_binary`、安装、导入、索引访问或运行目标。CLI 等价形式是 `inspect-python-wheel PATH`。保留产物 SHA-256 与每个成员的 `record` 状态：只有 `verified` 表示字节已哈希且匹配；`hash-mismatch`、`size-mismatch` 与 `not-listed` 是要报告的发现；`not-verified` 表示什么都没比较；`record-signature` 标记 `RECORD.jws` 或 `RECORD.p7s` 文件，`RECORD` 按设计不含它们，REA 也不验证。`rows_without_member` 中的条目是 `RECORD` 列出而归档中不存在的文件。`verified` 表示与 wheel 自己的 `RECORD` 一致，不表示与发布者或索引一致；与索引 digest 比较请用产物 SHA-256。覆盖为 `partial` 时调高 `max_verified_bytes`。深入自带的原生扩展用 `extract_artifact` 与原生工具；深入字节码用 `inspect_python_pyc`。见 [Python wheel 检查](https://github.com/morluto/rea/blob/main/docs/guides/artifacts/python-wheel.md)。

## NuGet 包

问题涉及包身份、license、仓库、依赖组或 ZIP 内容清单时，对显式本地 `.nupkg` 用 `inspect_nuget_nupkg`。不需要 `open_binary`、restore、feed 访问或运行目标。CLI 等价形式是 `inspect-nuget-nupkg PATH`。保留产物 SHA-256、按现状的 `.nuspec` 字段、按原样拼写的依赖版本范围，以及路径派生的成员角色（`lib`、`ref`、`runtimes` 与其他 NuGet 目录约定）。缺失、歧义或畸形的 `.nuspec` 成员以清单与限制成功返回。加密成员只列出，不提取。角色是目录约定，不是 restore 时的资产选择。见 [NuGet 包](https://github.com/morluto/rea/blob/main/docs/guides/managed/nuget-nupkg.md)。

## VS Code 扩展包

问题涉及来自 `extension.vsixmanifest` 与 `extension/package.json` 的包身份、引擎范围、激活事件、contributes、声明的依赖、原生/wasm/可执行成员或签名文件在场情况时，对显式本地 `.vsix` 用 `inspect_vsix_package`。不需要 `open_binary`、安装、marketplace 访问或运行目标。CLI 等价形式是 `inspect-vsix-package PATH`。保留产物 SHA-256、按现状的两份 manifest、身份分歧，以及带观测/推断分类的哈希过的值得注意成员。缺失或畸形的 manifest 以清单与限制成功返回。加密成员只列出，不提取。签名文件报告在场与否，不验证。见 [VS Code 扩展包](https://github.com/morluto/rea/blob/main/docs/guides/managed/vsix-package.md)。

## OCI image layouts

问题涉及 layout 版本、index 条目、image config、层或 blob digest 验证时，对显式本地 OCI image-layout 目录（`oci-layout`、`index.json`、`blobs/<alg>/<hex>`）用 `inspect_oci_image_layout`。不需要 `open_binary`、registry 访问、层解压或运行目标。CLI 等价形式是 `inspect-oci-image-layout PATH`。保留快照身份、描述符 digest 与 Env 名称及值；设 `include_env_values` 为 false 可省略值。缺失 blob、digest 不匹配、大小不匹配、未被引用的 blob、未知媒体类型、不受支持的 digest 算法与符号链接 blob 都是发现。子符号链接不跟随。仅目录形式；tar image layout 不检查。见 [OCI image layouts](https://github.com/morluto/rea/blob/main/docs/guides/artifacts/oci-image-layout.md)。

## YARA 规则匹配

调用方提供 YARA 规则文件并询问哪些规则匹配某个显式本地文件时，用 `inspect_yara_matches`。它以参数列表（绝不是 shell）运行已安装的 YARA 命令（`REA_YARA_COMMAND`，否则 `yara`，否则 PATH 上的 YARA-X `yr`；`implementation` 说明是哪个），不需要 `open_binary`。REA 不带规则、不下载任何东西；未被要求时不要编写或获取规则。CLI 等价形式是 `inspect-yara-matches PATH --rule-paths RULE`。引用文件 SHA-256 与每个规则文件的 SHA-256，连同匹配的规则、tags、meta 与字符串偏移。`data` 是实现方的显示文本；确切字节请读 `file_offset` 处的 `length` 字节。`coverage.status: "partial"` 表示超出 `max_matches` 的字符串匹配被计数但未列出；调高 `max_matches` 可列出。编译错误是 `invalid_request` 并指名规则文件；修正规则而不是重试。命令缺失是 `capability_unavailable`；yr 扫描错误会让调用失败而不是返回部分匹配。未匹配的规则没有匹配；这不说明原因。见 [YARA 规则匹配](https://github.com/morluto/rea/blob/main/docs/guides/native/yara-matches.md)。

## SQLite 快照

用 `inspect_sqlite_database` 配显式本地数据库快照获取其 schema，以及来自某张确切普通表的可选行。它需要原生 `DatabaseSync.limits` API，因此 REA 运行在 Node.js 22.x 时不可用。它还会占用相邻的 `-wal`；引用其结果时保留两个原始 digest。默认输出是紧凑清单；选定的表只展开自己的 schema 并采样 20 行。选 `columns` 以避开无关或大单元格；只有需要完整 schema 细节时才请求 `schema_scope: "database"`。有限样本有用时选 `row_limit`，并保持截断与未指定行序的显式性。虚拟表、影子表与视图是 schema 事实，不是行读取目标。REA 检查私有副本并保持源文件不动；检查前先取得一致的静止数据库/WAL 快照。见 [SQLite 快照](https://github.com/morluto/rea/blob/main/docs/guides/data/sqlite-databases.md)。

## JVM 字节码

归档中的单个类：选定确切成员，保留其归档路径、发布与 digest。先提取该成员。`org/example/Feature` 这样的前缀也会选中 `FeatureTest` 与嵌套类。用 `inspect_jvm_decompiler` 诊断调用方本地的 Vineflower 启动器。安装任何东西之前先询问。

用 `decompile_jvm_artifact` 配绝对类/JAR/ZIP 路径、新的绝对 `output_directory`，只带所提供的 `classpath` 文件。保留 manifest 与诊断。对照原始字节码核查缺失方法与意外声明。即使成功退出，生成的 Java 也可能隐藏桥方法或依赖缺失的类。见 [JVM 源码导出](https://github.com/morluto/rea/blob/main/docs/guides/artifacts/jvm-analysis.md)。

## 已记录的 Linux 崩溃

用 `inspect_recorded_crash` 配显式的 Linux x86-64 ELF core 路径，检查历史线程寄存器、信号、原始 note 与原始文件区间。它独立于活动的反汇编目标。绑定源的寄存器值与 note 字节是观测；缺失 note、信号-线程关联与当前可执行文件/库身份保持未知。PID 是历史元数据，绝不授权实时附加或控制。

可选的 `include_debugger_context` 分面通过调用方自备的 GDB/pwndbg 在受管的仅 core 会话中添加映射候选。显示名不确立当前文件身份；报告为零的标志位让权限保持未知。请求的不可用上下文会带 setup 指引失败。确切的上游 profile、边界与验证覆盖见[已记录崩溃](https://github.com/morluto/rea/blob/main/docs/guides/native/recorded-crashes.md)。

## 离线 ELF 布局

用 `inspect_binary_layout` 配显式本地 ELF 路径，获取文件支持的节、符号、重定位、链接名与静态缓解推断，而不打开反汇编目标。该完整记录已被保留时，调 `inspect_analysis_view` 取摘要、缓解或链接分面、单个节或符号，或稳定分页。不要为读单个对象重跑解码器。

## 离线 WASM

用 `inspect_wasm_artifact` 配调用方自备的 WABT 检查选定的本地字节。计数、验证与 WAT 身份在第一个 MCP 调用上选 `detail: "summary"`。完整的原始 Evidence 保持保留；用 `normalized_result.parent_evidence_id` 取确切导出或文本页。省略或完整 detail 保持既有的完整结果。
对已完成的结果，用 `inspect_analysis_view` 配其报告的保留引用取摘要，或 `view: {kind: "wasm", facet: "exports", offset: 0, limit: 32}`。分面还包括 sections、imports、candidates、glue、WAT、headers、details 与 tool profile。文本偏移按 UTF-16 code unit 计数；跟随 `next_offset`。MCP 回复超大后完整源仍保留。不隐含目标执行或网络获取，WAT 是解码表示。

要比较确切 core 模块的导入/导出差异，用 `compare_wasm_interfaces` 配两份完整检查 Evidence 记录（或当前会话的保留引用）与显式范围。保留未知类型/重复名；静态接口相等不是运行时兼容。CLI 接受 `rea compare-wasm-interfaces input.json --json` 的完整内联 Evidence，或 `--evidence-bundle /absolute/path/evidence.json` 的精确引用。检查返回摘要时用完整父 ID。

## 离线 APK 签名

对选定的本地 APK/ZIP/AAB 用 `inspect_apk_signature`。默认 MCP 摘要保留完整 Evidence。选 `view.collection: signers/digests/lineage`，带 scheme 或 ID 批量、字段与分页；删除后用 `inspect_analysis_view` 的 `apk-signature` kind 做保留读取。ID 保留产物/scheme 范围与签名者链接；`fields: []` 保留身份链接。空页保留部分解码原因与未知真实性。CLI 紧凑交付需要 `--evidence_output` 保存完整父级。
它读取 APK Signing Block（v2/v3/v3.1）与 v1 `META-INF` 签名而不执行任何东西，并报告每个签名者的证书事实（v1 是 PKCS#7 块的 SignerInfo 指名的证书）、声明的 v3 轮换 lineage、声明的 source-stamp 证书，以及 SHA-256/SHA-512 digest 的声明内容 digest 是否与当前字节匹配。该匹配不是签名验证：改了字节的人都能重算 digest。`posture` 概括仅 v1 签名（无法区分纯 v1 APK 与 v2/v3 块被移除的 APK）、跨 scheme 观测到的签名者一致性、v1 签名者是否等于块 scheme 签名者（`false` 值得注意）、每个不一致的签名者是否出现在声明（未验证）的轮换 lineage 中，以及最强的 scheme。
它绝不声称真实性：没有签名或 lineage 经过密码学验证。

## 原生目标

对静态 Visual Basic 6 原生代码 OCX/DLL 调查，见 [VB6 工作流](vb6-native-ocx.md)。接口元数据、编译器模式与重建的实现是相互独立的证据。

`open_binary` 之后，直接使用聚焦的搜索、过程或函数工具。目标元数据或清单上下文有助于回答问题时用 `binary_overview`。优先字面搜索、名称、反编译、调用者、被调用者与交叉引用。地址与恢复的伪代码是分析观测，不是原始源码。provider 不可用与不支持的元数据保持未知而非虚假。

大型伪代码在第一个 MCP 调用上用 `detail: "summary"` 请求 `procedure_pseudo_code`。它保留完整观测并返回原始选择、文本可用性与长度，不带正文。用 `normalized_result.parent_evidence_id` 配 `inspect_analysis_view` 与 `view: {kind: "native", facet: "pseudocode", offset: 0, limit: 20000}`；后续页跟随 `coverage.next_offset`。单页超过客户端或传输预算时选更小的 limit。偏移与 limit 按 UTF-16 code unit 计数，不是行或 token。页复用同一观测，不重复反编译。null 与空文本保持区分。省略或 `complete` detail 保留完整内联交付。摘要交付需要保留会话，且不减少反编译的工作或内存。

对已完成的 `analyze_function` 档案，用 `inspect_analysis_view` 配 `view: {kind: "native", facet: "value_flow_operations", offset: 0, limit: 32}` 与确切的保留 Evidence ID 读取选定事实，无需重新分析。默认 MCP 回复已经是该档案的摘要：其 `normalized_result.parent_evidence_id` 就是要翻页的保留 ID，其 null 计数标记 provider 未记录或声明不可用的分面。原生分面还包括 procedure、pseudocode、assembly、basic blocks、comments、callers/callees、references、unresolved calls、referenced strings 与 names、native API record 以及值流摘要。伪代码偏移与 limit 按 UTF-16 code unit 计数；续页用返回的 `next_offset`。provider 限制与不可用事实保持显式；完整父 Evidence 保留。

对大型 framework，`inspect_macho` 会返回数 MB 的导入与导出。选 `detail: "summary"` 获取 slice 身份、UUID 与每 collection 计数，然后用 `view: {kind: "macho", facet: "exports", offset: 0, limit: 64}` 与 `normalized_result.parent_evidence_id` 对行分页。分面有 entrypoints、architectures、build_metadata、load_commands、dependencies、imports、exports、segments 与 provenance。`source_exhaustive: false` 表示可能存在未返回的符号。

要一次运行看清 Mach-O 实际调用哪些函数或 Objective-C 方法，用 `observe_native_calls` 配显式断点与有界的 `duration_ms`/`max_events`。它在 LLDB 下启动新进程，因此目标会运行、可能改文件或用网络。Hardened-runtime 目标需要 `get-task-allow` entitlement。
函数断点用确切的 LLDB 运行时名：传 `inspect_macho` 导出或导入的 `runtime_name`（`main`），而不是其符号表 `name`（`_main`）。REA 不翻译断点名。仅选该 image 时把 `module` 设为其镜像文件名；否则已加载的系统镜像也会匹配。归属调用之前先检查保留的位置与模块路径。

不带参数用 `binary_session` 检查打开的目标、选定的 provider 与对齐情况。其默认摘要 `result.tool_availability` 携带按当前状态分组的完整工具清单。展开每组的 `names` 并继承清单级客户端要求，除非组级覆盖；可用性、原因、修复建议与模式保持内联。provider 候选保留可用性与目标支持状态、代码与原因。`omitted_fields` 指名摘要省略了什么；`{"detail": "complete"}` 补充每个不可用候选的 `remediation`、provider 诊断、候选能力集，以及工具表面、`effects` 与 `annotations`。这些数组从固定词表取真值标志，因此省略的已知标志为 false。目标或 provider 状态变化时，`tools/list` 仍是完整工具 schema 的规范来源。

provider 能力组携带 provider 身份与有序限制。把每组的 `shared_limitations` 前置到该组的 `limitations` 可恢复操作的完整有序列表。候选能力随完整 detail 返回，描述可能的 provider。顶层会话能力描述当前路由，`analysis_provider_binding` 标识选定的 provider。

## 跨进程继续可编辑的 Ghidra 分析

任务跨多个 agent 会话时，选定 Ghidra 后检查 `binary_session`：当前 provider 的 `capabilities[].shared_limitations` 说明 Program 检查点是否启用或会话是否 ephemeral。成功的原生查询能区分初始分析与真正恢复的已打包 Program；不要仅因检查点模式启用就推断发生过恢复。

ephemeral 模式下，选一个私有的绝对目录并在启动 REA 的环境里设 `REA_GHIDRA_CHECKPOINT_DIR`。更改该启动配置后重启 MCP 服务器；没有任何当前工具调用或运行时分析设置更新能启用它。Linux/macOS 上的原生 ELF/PE/Mach-O 导入受支持；见[检查点设置与限制](https://github.com/morluto/rea/blob/main/docs/getting-started/installation.md#automatically-checkpoint-an-owned-ghidra-program)。

该设置启用后，正常打开会自动恢复兼容的已保存 Program。初始完成的分析会被保存，`close_binary` 保存其后的元数据编辑；不需要单独的保存/恢复工具。报告的保存失败要修复并重试 close。取消或进程失败可能丢失最后一次成功保存之后的编辑；未完成的初始分析无法续跑。为后续进程保持相同的检查点配置。Evidence/Unknown 历史与不可变的 REA 查询快照有独立的持久化工作流。

## 复用调用方选定的 Ghidra 分析

调用方提供已展开的项目时，配置 `REA_GHIDRA_PROJECT_PATH`（`.gpr` 标记）与可选的 `REA_GHIDRA_PROGRAM_NAME`（一个根 program），然后在 `open_binary` 前重启/重连。CLI 使用相同配置。REA 只以 `-process -noanalysis -readOnly` 打开绑定指纹的自有副本；原始项目文件不被引擎打开、不被保存。数据库编辑、导入覆盖与修复脚本在该模式下不可用。把原始分析完整度/设置当作未知，把先前的编辑当作调用方项目状态。program 记录的导入 digest 必须与目标匹配；项目内容变化需要重新打开以获取新 profile。见[设置与准备指南](https://github.com/morluto/rea/blob/main/docs/getting-started/installation.md#reuse-an-existing-ghidra-project)。

## Ghidra 启动截止时间恢复

第一次 Ghidra 查询期间的 `provider_timeout` 可能覆盖导入、自动分析、bridge 启动与就绪检查。默认 330,000 ms 可通过 `REA_GHIDRA_STARTUP_TIMEOUT_MS` 配置；更小的查询仍需要同样的冷导入。

错误指名 `ghidra.startup_timeout_ms` 时，用 `update_analysis_settings` 配 `action: "set"` 与报告界限内的更大值调它。在下一次启动尝试之前解决保留的清理归属。不需要重启 REA；已接受的启动保留其原始预算。遵循错误的会话级重启指引，修复建议要求该生命周期步骤时，在关闭并重新打开目标前保留有用的 Evidence。

每函数超时则更新 `ghidra.decompile_timeout_seconds` 并在既有 Program 上重试同一函数。显式 `null` 移除该每函数截止时间。错误已提供设置与界限时检查是可选的。运行时更新在 REA 退出后消失；环境变更只为未来的 REA 进程播种。

客户端的工具调用截止时间必须容纳启动加上所请求的查询；服务器设置与进度通知不能覆盖它。CLI 分析避开 MCP 客户端截止时间，但保留 provider 截止时间。例如：

```sh
REA_GHIDRA_STARTUP_TIMEOUT_MS=1800000 rea analyze /absolute/path/to/app.exe --provider ghidra --json
```

三十分钟只是示例预算，不是完成保证。保持宿主 CPU 与内存控制。仅在缺失覆盖可接受时禁用特定昂贵的分析器，并保留由此产生的限制。导出的 C 与内嵌资源仍是有用的独立证据，但超时不能确立完整分析或代码不存在。见[截止时间与客户端指南](https://github.com/morluto/rea/blob/main/docs/reference/mcp-contracts.md#ghidra-first-query-deadlines-and-recovery)。

## Bridge 请求上限

Hopper 与 Cutter 共享 `REA_BRIDGE_MAX_REQUEST_BYTES`。未设置时两侧都用 16777216 字节。载荷预算不含结尾 LF。7464 到 536870887 的十进制整数可升降该上限。下限容纳最大的有界符号名命令。Cutter 状态紧凑时仍返回其 session id 与至多 64 个完成回执。放得下时包含其路径，放不下时路径未知，因此旧描述符路径不会与新代配对。最大值是编码后的载荷，比 Node 的字符串上限小 1 字节，使封帧 LF 仍放得下。Cutter 以有界块测量、签名并写出能放下的响应。bridge 只在新生读取的字节中搜索封帧 LF。客户端在解析前把每个 socket 块反转义成一个响应字符串，因此该上限不会让分页线上帧与另一份拼接副本共存。无效值是配置错误，不回退到 16777216。`bridge.max_request_bytes` 可在运行时用 `update_analysis_settings` 修改。启动种子是 `REA_BRIDGE_MAX_REQUEST_BYTES`。从同一环境启动 Hopper 或 Cutter，bridge 保持其启动时的上限，直到该 bridge 再次启动。没有该设置的带外 bridge 保持 16777216 字节。客户端仅在 hello 证明存在活的已认证 bridge 之后才在发现阶段报告该不匹配，并且不发送状态请求或命令。过期描述符被忽略。任何一个这样的活上限不同，发现就失败，即使另一个活会话匹配。因该上限被丢弃的命令响应保持为带 `output_truncated` 的未知执行。从未发送其认证帧的 hello 不占用 accept 循环。至多 8 个连接线程运行；进一步的 accept 被关闭，线程启动失败不会停止监听器。`completed_connection` 是已终止连接的最长前缀。稠密标量回复以有界批编码。
25000 ms 的 Cutter 请求截止时间与 256 候选的发现预算仍无运行时覆盖。

## 选定的原生事实与调用图

对大型 `get_call_graph`，或反复的 `procedure_address`、`procedure_callees`、`procedure_callers` 与 `resolve_containing_procedure` 查询，前 64 条记录观测已够用时选 `detail: "summary"`。从返回的父 Evidence ID 读后续的 `native-observation` 页。图消息 ID 索引该页的确切文本字典；保留 level、源索引、失败节点与部分/未知关系覆盖。通过 `native-context` 分面 `overview`、`analysis-profile`、`limitations` 与 `result-limitations` 读引用的源上下文。仅对相同 digest 复用已检查的上下文/profile 值；在读完注意事项之前，超出返回事实的解读保持未知。完整 Evidence 保持保留且可导出。小的完整回复可能比额外的上下文/页调用更省 token；把已完成的任务与发现算进去。

## 静态内存与原始文件字节

对 Ghidra 与 Kuna，`read_bytes` 读取已初始化的分析内存，包括加载器 fixup；不读取运行中的进程。Kuna 在 `raw_result.bytes` 中列出每个 fixup 的原始文件字节。解码表之前检查 `returned_bytes` 与 `complete`。不完整的读取是缺失覆盖，不是零填充的尾部。用 `list_segments` 检查所选块的初始化与地址空间事实，并把不可用的事实保留为未知。

用 `address_to_file_offset` 把一个观测到的地址锚定到原始文件字节。第一个地址的映射不确立整张表的连续映射，加载器 fixup 可能让分析字节不同于源字节。把源区间与分析内存观测分开保存。

要找到使用已知常量或指令习语的代码，调 Ghidra `search_instructions` 配 `scalar`、`mnemonic` 与/或 `operand`，而不是反编译每个函数。它只搜索已反汇编的指令，不合并跨指令拆分的常量，因此无匹配不是缺席的证明。`truncated: true` 表示指令预算终止了该页；用 `next_cursor` 继续。

要用 Ghidra 在另一个构建中找到已知函数，先对它在旧构建中的条目调 `derive_byte_signature`，再在新构建中用返回的 `pattern`、`mask`（除非为 null）调 `search_bytes`。一次匹配即新地址；无匹配表示指令变了，不是函数消失了。

`xrefs` 覆盖一个地址。要找到使用表或字符串任意字节的代码，调 Ghidra `procedure_references` 配其地址、`direction: "incoming"` 与 `size`；每条边保留其指向的确切字节。

指针表可能指向由构造函数填充的可写槽位，而不是直接指向不可变资源。未初始化的块或观测到的零不确立该槽位之后的运行时值。跟随 `xrefs` 与相关写入者的汇编或伪代码；把记录到的赋值与推断的执行顺序区分开。没有必要的初始化证据时，不要用零替换不可读的字节，也不要断言资源缺失。

## 用 Ghidra 处理 DOS MZ

对已准入的 DOS MZ 目标，用 `inspect_native_load_image` 对照不可变快照核查实测加载字节、文件映射、重定位与入口。保持 `mismatch` 与 `unsupported` 显式。已验证的导入覆盖报告的静态镜像，不是运行时 DOS 或 PC-98 硬件行为。

加载镜像报告很大时，选 `detail: "summary"` 并用 `inspect_analysis_view` 的 `native-load-image` kind 查询其 `parent_evidence_id`。选择 `relocations` 或 `mappings` 等 collection，只选所需字段，用 offset/limit 分页。原始索引保留同地址的备选项。null collection 表示未记录或不适用；分页不会把不受支持的验证升级。CLI 摘要交付需要 `--evidence_output`，完整源 Evidence 才保持可访问。

Ghidra 反编译时，`procedure_pseudo_code` 也接受 `procedure: "file-offset:0x..."`；CLI `rea decompile <path> --file-offset=0x... --provider ghidra` 在内部解析源字节偏移。未解析的 0x 前缀数值过程选择符也会回退到唯一的文件映射。既有符号与分析地址优先；多个映射以歧义失败。保留返回的 file-offset 与地址位置及原始选择观测。ELF 虚拟地址与文件偏移是两回事；绝不假设任意偏移加镜像基址就是分析地址。

完整的函数体区间使用闭区间端点，可能含间隙。不要把外层跨度当作代码。
对加壳目标，保留原始与单独派生的产物身份；反编译解壳 stub 不能恢复解壳后的程序。

读 Objective-C 派发元数据时，区分类实现方法与协议要求：类方法报告 null 的 requirement 标志，解码出的协议声明保留 required 与 optional 事实。属性 attribute 保持原始的名称/值 token；解码的 `N` 标记或默认原子行为用属性的 `atomicity` 字段。null 的类/元标志、ivar 计数、atomicity 或只读值表示选定的 provider 未确立该事实。仅凭符号名不证明类是根类或没有 ivar。

## 托管 PE/CLI

从 `inspect_managed_artifact` 开始。REA 的规范托管检查是无执行的：不要声称它加载、反射、执行或解析了程序集。保持托管/原生边界与不可用的重建事实显式。自备的重建 oracle 与规范解析器相互独立，不得成为隐式 setup 依赖。

身份/分类问题在第一个 MCP 调用上可显式选 `detail: "summary"` 的 `inspect_managed_artifact`。它保留完整元数据，返回带完整分类/证据的可链接概览、可空的 module/MVID、frameworks、元数据覆盖/问题/限制与返回行计数。默认的完整请求保持不变。用 `inspect_analysis_view` 读原始行，source 为 `normalized_result.parent_evidence_id`，视图 `view: {kind: "managed", collection: "attributes", offset: 0, limit: 16}`。collection 是 `references`、`resources` 与 `attributes`。分页不重复解析。部分/不可用覆盖下，返回行耗尽不证明元数据完整或不存在；保留构建局部 token 及其产物/MVID 范围。

`inspect_managed_members` 总是返回程序集全域的 `member_refs`，即使只选一个类型。关于选定类型的问题，选 `detail: "summary"` 配 `type_names`；它返回选择（含未匹配名）、覆盖与每 collection 计数。用 `view: {kind: "managed-members", collection: "call_edges", offset: 0, limit: 64}` 对 `types`、`exported_types`、`fields`、`methods`、`member_refs`、`call_edges`、`field_accesses`、`user_strings` 或 `unresolved_definitions` 分页。最后一个 collection 分页检查过的 TypeDef 与 MethodDef 坐标，带失败的名称列。分页受支持的 collection 之前先用确切的 `names` 与 `declaring_types` 过滤。紧凑的方法查找请求 `fields: ["name", "declaring_type", "signature"]`；省略 `body` 以避开锚点。身份 token、原始 `source_index`、module/MVID 与源覆盖保持保留。把空匹配解读为缺失之前，先检查 `unresolved_filter_rows`。

### .NET 资源集

`.resources` 文件（magic `0xBEEFCACE`），如 WPF 程序集持有 BAML 的 `<Assembly>.g.resources`，是一种产物：`inspect_artifact` 不需要 provider。每个具名资源是一个成员，其字节是存储区间：字符串为 UTF-8，字节数组与流为其载荷，基元为存储字节并在 `format_metadata` 中带解码的 `value`。序列化对象保持 `value_kind: "serialized"` 与 `user_type_name`，绝不反序列化；不要声称其内容。`name_hash_matches` 为 false 或根的 `name_hashes_sorted` 为 false 意味着运行时按名查找失败。用 `extract_artifact` 配 occurrence ID 写出选定成员；作为路径冲突的名称一次只提取一个。

CLI 头声明了 Resources 目录的托管程序集按 `dotnet-assembly` 清点：每个内嵌 ManifestResource 是一个持有其存储字节的成员，链接资源只在根元数据中具名。从中提取 `<Assembly>.g.resources`，再按资源集检查该文件。`inspect_baml` 解码提取出的 `.baml` 视图：带类型、`x:Name`、字典键与 code-behind 连接 ID 的元素树，带转换器与标记扩展的属性值，`Binding` 路径与 `StaticResource`/`DynamicResource` 键。WPF 自身的类型名来自固定表；几何与系统资源键被指名而不解码。见 [WPF BAML 文档](https://github.com/morluto/rea/blob/main/docs/guides/managed/baml.md)。
`recover_protobuf_descriptors` 读取 Google.Protobuf 生成的 `<File>Reflection` 静态构造函数传给 `Convert.FromBase64String` 的 base64 字面量，返回每个 `.proto` 文件的 package、messages 与 services，外加一份 FileDescriptorSet（依赖在前，补充 well-known imports）供保存并作为捕获的 `descriptor_set_path`。加密或运行时构造的字符串不可达；空结果不是未使用 protobuf 的证明。见 [protobuf 描述符](https://github.com/morluto/rea/blob/main/docs/guides/managed/protobuf-descriptors.md)与 [.NET 资源集](https://github.com/morluto/rea/blob/main/docs/guides/managed/dotnet-resources.md)。
`inventory_managed_features` 映射应用的功能面：它定义的枚举（以 Type、Kind、Mode 或 Category 结尾的名称被标记）、每个在调用前直接为枚举参数压入的常量（枚举定义在同一程序集时附其命名的成员），以及 GUID 字符串字面量，各带其方法 token 与 IL 偏移。混淆会重命名类型与方法，但保留枚举值与字面量，因此这些调用点指向功能背后的代码。在单独的本地化或 contracts 程序集上运行它，可为其中定义的枚举命名取值。它只识别与列出。见[功能清单](https://github.com/morluto/rea/blob/main/docs/guides/managed/feature-inventory.md)。

### .NET NativeAOT

NativeAOT 二进制包含原生机器码，普通 CIL 反编译器无法恢复原始方法体。托管元数据/CIL 缺失时，把它归类为原生分析路由，不要声称源码恢复。用选定的深度 provider 打开原生镜像，检查函数、字符串、调用与引用；把反编译器输出描述为伪代码与推断。

NativeAOT 镜像可以是 PE/COFF、ELF 或 Mach-O 的可执行文件与共享库。用文件字节与加载器元数据识别它们，而不是后缀。对打包的应用，用 REA 的产物工具清点/提取，保留确切的内嵌镜像身份。PDB、ELF 调试或 dSYM sidecar 只有在 provider 接受且匹配时才是补充证据。

REA 为带 .NET 8 RTR 9.1 元数据的 x64 PE 目标内置只读快照解析器。可选的 headless Ghidra 适配器在 Linux 上增加数据库注解与更广的元数据恢复；它需要显式配置的 NativeAOT JAR。这些是独立的路由。内置解析器也在 Windows Ghidra P0 上运行；从其报告读冻结的字面量，因为 `search_strings` 不含它们。设置、支持的布局与宿主限制见 [NativeAOT 指南](https://github.com/morluto/rea/blob/main/docs/providers/ghidra-nativeaot.md)。保留二进制身份，并把派生元数据与 Ghidra 数据库观测区分开。恢复的类型与原生伪代码不是原始 C# 源码。Windows Ghidra P0 没有数据库变更权限。

## 包与提取

产物图与发现有助于回答问题时，对应用 bundle、归档、ZIP/APK/IPA/MSIX/AppX、ASAR 或 DMG 输入用 `inspect_artifact`。它内联返回完整的产物图。使用图 manifest ID 时引用它们。

对 IPA 或 macOS `.app`、ZIP 或 DMG，把清单 Evidence 传给 `project_apple_application_graph`。它按路径约定报告应用根与嵌套 bundle：app extension、XPC service、framework、login item、系统与驱动扩展以及 plug-in。它还列出特权 helper、launchd plist、符号链接，以及每个 bundle 的 `info_plist_path` 与可执行候选。角色是路径约定，不是解析出的 plist；用 `inspect_plist` 读列出的 plist。

对 `.app` 或 Mach-O 执行 `open_binary` 后，用 `trace_dylib_resolution` 看每个 `@rpath`、`@loader_path` 与 `@executable_path` 加载对 bundle 中每个可执行文件到达哪个文件。它还列出缺失或弱加载，以及缺失的更早 `@rpath` 候选。大型 bundle 用 `roots` 或 `architecture` 收窄。系统路径保持未确定，因为 dyld 共享缓存提供它们。

需要受支持格式物化的文件时用 `extract_artifact`。它提取活动目标并接受可选的 `integrity_policy`；见 [MCP 契约](https://github.com/morluto/rea/blob/main/docs/reference/mcp-contracts.md)。它把所有普通文件物化到 REA 选定的新临时目录。符号链接与加密条目是清单事实，不是可提取文件。结果报告物化目录；调用方不选目的地。不需要单独的权限授予。

对 iNES 与 NES 2.0 卡带，`open_binary` 识别字节签名而不带可执行架构。`inspect_artifact` 保留头部事实及每个 PRG/CHR 文件单元的偏移、长度与 SHA-256；其嵌套清单的 `ines.reconstruction` 按整文件 digest 核对实际有序区域字节。提取包含原始头部、可选 trainer、NES 2.0 杂项 ROM 字节与未解读的尾部字节。这些文件单元不是 mapper/CPU bank 映射；NES 2.0 的 RAM、时序与主机值是头部声明。UNIF、被改写的遗留头部、畸形的 NES 2.0 声明与被截断的载荷被显式拒绝。不执行模拟器或 6502 分析。见 [iNES 指南](https://github.com/morluto/rea/blob/main/docs/ines-containers.md)。

受支持 macOS 宿主上，原生 DMG 遍历自动使用只读挂载，带受管的临时挂载目录与清理。不需要审批标志。不受支持的宿主或挂载失败保持显式限制；只有根身份可用时不要声称子清单。DMG 提取不可通过 `extract_artifact` 使用。在 macOS 上访问 DMG 文件：用自己的工具创建只读挂载，从该挂载选定文件进行分析，结束时卸载自己创建的挂载。REA 的检查挂载是临时的，不是镜像内容的保留导出。

对无头 DOS COM，显式用 `format: "dos-com"` 打开（CLI `--target-format dos-com`）。不要传 loader 或基址。信任函数分析之前先检查加载镜像。Ghidra ComLoader 导入记录 `loader: "ComLoader"` 与 `load_address: "0000:0100"`（线性入口 `0x100`，文件偏移为零），外加 `0000:0000` 处的零填充 PSP 占位。被 ComLoader 拒绝的镜像记录 `loader: "BinaryLoader"`、`load_address: "1000:0100"`（线性 `0x10100`）与 `loader_fallback.reason`。段上下文是为分析施加的。PSP 内容、栈与设备状态保持未建模。见 [DOS 指南](https://github.com/morluto/rea/blob/main/docs/providers/ghidra-dos.md)。

用 `inspect_byte_entropy` 在提取前分诊高/低熵区间，用 `inspect_file_strings`（`rea inspect-file-strings PATH`）列出任意文件中带确切字节偏移的可打印 UTF-8 与 UTF-16 字符串；固件 blob 的 CPU 家族、字节序或 Cortex-M `base_address` 未知时，用 `inspect_firmware_architecture_candidates`（`rea inspect-firmware-architecture-candidates PATH`）：它检查 CRC 验证的 uImage 头、内嵌 ELF `e_machine` 共识（无严格多数时为 `mixed`）、其加载基址与程序自身函数指针对核对的 M-profile 向量表，以及不对齐的 prologue/返回操作码余量，全程不打开会话。
它还会找到 `objcopy -O binary` 从 PIE 留下的 ELF 动态表，并报告其隐含的加载基址、动态符号与重定位。
见[固件 CPU 候选](https://github.com/morluto/rea/blob/main/docs/guides/firmware/firmware-architecture-candidates.md)。
解码 ARM M-profile 异常/IRQ 表以获取 raw-image 变体名（`armv6-m` 到 `armv8.1-m.main`）或 RISC-V `mtvec` 跳转槽，标记清除 Thumb bit-0 异常与共享 dummy handler，并可选通过 `svd_xml` 绑定 CMSIS-SVD `<interrupt>` 名称，用 `inspect_firmware_vector_table`（`rea inspect-firmware-vector-table PATH --architecture ARCH --base-address HEX`）。
见[固件向量表](https://github.com/morluto/rea/blob/main/docs/guides/firmware/firmware-vector-tables.md)。
已知 `base_address` 的原始固件，用 `inspect_firmware_mmio`（`rea inspect-firmware-mmio PATH --architecture ARCH --base-address HEX [--svd-xml XML] [--detail summary]`）找出代码访问的外设地址：`arm-thumb`、`arm-a32` 与 `xtensa` 的字面量池加载，`riscv32`/`riscv64`、`mips32le`/`mips32be`、`ppc32be` 与 `arm64` 的拆分立即数对，归因于可选的 CMSIS-SVD 外设与寄存器或架构块。保留的 `accesses` 与 `peripheral_groups` 用 `inspect_analysis_view` 的 `firmware-mmio` kind 分页。
见[固件 MMIO 访问反汇编](https://github.com/morluto/rea/blob/main/docs/guides/firmware/firmware-mmio.md)。
对 ESP32/ESP8266 flash dump 或剥离出的 `partitions/nvs.bin` 文件（`esp-nvs`），用 `inspect_esp_nvs`（`rea inspect-esp-nvs PATH [--partition-offset N] [--partition-bytes N]`）解码 ESP-IDF v1/v2 非易失存储页、CRC32 校验和、命名空间、字符串、整数、浮点数与多 chunk 的 v2 blob，把同一键的旧副本标记为 `superseded`；加密的 NVS 条目不解密。见 [ESP-IDF NVS 分区](https://github.com/morluto/rea/blob/main/docs/guides/firmware/esp-nvs.md)。
在打开的目标中分析已反汇编的 bootloader、RTOS handler、内核或 BIOS/UEFI 函数时，用 `inspect_procedure_hardware_instructions`（`rea inspect-procedure-hardware-instructions TARGET PROCEDURE --hardware-architecture ARCH`）提取非 MMIO 硬件通道（`MRS`/`MSR`、`CPSID`、`MCR`/`MRC`、RISC-V `csrr*`、Xtensa `rsr`/`wsr`、MIPS `mfc0`/`mtc0`、x86 `in`/`out` 与 `rdmsr`/`wrmsr`/`cr*`）。见[硬件指令通道](https://github.com/morluto/rea/blob/main/docs/guides/firmware/hardware-instruction-channels.md)。

对其他无头镜像（无 ELF/Mach-O/PE/MZ 头的嵌入式固件），用 `format: "raw-binary"`、`architecture`（`x86`、`x86_64`、`arm`、`arm64`、`6502`、`m68k` 或 `8051`）与 `entry_point`（`0x` 十六进制）打开。文件偏移 0 映射到该地址。Hopper 与 IDA 拒绝这种解释；Ghidra 用带通用语言的 `BinaryLoader`：`m68k` 与 `8051` 为大端，其余为小端。Cortex-M dump 加 `architecture_variant`（`armv6-m`、`armv7-m`、`armv7e-m`、`armv8-m.base`、`armv8-m.main` 或 `armv8.1-m.main`）与 `base_address`，后者单独映射文件偏移 0；两者互相需要。省略 `entry_point` 则从向量表取 Reset，其前有头部时加 `vector_table_address`。奇数入口被拒绝。
结果报告规范地址（`0x08000000` 记作 `0x8000000`），并把省略的 `vector_table_address` 视为在基址处；当你的确切拼写很重要时，把请求连同其 `evidence_id` 一起保存在 Evidence 旁。大端 ARM 不受支持。
`6502` 选择 NMOS 6502；入口与完整文件映射必须落在 `0x0000..0xffff` 内。65C02、65816、卡带容器、bank 切换与 mapper 语义不受支持。`m68k` 要求偶数入口，并解码 68000 家族的 68040 超集。Amiga Hunk load 文件由 `inspect_artifact`（`amiga-hunk`）清点；把提取出的代码 hunk 作为 raw `m68k` 打开，带偶数 `entry_point` 于所选基址。raw 通道不读 Hunk 头或向量表。Mega Drive 或 Genesis ROM 是容器：`inspect_artifact` 读其头部，`.smd` dump 会被去交织为 `program.bin`。把该文件作为 raw-binary `m68k` 打开，`entry_point` 设为 `rom.bus_start`（24 位 ROM 起点，通常 `0x0`）。`8051` 把至多 64 KiB 的一张镜像映射进 `CODE`（`8051:BE:16:default`）；把分 bank 的镜像拆成 bank 文件，各自在其代码地址打开（完整 64 KiB bank 用 `0x0`，分页 bank 用窗口地址）。入口字节必须解码为一条指令。Bank-switch thunk 与 Keil `?C?CCASE` switch 分支不会被自动分析跟随；通过 `REA_GHIDRA_SEED_FILE` 把它们的目标作为函数种子提供。种子路径在 CLI 或 MCP 服务器启动时固定，并应用于其打开的每个 Ghidra 目标；其内容在目标打开时读取，且该会话打开期间不得变化（`seed_changed`）。每个 bank 优先用一次 CLI 调用（`rea decompile`、`rea function`），而不是共享 MCP 服务器。从字节模式派生的种子是推断；引用前在反汇编中逐个确认。Windows Ghidra P0 仅对 `6502` 准入 raw 镜像。见 [raw binary 指南](https://github.com/morluto/rea/blob/main/docs/providers/raw-binary.md)。

Intel HEX、S-record、UF2 与 DfuSe 文件是容器，不是 raw 镜像：`inspect_artifact` 列出地址区域（UF2 按 familyID，DfuSe 按 element 及其 alternate setting），`extract_artifact` 写出每个区域。区域可以装数据或向量表。仅当文件偏移零是确认的代码入口时才用默认 raw 映射。Cortex-M 遵循[区域分析步骤](https://github.com/morluto/rea/blob/main/docs/hex-records.md#analyzing-a-region)。UF2 编号缺口让覆盖保持未知；DfuSe 后缀 CRC 不匹配遵循 `integrity_policy`。见 [UF2 与 DfuSe](https://github.com/morluto/rea/blob/main/docs/uf2-dfuse.md)。

### Ghidra 中的函数注解

全新导入的会话准入注解；既有项目复用是只读的。用 `annotate_native_function` 为一个函数加名称、C 原型（`signature`）与/或入口注释，至少带一项显式变更。无调试信息目标的伪代码从单个指针读取固定偏移时，用 `define_native_data_types` 断言布局并设置原型；把得到的字段名当作你的假设（`signature_source: user_defined`，类型 `source: caller-defined`），不是恢复出的事实，并对照指令逐个确认偏移。内联复查其注解读回与刷新的档案。变更原子生效；空注释清除，省略字段保留。后续 MCP 调用可见编辑。自有 Program 检查点模式启用时，正常 close 保存它们；ephemeral 模式丢弃。CLI `annotate-native-function` 在输出更新结果后的关闭遵循相同设置。必须跨进程存续的编辑之前，选择[检查点工作流](#continue-editable-ghidra-analysis-across-processes)。原始可执行字节不变；编辑使不可变快照失效。Windows P0 不准入数据库变更。仅命名时，`set_address_name` / `set_addresses_names` 在 Ghidra 上同样可用：它们为函数入口或数据地址命名（primary labels），返回紧凑的每地址成功布尔值而不是档案。Ghidra 拒绝请求同名、或该名字已被另一个选定地址占用的批量地址；`raw_result.failures` 给出每个失败的原因。

切换 provider 或更换目标可能使活跃的 Ghidra 数据库退役并丢弃其编辑，即使新 provider 在后续调用上失败。同目标、同 profile 的重开保留活跃数据库。保留的注解 Evidence 记录发生了什么；它不恢复编辑。

`compare_functions`：在 MCP 会话开着时，于编辑前后各取一次 `analyze_function` Evidence；注解 Evidence 不是比较输入。比较要稍后进行时，在 close 前导出所需 Evidence。经认证的同产物坐标把重命名条目保留为 `matched / same-entry`，规范 `entry_address` 内联；名称与确切文本变化仍是独立维度。这需要兼容的架构、provider 持有的映射与选定镜像承诺。仅相等的数值地址无法确立对应关系；匹配仍有歧义时检查保留的源 Evidence 与覆盖。

## 离线 PE 资源清单

用 `inspect_pe_resources` 配绝对 `path`，或 `rea inspect-pe-resources ./selected.exe --json`，在不打开原生目标的情况下做可移植 PE32/PE32+ 资源检查。保留返回的 Evidence：类型/名称/语言 ID 与 UTF-16 名称、原始目录/数据/载荷区间、code page、载荷哈希与静态图标组引用。同语言图标解析是显式的；缺失引用与大小不匹配保持可见。其他载荷不透明，该操作不解码图像、不模拟 Windows 资源加载。预算与受支持的树 profile 见[离线二进制诊断](https://github.com/morluto/rea/blob/main/docs/guides/native/binary-diagnostics.md)。

## 离线 PE 与 ELF 导出表

用 `inspect_native_exports` 配绝对 `path`，或 `rea inspect-native-exports ./libexample.so --json`，在任意宿主上读取 PE 导出目录或 ELF 动态符号表，而不打开原生目标。仅序号、转发与隐藏版本的导出保持区分；部分或不受支持的覆盖意味着清单不完整，不是导出缺失。Mach-O 用 `inspect_macho`。见[离线二进制诊断](https://github.com/morluto/rea/blob/main/docs/guides/native/binary-diagnostics.md)。

## Godot PCK

用 `inspect_artifact` 检查独立或内嵌的 pack。需要保留清单时用 `detail: "summary"`。用 `inspect_analysis_view` 按确切路径或 occurrence ID 分页。CLI 上加 `--evidence_output PATH` 把完整清单连同摘要一起保存。

分别比较观测到的哈希与源覆盖。加密成员的内容身份可能未知。只有在检查完整过滤结果并确认源覆盖之后，才把缺失匹配当作缺席证据。见 [Godot PCK](https://github.com/morluto/rea/blob/main/docs/godot-pck.md) 指南。

## 其他格式指南

选定检查器或提取命令之前，先为输入选定指南。它说明受支持的输入、可恢复的字段与覆盖限制。

### 游戏与应用包

- [UnityFS](https://github.com/morluto/rea/blob/main/docs/unityfs.md)
- [Java runtime images](https://github.com/morluto/rea/blob/main/docs/guides/artifacts/jimage-runtime-images.md)
- [wxapkg](https://github.com/morluto/rea/blob/main/docs/wxapkg.md)
- [macOS flat 安装包](https://github.com/morluto/rea/blob/main/docs/macos-pkg.md)
- [MetaTrader 编译程序](https://github.com/morluto/rea/blob/main/docs/guides/artifacts/mql-programs.md)

### 固件与文件系统

- [U-Boot uImage](https://github.com/morluto/rea/blob/main/docs/uimage.md)
- [Android boot images](https://github.com/morluto/rea/blob/main/docs/android-boot-image.md)
- [Android DTBO 分区镜像](https://github.com/morluto/rea/blob/main/docs/android-dtbo.md)
- [ISO 9660 光盘镜像](https://github.com/morluto/rea/blob/main/docs/guides/firmware/iso9660-images.md)
- [Qualcomm MBN 镜像](https://github.com/morluto/rea/blob/main/docs/guides/firmware/qualcomm-mbn-images.md)
- [Image4 容器](https://github.com/morluto/rea/blob/main/docs/guides/apple/image4-containers.md)
- [MCUboot 镜像](https://github.com/morluto/rea/blob/main/docs/guides/firmware/mcuboot-images.md)
- [Android OTA 更新载荷](https://github.com/morluto/rea/blob/main/docs/guides/firmware/android-ota-payload.md)
- [Android Verified Boot vbmeta 镜像](https://github.com/morluto/rea/blob/main/docs/guides/firmware/android-vbmeta.md)
- [Android sparse 镜像](https://github.com/morluto/rea/blob/main/docs/guides/firmware/android-sparse-image.md)
- [UBI 镜像](https://github.com/morluto/rea/blob/main/docs/guides/firmware/ubi-images.md)
- [Linux romfs 镜像](https://github.com/morluto/rea/blob/main/docs/guides/firmware/romfs-images.md)
- [ext4 镜像](https://github.com/morluto/rea/blob/main/docs/guides/firmware/ext4-images.md)
- [EROFS 镜像](https://github.com/morluto/rea/blob/main/docs/guides/firmware/erofs-images.md)

### 可执行格式

- [uClinux bFLT flat 可执行文件](https://github.com/morluto/rea/blob/main/docs/bflt-executables.md)
- [Amiga Hunk 可执行文件](https://github.com/morluto/rea/blob/main/docs/guides/native/amiga-hunk-executables.md)
- [Lua 预编译 chunk](https://github.com/morluto/rea/blob/main/docs/guides/artifacts/lua-bytecode.md)
- [Minecraft region 文件](https://github.com/morluto/rea/blob/main/docs/guides/artifacts/anvil-regions.md)
- [Classic Mac OS PEF 容器](https://github.com/morluto/rea/blob/main/docs/guides/apple/pef-containers.md)

### 主机 ROM 与可执行文件

- [Game Boy ROM](https://github.com/morluto/rea/blob/main/docs/guides/firmware/game-boy-roms.md)
- [Game Boy Advance ROM](https://github.com/morluto/rea/blob/main/docs/guides/firmware/gba-roms.md)
- [Java Card CAP 文件](https://github.com/morluto/rea/blob/main/docs/guides/artifacts/java-card-cap.md)
- [Ren'Py 归档](https://github.com/morluto/rea/blob/main/docs/guides/artifacts/renpy-archives.md)
- [Nintendo DS ROM](https://github.com/morluto/rea/blob/main/docs/guides/firmware/nds-roms.md)
- [Sega Mega Drive ROM](https://github.com/morluto/rea/blob/main/docs/guides/firmware/mega-drive-roms.md)
- [Nintendo 64 ROM](https://github.com/morluto/rea/blob/main/docs/guides/firmware/n64-roms.md)
- [PlayStation 可执行文件](https://github.com/morluto/rea/blob/main/docs/guides/firmware/psx-exe.md)
- [Switch 可执行文件](https://github.com/morluto/rea/blob/main/docs/guides/firmware/switch-executables.md)

## UEFI 固件与 NVRAM

`inspect_uefi_firmware` 出卷、文件与节映射，`inspect_uefi_nvram` 出变量存储头、名称与字节区间。`extract_uefi_firmware` 把选定文件写到父目录已存在的新的绝对 `output_directory`。

MCP 对图检查与提取返回摘要。对任一结果分页，调 `inspect_analysis_view`，`source.kind` 设为 `"retained-evidence"`、`source.evidence_id` 设为摘要的 `normalized_result.parent_evidence_id`，并选用下列视图之一。

- 固件卷用 `{"kind":"uefi-firmware","collection":"volumes"}`。对那些 collection 分页改用 `files` 或 `sections`。
- 已发布文件用 `{"kind":"uefi-extraction","collection":"files"}`。不重复提取地检查覆盖用 `derivations` 或 `gaps`。

MCP 上需要完整内联 Evidence 时请求 `detail: "complete"`。一次性 CLI 返回完整 Evidence。见[固件指南](https://github.com/morluto/rea/blob/main/docs/guides/firmware/firmware-analysis.md#uefi-flash-images-and-nvram-variable-stores)。

## ESP 镜像

对 ESP32 系列应用或 bootloader 镜像，先 `open_binary` 再用 `detail: "summary"` 调 `inspect_artifact`。`root_format_metadata` 持有观测到的 `header` 与 `descriptor`（其 `kind` 是 app 或 bootloader 角色），以及派生的 `chip`、`checksum`、`appended_sha256` 与 `undescribed_trailing` 区间。段行（`segment-NN.bin`）携带 `load_addr`、`classification`（`mapped`、`loaded`、`not-loaded` 或 `unknown`，按 ESP-IDF 的 `should_map`/`should_load`；RAM 区间不核查）与 `source_location`；用 `inspect_analysis_view` 配 `logical_paths` 选定它们。签名块是 `unverified`；`public_key_sha256` 匹配 eFuse key digest。

未知 `source_coverage` 意味着截断或未描述的尾部字节，如 `--ram-only-header` 镜像的 flash 段；不要据此推断缺失。已擦除的 flash 会被描述。完整性不匹配是事实，不是拒绝。ESP8266 镜像从不被自动检测：用户说文件是 ESP8266 镜像时，给 `open_binary` 传 `format: "esp8266-image"`；根 `format_metadata`（`esp8266-image`）持有 8 字节 `header`、`checksum` 与 `undescribed_trailing`，其段始终为 `unknown`。flash 加密的镜像不被识别。段不反汇编，RISC-V 或 Xtensa 段不能作为 raw-binary 打开。见 [ESP 镜像](https://github.com/morluto/rea/blob/main/docs/esp-image.md)。

## ESP flash 镜像

整片 flash dump 以 `esp-flash-image` 打开。`root_format_metadata` 持有 `partition_table`（其 `method`：`default`、`caller` 或派生的 `scan`）、`bootloader` 与 `apps` 的 ESP 镜像事实、`otadata` 记录、`partitions_outside_dump` 与 `boot_selection`。每张表都有 `boot_selection`：其 `basis` 指名 bootloader 的分支（无 otadata 时为 `no-otadata`，bootloader 拒绝该表时为 `none`，记录缺失时为 `unknown`），并列出其 `assumptions`；`running_partition` 始终为 `unknown`。每个镜像指名其入口 `path`。`detail: "summary"` 时根 kind 为 `esp-flash-image-summary`，每个镜像是紧凑 `summary`（chip、入口点、段计数、已分类的加载区间、签名块计数、descriptor 身份、完整性）；完整 detail 保留每个段。分区行（`partitions/<label>.bin`）携带声明的 `type`、`subtype`、名称、`flash_address`、`size` 与 flags；`encrypted` 是存储标志，不是密文的证明。`written_offset`/`written_end` 界定未被擦除的字节：事实说 `erased` 的 app 槽位仍可能持有旧镜像，且有说明此点的限制。对从另一个 flash 地址读的 dump，调 `open_binary` 配 `format: "esp-flash-image"` 与 `flash_offset`；`flash_dump` 已设置的 `esp-image` 在 next probe 中指名该偏移；被重定位的表可用 `partition_table_offset` 指名。没找到表意味着未知，通常是 flash 加密。提取把 `nvs_keys` 作为普通数据写出。见 [ESP flash 镜像](https://github.com/morluto/rea/blob/main/docs/esp-flash-image.md)。

## Bun standalone 可执行文件

`bun build --compile` 可执行文件把模块图存在 Mach-O `__BUN,__bun`、PE 或 ELF 的 `.bun` 节，或附加尾部中。`open_binary` 后 `inspect_artifact` 报告根格式 `bun-standalone`，带载体、结构布局、模块计数、入口点、原始 flags 与 compile exec-argv；每个模块保留其 `/$bunfs/...` 源名、loader、编码、大小与 SHA-256，sourcemap、bytecode 与 module-info 区域作为独立子节点。用摘要根元数据 `entry_point_logical_path` 作为确切清单 `logical_paths` 选择器，然后按其产物 ID 读选定内容节点；读取器负责虚拟名规范化与索引回退。`extract-artifact` 通过安全输出树写出存储内容；提取出的 JavaScript 交给 `analyze_javascript_application`。布局标签描述记录形状，不是检测到的编译器版本；未知或有歧义的布局不受支持。bytecode 被保留而不解码，可执行文件绝不运行。见 [Bun standalone 可执行文件](https://github.com/morluto/rea/blob/main/docs/bun-standalone.md)。

## Deno compile 可执行文件

`deno compile` 可执行文件把应用存在 Mach-O `__SUI,d3n0l4nd` 节、Intel Mach-O `<~sui-data~>` 尾部、类型 `0x53554901` 的 ELF `SUI` note，或名为 `D3N0L4ND` 的 PE `RT_RCDATA` 资源中。`open_binary` 后 `inspect_artifact` 报告根格式 `deno-standalone`，带载体、入口点、记录的选项，以及每个虚拟文件一个 occurrence，含大小与 SHA-256。转译输出、CJS 导出分析与 source map 是带该文件 `index` 与自己 `role` 的独立 occurrence。它们通常在文件路径上用 `.deno-*` 后缀，冲突时移到带索引的路径，所以要用报告的 `logical_path`。符号链接目标保持为记录的路径部分。无法列出的虚拟文件系统让覆盖保持未知。
环境文件值与 CA 证书字节连同其数量与字节长度一起保留在本地 Evidence 中。npm 快照长度被报告而不解码。`extract-artifact` 通过安全输出树写出存储文件；提取出的 JavaScript 交给 `analyze_javascript_application`。其他布局不受支持，可执行文件绝不运行。见 [Deno compile 可执行文件](https://github.com/morluto/rea/blob/main/docs/deno-standalone.md)。
