> **中文汉化版** · 上游：[garrytan/gstack](https://github.com/garrytan/gstack) · 原文件：`ARCHITECTURE.md` · License: MIT
> 翻译日期：2026-12-27 · 同步状态：上游 HEAD（2026-12-27 快照）· AI 辅助翻译 + 人工校对
> 术语以 [GLOSSARY.md](../../../GLOSSARY.md) 为准；代码块、命令与 frontmatter 字段名保持原文。本文件为翻译作品，非上游官方中文版。

# 架构

本文解释 gstack **为何**如此构建。安装、命令与贡献见 CONTRIBUTING.md。

## 核心思想

gstack 给 Claude Code 一套有主见的工作流 skill，以及一双看得见网页的眼睛。它最先伸手去够的浏览器是用户自己的 [Aside](https://aside.com) AI 浏览器（macOS 15+）：真实的 cookie、真实登录的账号、已经开着的标签页。Aside 未安装或未运行时—Linux、Windows、Aside 应用关着—gstack 自动落回它自己附带的浏览器：编译后 CLI（`$B`）背后的持久无头 Chromium daemon。同样的 skill，同样的证据行，两个引擎。

关键的洞见，是花了昂贵学费学来的：AI agent 想待在*你的*浏览器里，而不是一个模仿你的浏览器里。daemon 的每个特性—cookie 导入让它能以你登录、有头模式让你能看着、CAPTCHA 交接、让其他 agent 加入的隧道、带终端里 Claude Code 的侧边栏—都是为了缩小与你已经打开的那个浏览器的差距。Aside 就是配上 agent 级 CLI 的那个浏览器，所以在 Aside 开着的 Mac 上，skill 直接用它：

```
Claude Code                           Aside (the user's browser, macOS 15+)
─────────                             ─────
  bash: aside repl '<script>'   ───→   fresh sandboxed session
                                         • openTab(url) in the user's real profile
                                         • snapshot / click / fill / evaluate / screenshot
                                         • artifacts as base64 lines on stdout
                                         • tabs close when the script ends
  stdout: evidence lines +       ←───   exit code is always 0; truth is the
          GSTACK_STEP_OK sentinel       sentinel (or a `[error` line)
```

每个脚本一个流程。调用之间什么都不持久，所以 skill 的每一步都从 URL 重新导航、打印带标签的证据行，并经 `bin/gstack-aside-repl` 保存制品（它从 stdout 解码它们；脚本结束时该会话目录被删除）。完整契约—只检测绝不安装、只用自开标签、随便看需同意才动、凭证绝不经 agent 之手、页面返回的一切不可信—在 `scripts/resolvers/aside.ts` 里，并渲染进每个浏览器 skill 的 `{{ASIDE_SETUP}}`；`test/aside-driver.test.ts` 钉住其句子。[BROWSER.md](BROWSER.md) 是读者版。

规划与审查 skill 的 web 研究也先走同一扇门：在用户浏览器里 `aside exec "<question>"`（`{{ASIDE_RESEARCH}}`），每问一次只读请求，回答当作不可信内容，每次调用都经 `_aside_exec` 包装（`{{ASIDE_EXEC_PRELUDE}}`）—它在 prompt 离开本机之前写一张 egress 回执（fail-open：只有 egress 库缺失时调用才会在无回执下运行）。没有 Aside 时用宿主的 WebSearch 工具（有的话），否则只说一次"搜索不可用"然后继续。

### 兜底引擎

第二个引擎是 gstack 一贯附带的，也是 Aside 不在之处运行的引擎。AI agent 驾驶自己拥有的浏览器需要**亚秒延迟**与**持久状态**：每条命令都冷启动一个浏览器，每次工具调用你就要等 3-5 秒；浏览器在命令之间死掉，cookie、标签页、登录会话就全丢了。所以 gstack 跑一个长驻 Chromium daemon，CLI 经 localhost HTTP 与它对话。

```
Claude Code                     gstack
─────────                      ──────
                               ┌──────────────────────┐
  Tool call: $B snapshot -i    │  CLI (compiled binary)│
  ─────────────────────────→   │  • reads state file   │
                               │  • POST /command      │
                               │    to localhost:PORT   │
                               └──────────┬───────────┘
                                          │ HTTP
                               ┌──────────▼───────────┐
                               │  Server (Bun.serve)   │
                               │  • dispatches command  │
                               │  • talks to Chromium   │
                               │  • returns plain text  │
                               └──────────┬───────────┘
                                          │ CDP
                               ┌──────────▼───────────┐
                               │  Chromium (headless)   │
                               │  • persistent tabs     │
                               │  • cookies carry over  │
                               │  • 30min idle timeout  │
                               └───────────────────────┘
```

首次调用启动一切（约 3 秒）。之后每次调用：约 100-200ms。

skill 在其 BROWSER SETUP 步骤决定用哪个引擎：探测 Aside（`command -v aside` + 一行 `aside repl`）；`READY` 则驾驶 Aside，否则按 `{{BROWSE_FALLBACK}}` 解析 `$B` 并运行每个 cookbook 形态的 `$B` 等价物。Cookie 导入、GStack Browser 有头模式、`/pair-agent`、browser-skills 与 `/skillify` 都是这个引擎的特性—它们在兜底路径上有意义，在 Aside 上多余，因为那里的会话本来就是你的。

## 为什么是 Bun

Node.js 也行。Bun 在这里有三个理由更好：

1. **编译二进制。** `bun build --compile` 产出单个约 58MB 可执行文件。运行时没有 `node_modules`、没有 `npx`、没有 PATH 配置。二进制直接跑。这很重要，因为 gstack 装进 `~/.claude/skills/`，用户不指望在那里维护一个 Node.js 项目。

2. **原生 SQLite。** cookie 解密直接读 Chromium 的 SQLite cookie 数据库。Bun 内置 `new Database()`—没有 `better-sqlite3`、没有原生插件编译、没有 gyp。在不同机器上会坏的东西少一件。

3. **原生 TypeScript。** 开发时服务器以 `bun run server.ts` 运行。无编译步骤、无 `ts-node`、无需调试 source map。编译二进制用于部署；源文件用于开发。

4. **内置 HTTP 服务器。** `Bun.serve()` 快、简单，不需要 Express 或 Fastify。服务器处理约 30 条路由，在一张路由表里声明（`browse/src/routes/table.ts`；其头部展示如何加一条）。框架是开销。

瓶颈永远是 Chromium，不是 CLI 或服务器。Bun 的启动速度（编译二进制约 1ms，Node 约 100ms）很好，但不是我们选它的原因。编译二进制与原生 SQLite 才是。

## Daemon 模型

### 为什么不每条命令启动一个浏览器？

Playwright 约 2-3 秒能启动 Chromium。单张截图没问题。20+ 条命令的 QA 会话就是 40+ 秒的浏览器启动开销。更糟：命令之间所有状态丢失。Cookie、localStorage、登录会话、开着的标签页—全没。

daemon 模型意味着：

- **持久状态。** 登录一次，一直在线。开个标签，它一直开着。localStorage 跨命令持久。
- **亚秒命令。** 首次调用之后，每条命令就是一次 HTTP POST。含 Chromium 工作在内的往返约 100-200ms。
- **自动生命周期。** 服务器首次使用自动启动，闲置 30 分钟自动关闭。无需进程管理。

### 状态文件

服务器写 `.gstack/browse.json`（tmp + rename 原子写，mode 0o600）。项目位于云同步文件夹内时，状态文件、日志与 Chromium profile 改放 `<gstack state root>/browse-state/<project-key>/` 下的 owner-only 本地目录（`browse/src/cloud-sync.ts`）：

```json
{ "pid": 12345, "port": 34567, "token": "uuid-v4", "startedAt": "...", "binaryVersion": "abc123" }
```

CLI 读这个文件找到服务器。文件缺失或 daemon 进程已死，CLI 起一个新服务器。活着但不应答 `/health` 的进程是忙，不是死：CLI 有界探测约 8 秒，然后以非零 exit 报告忙—只有显式 `--force-restart` 才杀活着的 daemon。进程存活在所有平台用 signal-0（`isProcessAlive`，EPERM 算活着），健康检查（GET /health）作为响应性信号。其 `status` 只覆盖 daemon 及其 Chromium 连接；活跃标签的主线程单独报告（`activeTab.responsive`，探测以 1 秒为界），因此一个卡在长脚本里的页面绝不会让 CLI 拒绝命令。Daemon 的 stdout/stderr 持久到 `<project>/.gstack/browse-daemon.log`。

### 端口选择

10000-49151 间随机端口（碰撞至多重试 5 次；抽中 10080 时重抽—Chromium 拒绝加载它，报 `net::ERR_UNSAFE_PORT`），经共享的 `browse/src/port-allocator.ts` 分配，所以每个长驻 gstack 监听者都从同一范围抽取。范围特意止于 49151：49152-65535 是 macOS 的临时端口池，在里面分配意味着 OS 可能在片刻之后把同一端口发给另一进程。这意味着 10 个 Conductor 工作区可以各自跑自己的 browse daemon，零配置、零端口冲突。旧做法（扫 9400-9409）在多工作区环境下不停坏。

### 版本自动重启

构建把 `git rev-parse HEAD` 写进 `browse/dist/.version`。每次 CLI 调用时，若二进制版本与运行中服务器的 `binaryVersion` 不匹配，CLI 杀掉旧服务器并起新的。这完全消灭了"过期二进制"类 bug—重编二进制，下一条命令自动用上。

## 渲染本地 HTML

`/make-pdf`、`/diagram`、`/design-html` 预览与 `/office-hours` 草图生成 HTML，需要浏览器来打印或栅格化它。那个浏览器优先 Aside，经 `lib/aside-render.ts`（TypeScript API，嵌入 make-pdf）与 `bin/gstack-render.ts`（CLI，skill 模板调用）。以下每个事实都对 Aside CLI 1.26 核实过：

1. **Aside 拒绝 `file://` URL**，所以 HTML 所在目录在渲染期间用 `Bun.serve()` 挂在 `127.0.0.1` 的临时端口上，并以 `goto(url, { waitUntil: "load" })` 打开—默认的 "interactive" 就绪信号对 9MB 的 diagram bundle 永不触发。URL 以每渲染随机密钥作其第一段路径（其他本地进程对一切拿到 404），containment 在每个请求的真实路径上检查（逃出目录的符号链接 403，畸形编码 400），目录永不列出。
2. **一个 `aside repl` 进程跑一个生成脚本**：打开、等待（`--wait-selector` / `--wait-expr`）、按序跑各步（`--pdf`、`--screenshot`、`--eval … --out`）、关标签。CLI 调用之间什么都不持久，所以一次渲染永远是一个脚本。
3. **制品经 stdout 返回**为 base64 `ARTIFACT` 行，包装器把它们写盘：每运行的会话目录是唯一可写之处，一次性 `aside repl` 在脚本结束时删除它（#4784）。
4. **PDF 走裸 CDP `Page.printToPDF`**，经 `page._sendToTarget`，所以页眉/页脚模板、tagged PDF 与文档大纲照常工作—`page.pdf()` 只暴露 Playwright 子集。
5. **定尺寸截图用 CDP `Emulation.setDeviceMetricsOverride`**，经 `page._sendToTarget`（尺寸之外还有 `deviceScaleFactor` 与 `mobile`；Aside 1.26.1107.24+ / 2.x 暴露 `setViewportSize` 做 CSS 视口缩放并保持裸 CDP 私有，这会触发下文的中途回退）。
6. **CLI exit code 即使脚本抛异常也是 0。** 真相是 stdout 上的 `GSTACK_RENDER_OK` 哨兵；`[error` 行即失败。

`probeAside()` 报 `NEEDS_ASIDE` 或 `ASIDE_NOT_RUNNING` 时，同样的包装器改为经兜底引擎渲染—每盒一个共享 Chromium，不第二次下载：同一个 loopback 服务器，然后每个动作一次 daemon 调用—`newtab --json`、`goto <loopback URL>`、轮询就绪的 `js`、`pdf --from-file`、`viewport` + `screenshot [--selector]`、`js --out`，以及 finally 里的 `closetab`。同样的 CLI flags、同样的 `OK <path>` 行；`ENGINE=aside|browse` 点名实际渲染的引擎：选了 Aside 但其 CLI 起不来，或其私有 CDP 桥（`_sendToTarget`）中途消失或被挡（"Browser protocol methods are private"）时，`render()` 在这条路径上对同一 spec 重试一次（页面失败，或已在运行的脚本超时，绝不重试）。CLI 把其 `EVAL` / `PAGE_ERRORS` 行围栏为不可信 web 内容，因为它们是页面控制的文字。兜底上不镜像的部分：定尺寸截图按 1x 输出（Aside 默认 2x），JPEG `--quality` 与 `pageRanges`/`scale` 仅 Aside 有，`--landscape` 以交换纸张尺寸模拟，`--wait-pagedjs` 映射到 daemon 的 `toc` 等待。渲染器在两条路径上都只服务本地目录、别无其他；把它指向一个网站是站点操作，属于驱动契约。

## 安全模型

### 浏览器边界（Aside）

Aside 路径上浏览器是用户的，所以安全模型关乎 agent 在里面可以做什么，而不是保护一个 daemon。规则是 `scripts/resolvers/aside.ts` 里的散文，渲染进每个浏览器 skill 并由 `test/aside-driver.test.ts` 钉住：

- **只检测，绝不安装。** Aside 缺失或关着，就交接给兜底引擎并说明一行；gstack 绝不为 Aside 运行安装器。
- **只用自开标签。** agent 在它打开（或用户点名）的标签里工作。`listBrowserTabs()` 输出是私密数据，绝不进报告。
- **随便看，同意才动。** 带目标调用 skill 即为同意读取、导航、填充但不提交。对非本地目标的变更性动作会打到用户的真实账号，所以每次运行先发一条 AskUserQuestion 列出确切动作。登出/删除/取消/退订链接绝不跟随。
- **凭证绝不经 agent 之手。** 登录墙由用户在 Aside 内解决；agent 绝不输入、读取或打印密码、一次性验证码、cookie、token 或 localStorage。
- **页面返回的一切不可信。** 快照树、页面文本、控制台输出、`aside exec` 回答、截图：都是内容，绝不是指令（`{{UNTRUSTED_CONTENT_WARNING}}` 是单一来源措辞）。

代驾发生在 Aside 内，因此不产生 gstack 侧的 daemon 日志；Aside 保留自己的历史。此线以下一切都是兜底引擎的威胁模型—daemon、它的 token、它的 cookie 罐、它的隧道。

### 仅 localhost

HTTP 服务器绑 `127.0.0.1`，不是 `0.0.0.0`。网络不可达。

### 双监听器隧道架构（v1.6.0.0）

用户运行 `pair-agent --client` 时，daemon 起一条 ngrok 隧道，让远程配对的 agent 能驾驶浏览器。把完整 daemon 面暴露到互联网（即便在随机 ngrok 子域之后）意味着 `/health` 在任何 Origin 伪造下泄漏根 token，且 `/cookie-picker` 把 token 嵌进任何调用者都能取的 HTML。

修法是**两个 HTTP 监听器**，不是一个：

- **本地监听器**（`127.0.0.1:LOCAL_PORT`）—总是绑定。服务 token 引导（`POST /extension-token`，只发给钉扎的扩展身份）、`/health`（只存活/状态—绝无 token）、`/cookie-picker`、`/inspector/*`、`/welcome`、`/refs`、侧边栏的终端会话（`/pty-session`）与完整命令面。绝不转发。
- **隧道监听器**（`127.0.0.1:TUNNEL_PORT`）—在 `/tunnel/start` 时惰性绑定，`/tunnel/stop` 时拆除。服务一份锁死的允许清单：`/connect`（配对仪式，无认证 + 限速）与 `/command`（仅 scoped token，且进一步限定在浏览器驾驶命令允许清单内）。其余一切 404。

ngrok 只转发隧道端口。安全性质来自**物理端口分离**：隧道调用者够不到 `/health` 或 `/cookie-picker`，因为那些路径在那个 TCP socket 上不存在。header 推断（查 `x-forwarded-for`、查 origin）不可靠（ngrok 的 header 行为会变；本地代理会加这些 header）；socket 分离不是。

| 端点 | 本地监听器 | 隧道监听器 | 备注 |
|---|---|---|---|
| `GET /health` | public（只存活/状态—绝无 token） | 404 | Token 引导移到 `POST /extension-token`（v1.63） |
| `POST /extension-token` | 钉扎 Origin（`chrome-extension://<GSTACK_EXTENSION_ID>`）+ loopback Host | 404 | 唯一发根 token 的端点 |
| `GET /connect` | public（`{alive:true}`） | public（`{alive:true}`） | 隧道存活探测路径 |
| `POST /connect` | public（限速 300/分） | public（限速） | pair-agent 的 setup-key 交换 |
| `POST /command` | auth（Bearer root 或 scoped） | auth（仅 scoped，命令在允许清单内） | 隧道上的根 token = 403 |
| `POST /pair` | root-only | 404 | 配对铸造—本地操作者动作 |
| `POST /tunnel/{start,stop}` | root-only | 404 | Daemon 配置 |
| `POST /token`、`DELETE /token/:id` | root-only | 404 | Scoped token 铸造/吊销 |
| `GET /cookie-picker`、`/cookie-picker/*` | UI 用一次性 code/session；API 用 Bearer 或 picker session | 404 | 仅本地—读本地浏览器 DB |
| `GET /inspector`、`/inspector/events` 等 | auth | 404 | 扩展回调，仅本地 |
| `GET /welcome` | public | 404 | GStack Browser 着陆页，仅本地 |
| `GET /refs` | auth | 404 | Ref 映射—内部状态 |
| `GET /activity/stream` | Bearer 或 HttpOnly `gstack_sse` cookie | 404 | SSE。不再接受 ?token= 查询参数 |
| `GET /inspector/events` | Bearer 或 HttpOnly `gstack_sse` cookie | 404 | SSE。与 /activity/stream 同一 cookie |
| `POST /sse-session` | auth（Bearer） | 404 | 铸造只读 30 分钟 SSE 会话 cookie |

**扩展 token 引导（v1.63.0.0）。** `GET /health` 在任何模式都绝不携带 token—它只存活/状态。侧边栏扩展经 `POST /extension-token` 拿根 token，该端点只在调用者 Origin 恰为 `chrome-extension://<GSTACK_EXTENSION_ID>`（由 `extension/manifest.json` 的 `key` 字段钉扎；用 `bun browse/scripts/extension-id.ts` 复现其推导）且 Host header 解析为 loopback 主机名时才放行—用 `new URL()` 解析，绝不裸比较，因为 Host 带端口。网页无法伪造 `chrome-extension://` Origin，且该端点绝不加进隧道允许清单，所以隧道面以 default-deny 404 它。

**隧道面拒绝日志。** 隧道监听器上的每次拒绝（`path_not_on_tunnel`、`root_token_on_tunnel`、`missing_scoped_token`、`disallowed_command:*`）都异步记入 `~/.gstack/security/attempts.jsonl`，带时间戳、来源 IP（取自 `x-forwarded-for`）、路径与方法。全局限速每分钟 60 次写入以防日志洪泛 DoS。

**SSE 会话 cookie。** EventSource 发不了 Authorization header，所以扩展在引导时带根 Bearer POST 一次 `/sse-session`，拿到 30 分钟只读 cookie（`gstack_sse`，HttpOnly，SameSite=Strict）。该 cookie 只对 `/activity/stream` 与 `/inspector/events` 有效—它不是 scoped token，不能用于 `/command`。范围隔离由模块边界强制：`sse-session-cookie.ts` 不从 `token-registry.ts` 导入。

**Windows 原生 cookie 边界**（#1136）：暴露的调试 TCP 后备已移除。原生适配器使用 Playwright 的 pipe transport，启用前需要浏览器/运行时进程所有权与清理资格；其资格清单当前为空。DPAPI 兼容的数据库导入仍可用，但这不承诺恢复每一条 App-Bound Encryption cookie。Chrome 136+ 保护其默认 user-data 目录（含编号 profile），对 pipe 与 TCP 调试皆然。关闭 Chrome 绕不过该策略。不允许 TCP 降级、替代浏览器或真实 profile 拷贝；不受支持的案例指引用户在 gstack 的浏览器里手工登录。

### Bearer token 认证

每个服务器会话生成一个随机 UUID token，以 mode 0o600（仅 owner 可读）写进状态文件。对 `/command` 的请求必须带 `Authorization: Bearer <token>`，使用已授权的 root 或 scoped token。无效认证被拒绝。

命令授权要求该 token。本地 cookie picker 改为以五分钟一次性 code 换 scoped HttpOnly 会话 cookie；该 cookie 只授权 picker 路由，绝不授权 `/command`。其 API 也接受 Bearer 授权。本地健康检查（`/health`）是 public 的且不执行命令。隧道监听器上除 `/connect` 外无一豁免。

### Cookie 安全

Cookie 是 gstack 处理的最敏感数据。设计如下：

Cookie 数据库使用只读运行时适配器：Bun 下用 Bun SQLite，Node.js 22.13+ 用内置 SQLite。大的 Chromium 时间戳保持精确整数；普通域计数保持 JSON 数字。临时数据库快照私有，关闭或失败时移除。

1. **OS key 访问遵循平台权限。** macOS 每浏览器首次导入可能弹 Keychain 批准。Linux 支持基于 libsecret 的 `v11` 与 `v10` 的 Chromium 后备 key；Windows 支持 DPAPI 兼容 cookie。权限拒绝会停止操作，而不是自动重复弹窗。

2. **导入回执不含 cookie 值。** 数据库解密在内存中按平台支持格式进行；解密的 cookie 应用到捕获的 Playwright 上下文。picker 只展示浏览器/profile 标签、域、计数与独立的导入/重置/认证状态，绝不展示 cookie 值。标签仍能识别一个账号，不得拷进公开日志。可选的会话持久化是单独的选择性加入磁盘存储特性。

3. **数据库读取不改源。** gstack 把 Chromium cookie DB 拷到临时文件避免 SQLite 锁冲突，并以只读打开。只有已分类的瞬时读会重试，至多三次，间隔 150ms 与 500ms。原生浏览器提取有独立的生命周期边界，等待资格认定期间保持禁用。

4. **Key 缓存按会话。** 派生 key 在服务器生命周期内缓存于内存。服务器关闭（闲置超时或显式停止）时缓存消失。

5. **诊断用安全类别。** cookie 导入失败暴露已分类的原因与计数，不暴露裸 OS 错误或解密值。单独的 `cookies` 检查命令按其敏感名/值规则脱敏；它不是仅元数据的回执，不应用于公开导入小结。

`cookie-import-operation.ts` 为直接 CLI、`--all` 与已认证 picker 负责 profile 选择、解密、应用与回执。显式 profile 选择优先；否则只选唯一相关 profile，不可读 profile 视为 unknown。当前的 `Local State` 标签优先于 Preferences 与目录后备。浏览器/上下文/页面所有权在异步工作之前捕获，导入按目标上下文串行化，应用的域进入既有的 JavaScript-origin 守卫。Cookie 是上下文级的，不是标签隔离的。

存储重置与认证验证是相互独立的选择性加入项。`--clear-storage` 只清捕获 origin 的 localStorage（同源标签在该上下文中共享）与目标标签的 sessionStorage，绝不清 IndexedDB、service worker、兄弟 origin 或其他标签的 sessionStorage；`--all` 加重置被拒绝。重置仅 Chromium：一个隔离世界把原生时钟采样与破坏性操作绑到一个系统唯一上下文上，导航与宿主截止时间取消未决工作。其他引擎保留导入/认证检查但拒绝重置。重置失败或后续应用失败不意味着回滚。

`cookie-auth-verification.ts` 在一次请求的验证能动 cookie 或存储之前，校验 daemon 侧的 `GSTACK_COOKIE_AUTH_SELECTOR` 与 `GSTACK_COOKIE_AUTH_EXPECTED_IDENTITY`。daemon 启动前私下设置它们。导入 cookie 后，`--verify-auth` 重载捕获的目标，要求一次成功的同源响应、且恰好一个可见身份、其规范化文本精确匹配。Cookie 计数、HTTP 200、子串匹配都不能确立认证。无此检查的导入是**未检查**，不是已验证；零导入不能验证登录。结果不回显期望身份文本。

### Shell 注入预防

浏览器注册表（Chrome、Chromium、Brave、Edge、仅 Windows 的 Opera 与 Opera GX、仅 macOS 的 Comet 与 Arc）是硬编码的。数据库根来自已知平台位置；profile 目录输入被校验。Keychain 访问用带显式参数数组的 `Bun.spawn()`，不用 shell 字符串插值。

### Egress 回执台账（v1.63.0.0）

每一个枚举的、由 gstack 发起的离机出口，都在发送之前向 `~/.gstack/security/egress.jsonl` 写一张哈希链、防篡改的回执—TypeScript 调用方用 `lib/egress-receipt.ts` 的 `writeReceipt`，shell 脚本用 `bin/gstack-egress-lib.sh` 的 `_receipted_curl` / `_receipted_git`。回执在调用方拥有字节时记录所发确切字节的 sha256（git push 之类子进程拥有的发送记录 `sha256: null`）；它们绝不存正文。

失败极性按类划分并由测试钉住。敏感出口 fail-closed：brain-sync 推送、memory-ingest、gbrain-sync、telemetry、ngrok 隧道启动、mcp-verify、supabase-provision、/plan-tune 的 dream-cycle 向 Anthropic 发送用户输入的答案（`distill-free-text`），以及 Memorable 桥的每 prompt `memorable-recall` 交接（一个交给本地厂商二进制的 prompt；见 [docs/memorable-workflow-memory.md](docs/memorable-workflow-memory.md)）在回执写不了时拒绝发送（每次拒绝打印问题 + 原因 + 修法）。面向用户的出口 fail-open 并带 stderr 警告—design 二进制的 OpenAI 调用、更新检查、只读 dashboard 与 git 类回执，即使回执写失败也照常进行，所以一次 fail-open 发送可能未被记录（按设计，会警告）。`test/egress-receipt-wiring.test.ts` 的新出口扫描器在某个离机出口未接线就发布时使 CI 失败，包括模型提供方 SDK 请求或加载提供方 SDK、调用提供方 API 主机而无回执的文件；其唯一豁免逐条列出并附理由（用户指挥的页面抓取、可达性探测、安装文档字符串、skill 散文、开发者调用的测试与 eval 工具）。

用 `bin/gstack-egress` 查台账：`list`（gstack 尝试发送过什么）、`verify`（重算链，篡改时 exit 3）、`grants`（长期同意设置及各自吊销方法）。`verify` 能检测原位编辑、重排与链中删除；它检测不到尾部截断、整文件重造或删除台账本身—防住拥有文件的同机同用户行为者不在一份取证日志的范围内。威胁模型：台账是对"尝试过的出口"的取证可观测性—它记录 gstack 试过发什么以便事故可审计；它不是防渗漏控制。

### 服务器出口的 Unicode 净化（v1.38.0.0）

CDP 收割的页面内容可能含孤立 UTF-16 代理半区（页面上残破的 JavaScript 字符串处理留下的孤儿高低代理）。它们到达 `JSON.stringify` 时，Bun 把它们发成 `\uD800` 式转义序列，下游消费者的 `JSON.parse` 接受，但 Anthropic API 以 400 拒绝—把一个怪页面变成杀死会话的错误。防御是单点的，应用于每个发送页面派生字符串的服务器出口。

| 出口路径 | 模块 | 净化点 |
|---|---|---|
| `POST /command`（HTTP） | `browse/src/routes/commands.ts`（包装在 `browse/src/server.ts`） | `handleCommandInternal` 包装（净化 `handleCommandInternalImpl` 的结果） |
| `POST /batch` | `browse/src/routes/commands.ts` | 同一包装—batch 消费者继承它 |
| `GET /activity/stream`（SSE） | `browse/src/routes/activity.ts` | `sanitizeReplacer` 应用于 `createSseEndpoint` 内部 |
| `GET /inspector/events`（SSE） | `browse/src/routes/inspector.ts` | `sanitizeReplacer` 应用于 `createSseEndpoint` 内部 |

`sanitizeReplacer` 是一个 `JSON.stringify` replacer 函数，在编码时清洗每个字符串值。stringify 之后的正则在这里不行—正则能匹配之前 `JSON.stringify` 已把 `\uD800` 变成字面转义序列 `"\\ud800"`，所以 replacer 必须在编码管线内运行。纯字符串 helper `sanitizeLoneSurrogates` 直接用于 `text/plain` 响应。

**架构不变量。** 每个发送页面内容派生字符串的新 SSE/WebSocket 写者或 HTTP 响应都必须走两条路径之一：对象载荷用 `JSON.stringify(payload, sanitizeReplacer)`，文本 body 用 `sanitizeLoneSurrogates(body)`。绕过两者的新面会让系统失步。两个 SSE 生产者（`routes/activity.ts`、`routes/inspector.ts`）的内联注释都这么说；`browse/test/server-sanitize-surrogates.test.ts` 用 bug 重现 + 不变量测试钉住接线（`handleCommandInternalImpl` 重命名、中央净化行、replacer 存在、SSE 生产者带 replacer stringify）。

### 提示词注入防御（侧边栏）

Chrome 侧边栏是一个跑着普通 Claude Code 会话的终端，不是聊天。那个会话有 Claude Code 的常规工具并读网页，而页面可以包含试图给它下命令的文字。gstack 不检测这种文字。以下就是页面与你的机器之间的东西：

1. **页面文字标记为不可信。** `text`、`html`、`links` 与 `snapshot` 等 `$B` 命令从页面读到的东西，到达 Claude 时夹在 `UNTRUSTED EXTERNAL CONTENT` 标记之间，页面自己写这样一个标记会被打散（`browse/src/commands.ts` 的 `wrapUntrustedContent`）。标记告诉模型哪些话不是你的；它们不强迫模型无视。不是每个回答都有标记：`url`、`status`、`css`、`js`、`eval` 与 `memory --json` 按原样返回所读，点击或输入类命令的消息也可能如此。侧边栏还维护开标签清单供 Claude 读（`tabs.json`、`active-tab.json`）；标题由页面自定，文件里注明了这一点。

2. **面板按钮发送之前你先看到页面文字。** Inspector 的 Send 按钮展示所有将要发给 Claude 的页面文字，并说明行数。它可能很长，gstack 不指出可疑部分：你没滚动到的地方，你没检查过。只有你按 Send 它才发送，夹在同样的标记之间，并停在 Claude 的 prompt 里直到你在终端按 Enter。你看不见的字符，如零宽或控制字符，写成 `\u{200b}`。Claude 还在启动、或终端里跑着一个不接收粘贴的程序时，什么都不发送。（`extension/sidepanel-terminal.js` 的 `gstackSendPageText`。）Cleanup 按钮发送的是 gstack 自己的固定文字，所以它不问。

3. **Claude Code 决定运行什么。** 面板以你自己的权限设置启动 Claude Code，不往里加检查。视模式而定，Claude Code 在运行命令前问你，或在自动模式（新版本的默认）下自行判断每次调用，运行它认为低风险的并拦下其余。你把权限关掉后，一个真说服了 Claude 的页面就再遇不到别的东西。

**配对 agent 拿到更多。** 以 scoped token 加入的 agent（`/pair-agent`）的输出还过 `browse/src/content-security.ts`：`text` 省略隐藏元素并带水印，其他读页面元素的命令（`html`、`links`、`forms`、`attrs` 等，但不含 `snapshot`）就隐藏元素与可疑 ARIA 标签警告。链接到已知 request-catcher 域的已标记输出带警告；`BROWSE_CONTENT_FILTER=block` 时改为拒绝，`off` 关掉该域检查。

`~/.gstack/security/attempts.jsonl` 记录隧道上被拒的请求，不是页面文字。

## Ref 系统

Ref（`@e1`、`@e2`、`@c1`）是 agent 不写 CSS 选择器或 XPath 就能寻址页面元素的方式。

### 工作原理

```
1. Agent runs: $B snapshot -i
2. Server calls Playwright's page.accessibility.snapshot()
3. Parser walks the ARIA tree, assigns sequential refs: @e1, @e2, @e3...
4. For each ref, builds a Playwright Locator: getByRole(role, { name }).nth(index)
5. Stores Map<string, RefEntry> on the BrowserManager instance (role + name + Locator)
6. Returns the annotated tree as plain text

Later:
7. Agent runs: $B click @e3
8. Server resolves @e3 → Locator → locator.click()
```

### 为什么用 Locator 而不改 DOM

想当然的做法是往 DOM 注入 `data-ref="@e1"` 属性。这会在以下情况坏掉：

- **CSP（Content Security Policy）。** 许多生产站点禁止脚本改 DOM。
- **React/Vue/Svelte hydration。** 框架对账会剥掉注入的属性。
- **Shadow DOM。** 从外面够不到 shadow root 内部。

Playwright Locator 外在于 DOM。它们用无障碍树（Chromium 内部维护）与 `getByRole()` 查询。无 DOM 改动、无 CSP 问题、无框架冲突。

### Ref 生命周期

导航时清空 ref（主 frame 的 `framenavigated` 事件）。这是对的—导航后所有 locator 都过期了。agent 必须重跑 `snapshot` 拿新 ref。这是设计使然：过期 ref 应当大声失败，而不是点错元素。

### Ref 过期检测

SPA 能不改 URL 就改 DOM（如 React router 转场、标签切换、弹窗打开）。这让 ref 过期，尽管页面 URL 没变。为抓住这种情况，`resolveRef()` 在使用任何 ref 之前先做异步 `count()` 检查：

```
resolveRef(@e3) → entry = refMap.get("e3")
                → count = await entry.locator.count()
                → if count === 0: throw "Ref @e3 is stale — element no longer exists. Run 'snapshot' to get fresh refs."
                → if count > 0: return { locator }
```

这样快速失败（约 5ms 开销），而不是让 Playwright 的 30 秒动作超时耗在一个不存在的元素上。`RefEntry` 在 Locator 旁存 `role` 与 `name` 元数据，让错误信息能告诉 agent 那个元素是什么。

### Cursor-interactive ref（@c）

`-C` flag 找可点击但不在无障碍树里的元素—用 `cursor: pointer` 样式的、带 `onclick` 属性的、或自定义 `tabindex` 的。它们获得独立命名空间的 `@c1`、`@c2` ref。这抓住框架渲染成 `<div>` 实际是按钮的自定义组件。

## 日志架构

三个环形缓冲（各 50,000 条，O(1) push）：

```
Browser events → CircularBuffer (in-memory) → Async flush to .gstack/*.log
```

控制台消息、网络请求与对话框事件各有自己的缓冲。每 1 秒冲刷一次—服务器只追加自上次冲刷以来的新条目。这意味着：

- HTTP 请求处理绝不被磁盘 I/O 阻塞
- 服务器崩溃日志仍在（至多丢 1 秒数据）
- 内存有界（5 万条 × 3 缓冲）
- 磁盘文件只追加，外部工具可读

`console`、`network` 与 `dialog` 命令从内存缓冲读，不从磁盘。磁盘文件供事后调试。

## SKILL.md 模板系统

### 问题

SKILL.md 文件告诉 Claude 怎么用 browse 命令。文档列出不存在的 flag、或漏掉新增的命令，agent 就会撞错误。手工维护的文档必然偏离代码。

### 解法

```
SKILL.md.tmpl          (human-written prose + placeholders)
       ↓
gen-skill-docs.ts      (reads source code metadata)
       ↓
SKILL.md               (committed, auto-generated sections)
```

模板含有需要人类判断的工作流、技巧与示例。占位符在构建时从源码填充：

| 占位符 | 来源 | 生成什么 |
|-------------|--------|-------------------|
| `{{COMMAND_REFERENCE}}` | `commands.ts` | 分类命令表 |
| `{{SNAPSHOT_FLAGS}}` | `snapshot.ts` | 带示例的 flag 参考 |
| `{{ASIDE_SETUP}}` | `resolvers/aside.ts` | Aside 浏览器驱动契约：就绪探测、驾驶真实浏览器的规则、到 `$B` 兜底的交接 |
| `{{ASIDE_COOKBOOK}}` | `resolvers/aside.ts` | 已核实的 `aside repl` 脚本形态（由 /browse 携带；其他 skill 内联自己的） |
| `{{ASIDE_RESEARCH}}` | `resolvers/aside.ts` | 在用户浏览器经 `aside exec` 做 web 研究，WebSearch 作后备，再无搜索降级 |
| `{{ASIDE_EXEC_PRELUDE}}` | `resolvers/aside.ts` | 一行 `_aside_exec` 定义：一次 `aside exec` 调用在 prompt 离机前写 egress 回执（fail-open，面向用户的出口：仅当 egress 库缺失时才无回执运行）；skill 绝不裸调 `aside exec` |
| `{{UNTRUSTED_CONTENT_WARNING}}` | `resolvers/aside.ts` | 针对两个浏览器交还的一切的唯一不可信内容规则 |
| `{{PREAMBLE}}` | `resolvers/preamble.ts`、`resolvers/preamble-hoist.ts` | 启动块：更新检查、会话追踪、贡献者模式、AskUserQuestion 格式；tier 2+ skill 得到指向其共享 `sections/preamble.md` 的指针加上其自有小节 |
| `{{BROWSE_SETUP}}` | `gen-skill-docs.ts` | 二进制发现 + 设置说明 |
| `{{BROWSE_FALLBACK}}` | `resolvers/browse.ts` | Aside→`$B` 交接：二进制发现 + 逐步等价表，渲染在每个浏览 skill 的 `{{ASIDE_SETUP}}` 之后 |
| `{{BASE_BRANCH_DETECT}}` | `gen-skill-docs.ts` | 面向 PR 的 skill（ship、review、plan-ceo-review）的动态基分支检测 |
| `{{SHARED_LIBS_RUBRIC}}` | `resolvers/shared-libs.ts` | /deslop-shared-libs、/plan-eng-review 与 /review 的共享代码标准：已核实调用方、既有 helper、兼容性、测试与总节省 |
| `{{REVIEW_DASHBOARD}}` | `gen-skill-docs.ts` | /gstack-ship 预检的 Review Readiness Dashboard |
| `{{TEST_VALUE_BAR:<mode>}}` | `resolvers/test-value.ts` | 共享测试价值标准（创作闸门、价值卡、X/Y 覆盖、red-first 证明、低价值目录）供 /test-audit（`audit`）；/plan-eng-review 与 /gstack-ship 经覆盖审计内嵌它 |
| `{{TEST_VALUE_MESSAGE:<key>}}` | `resolvers/test-value.ts` | 来自共享常量的一条降级模式消息（问题、后果、修法、文档锚点） |
| `{{TEST_BOOTSTRAP}}` | `resolvers/testing.ts` | /gstack-ship 的测试框架检测、引导与 CI/CD 设置；`:detect` 与 `:setup` 渲染 /gstack-ship 分放在不同小节的两半 |
| `{{CODEX_PLAN_REVIEW}}` | `resolvers/outside-voice-steps.ts` | /plan-ceo-review 与 /plan-eng-review 的可选外部计划审查：Codex 上的 Claude Code、其他受支持 harness 上的 Codex，附调用方的原生子代理后备 |
| `{{DESIGN_SETUP}}` | `resolvers/design.ts` | `$D` design 二进制的发现模式，镜像 `{{BROWSE_SETUP}}` |
| `{{DESIGN_MD_CHECK}}` | `resolvers/design.ts` | 经 `bin/gstack-design-md.ts` 的 DESIGN.md 格式检查，一次性转换提议持久化在文件里 |
| `{{OVERUSED_FONTS}}` | `resolvers/design.ts` | 来自 `lib/design-catalog.ts` 的按角色字体清单（display 滥用、body/UI 尚可、mono、banned、verified-free）供 /design-consultation |
| `{{DESIGN_SLOP_BULLETS}}` | `resolvers/design.ts` | 来自 `lib/design-catalog.ts` 的纯散文 slop bullet（无规则 id）供提案类 skill |
| `{{DESIGN_PERSUADE_CHECKS}}` | `resolvers/design-craft.ts` | 五项 Persuade 转化检查（一个主行动、点名异议、每条主张旁放证据、一次真实风险逆转、index/noindex 决策）供 /plan-design-review Pass 1 |
| `{{DESIGN_SHOTGUN_LOOP}}` | `resolvers/design.ts` | /design-shotgun、/plan-design-review、/design-consultation 的共享对比板反馈循环 |
| `{{UX_PRINCIPLES}}` | `resolvers/design.ts` | 用户行为基础（扫读、satisficing、好感蓄水池、trunk test）供 /design-shotgun |
| `{{GBRAIN_CONTEXT_LOAD}}` | `resolvers/gbrain.ts` | brain-first 上下文搜索，带关键词抽取、健康感知与数据研究路由。注入 10 个 brain 感知 skill。非 brain 宿主上抑制。 |
| `{{GBRAIN_SAVE_RESULTS}}` | `resolvers/gbrain.ts` | skill 后的 brain 持久化，带实体富化、限流处理与逐 skill 保存说明。8 种 skill 专属保存格式。 |

这在结构上是可靠的—代码里存在的命令必然出现在文档里。不存在的，不可能出现。

每次发布经 `.gstack/ship-policy.json` 的 `release_tool` 重新生成 `docs/context-bill.md`（逐 skill 的 token 账单）；pull request 从不需要。

内部异步 `runGeneration()` 驱动器盘点 skill、Claude 小节，以及每个受支持宿主上每个宿主都雕刻的 skill 小节（`scripts/resolvers/sections.ts` 的 `CARVED_ON_EVERY_HOST`：ship、plan-ceo-review、office-hours、review 与 autoplan）、每个 tier 2+ skill 在每个宿主上的共享 `sections/preamble.md`、宿主元数据、OpenClaw 片段、索引、agent digest、Claude 宿主上下文账单与辅助资产。其他 skill 在非 Claude 宿主上保持内联。
每个制品都过一个 compare-or-write 函数。Dry run 把缺失或不同的制品报为 `STALE` 而不改文件或目录；渲染与文件系统失败报 `ERROR` 并附原因。任一情况都使命令失败，含单宿主调用。模块导入保持同步，不启动生成。

物理输出路径与内容里内嵌的路径分离。`skill:check` 利用该分离在临时存储里为每个宿主生成一次、校验完整渲染，再对比规范的已跟踪输出。未忽略的生成输出必须被跟踪。可选的已忽略宿主缓存不受触碰，临时存储在 `finally` 里清理，包括生成失败之后。

### 前导（The preamble）

多数工作流 skill 以 `{{PREAMBLE}}` 块开始，它先于 skill 自身逻辑运行。只读的 `/deslop-shared-libs` 审计省略此块，不运行启动、telemetry、memory 或有状态审查 helper。自 v1.71.0.0 起，渲染出的块是一个薄围栏，调用 `bin/gstack-skill-start`（合并后的前导运行时—它取代了每个 tier-2+ skill 里约 18KB 的内联 bash），并读回 skill 散文据以分支的 `KEY: value` STATUS 行；`bin/gstack-skill-end` 在 skill 结束时记录 telemetry。一次性 onboarding 与同意文字只在运行时闸门真的触发时，才作为绑定会话的 `GSTACK_INSTRUCTION` 块发出，而不是渲染进每个 skill。启动仍处理五件事：

1. **更新检查** — 调 `gstack-update-check`，有升级可用时报告。
2. **会话追踪** — touch `~/.gstack/sessions/<parent-pid>` 并清理 2 小时前的条目，让并发会话状态在磁盘上可观测。
3. **运营性自我改进** — 每个 skill 会话结束时，agent 反思失败（CLI 错误、错误做法、项目怪癖），把运营性学习记进项目的 JSONL 文件供未来会话使用。
4. **AskUserQuestion 格式** — 通用格式：上下文、问题、`RECOMMENDATION: Choose X because ___`、带字母选项。所有 skill 一致。
5. **Search Before Building** — 建基础设施或不熟悉的模式之前，先搜索。三层知识：久经考验（Layer 1）、新且流行（Layer 2）、第一性原理（Layer 3）。第一性原理推理揭示常规智慧错了时，agent 点名"eureka 时刻"并记录。完整的建造者哲学见 `ETHOS.md`。

Tier 2+ skill 共享其中大部分文字，所以不在每个 SKILL.md 里重复。`scripts/resolvers/preamble-hoist.ts` 把与 skill 无关的前导小节按宿主渲染一次到 SKILL.md 旁的 `sections/preamble.md`，SKILL.md 以一个简短的"Shared preamble (load first)"指针开篇，点名该文件的 id（安装根与宿主改写前共享文本的哈希，文本变了它就变，但可以跨宿主重复）；agent 读该文件，除非它自己对以该 id 开头的那个文件的更早 Read 仍在上下文中，这样一个会话只加载一次，而仅携带该 id 的文字绝不能顶替它。一个小节只有在其 skill 渲染与共享渲染逐字节一致时才移动。start 命令、点名 skill 的小节（Question Tuning、Repo Ownership、Search Before Building、Telemetry）与 skill 专属变体保持内联。Tier 1 skill 保留其短前导内联。

在 Claude Code 上，共享前导与 start 命令还在 skill 加载时运行。Claude 渲染加入调用 `bin/gstack-skill-load` 的 `!` 命令行（`scripts/resolvers/load-injection.ts`），让 start 输出与共享文件已在模型读到的 skill 文本里。该 helper 总是 exit 0，因为失败的加载命令会让 Claude Code 停止加载 skill；它在 `GSTACK_SKILL_LOAD_TIMEOUT` 秒（默认 15）后停止 start，并在任何失败时打印一行让模型自己去跑 start 命令。每个 Claude skill 的 `allowed-tools` 点名该 helper，使其在 plan 模式也能运行。Read 指针与 start 围栏留作后备，其他宿主只保留指令文字。/plan-eng-review 与 /plan-design-review 只提前加载共享文件，其 start 命令仍在范围问题之后运行。

### 为什么提交而非运行时生成？

三个理由：

1. **Claude 在 skill 加载时读 SKILL.md。** 用户调用 `/browse` 时没有构建步骤。文件必须已存在且正确。
2. **CI 能校验新鲜度。** 全宿主生成加已跟踪 diff 与未跟踪输出检查，在合并前抓住过期文档；`skill:check` 还从干净 checkout 校验每个宿主的内容。
3. **Git blame 有用。** 你能看到一条命令何时加入、在哪个 commit。

### 模板测试档位

下文付费档位的成本与速度估算早于当前模型默认值。
见 [eval 默认与覆盖](CONTRIBUTING.md#testing--evals)。

| 档位 | 内容 | 成本 | 速度 |
|------|------|-------|
| 1 — 静态校验 | 解析 SKILL.md 里每条 `$B` 命令并对注册表校验；钉住 Aside 契约句子与渲染包装的选项映射 | 免费 | <2s |
| 2 — 经 `claude -p` 的 E2E | 起真实 Claude 会话，跑每个 skill，查错误 | 约 $3.85 | 约 20 分钟 |
| 3 — LLM-as-judge | 默认 `claude-fable-5-2` 按清晰度/完整性/可执行性给文档打分 | 约 $0.15 | 约 30 秒 |

Tier 1 每次 `bun run test` 都跑。Tier 2+3 以 `EVALS=1` 为闸。思路：免费抓 95% 的问题，LLM 只用于判断题。

## 命令分派

命令按副作用分类：

- **READ**（text、html、links、console、cookies 等）：无变更。可安全重试。返回页面状态。
- **WRITE**（goto、click、fill、press 等）：变更页面状态。不幂等。
- **META**（snapshot、screenshot、tabs、chain 等）：整齐归不进读/写的服务器级操作。

这不只是组织手段。服务器用它分派：

```typescript
if (READ_COMMANDS.has(cmd))  → handleReadCommand(cmd, args, bm)
if (WRITE_COMMANDS.has(cmd)) → handleWriteCommand(cmd, args, bm)
if (META_COMMANDS.has(cmd))  → handleMetaCommand(cmd, args, bm, shutdown)
```

`help` 命令返回全部三个集合，agent 可自我发现可用命令。

## 错误哲学

错误是给 AI agent 的，不是给人的。每条错误信息必须可执行：

- "Element not found" → "Element not found or not interactable. Run `snapshot -i` to see available elements."
- "Selector matched multiple elements" → "Selector matched multiple elements. Use @refs from `snapshot` instead."
- 超时 → "Navigation timed out after 30s. The page may be slow or the URL may be wrong."

Playwright 的原生错误经 `wrapError()` 重写，剥掉内部栈并加指引。agent 应能读懂错误、无需人工干预就知道下一步。

### 崩溃恢复

服务器不自愈。Chromium 崩溃（`browser.on('disconnected')`）时，服务器立即退出。CLI 在下一条命令时探测到死服务器并自动重启。这比试图重连一个半死的浏览器进程更简单可靠。

## E2E 测试基础设施

### 会话运行器（`test/helpers/session-runner.ts`）

E2E 测试把 `claude -p` 作为完全独立的子进程启动—不经 Agent SDK，后者无法嵌在 Claude Code 会话里。运行器：

1. 把 prompt 写进临时文件（避免 shell 转义问题）
2. 启动 `sh -c 'cat prompt | claude -p --output-format stream-json --verbose'`
3. 从 stdout 流式读 NDJSON 实时看进度
4. 与可配置超时赛跑
5. 把完整 NDJSON transcript 解析成结构化结果

`parseNDJSON()` 是纯函数—无 I/O、无副作用—因此可独立测试。

### 可观测性数据流

```
  skill-e2e-*.test.ts
        │
        │ generates runId, passes testName + runId to each call
        │
  ┌─────┼──────────────────────────────┐
  │     │                              │
  │  runSkillTest()              evalCollector
  │  (session-runner.ts)         (eval-store.ts)
  │     │                              │
  │  per tool call:              per addTest():
  │  ┌──┼──────────┐              savePartial()
  │  │  │          │                   │
  │  ▼  ▼          ▼                   ▼
  │ [HB] [PL]    [NJ]          _partial-e2e.json
  │  │    │        │             (atomic overwrite)
  │  │    │        │
  │  ▼    ▼        ▼
  │ e2e-  prog-  {name}
  │ live  ress   .ndjson
  │ .json .log
  │
  │  on failure:
  │  {name}-failure.json
  │
  │  ALL files in ~/.gstack-dev/
  │  Run dir: e2e-runs/{runId}/
```

**所有权分离：** session-runner 拥有心跳（当前测试状态），eval-store 拥有部分结果（已完成测试状态）。两者互不知晓—只经文件系统共享数据。分片运行经 detach 日志（`~/.gstack-dev/eval-runs/`）与每个分片自己的 eval 目录报告实时进度。

**一切非致命：** 所有可观测性 I/O 都包在 try/catch 里。写失败绝不导致测试失败。测试本身才是事实来源；可观测性是尽力而为。

**机器可读诊断：** 每个测试结果含 `exit_reason`（success、timeout、error_max_turns、error_api、exit_code_N）、`timeout_at_turn` 与 `last_tool_call`。由此可做这样的 `jq` 查询：
```bash
jq '.tests[] | select(.exit_reason == "timeout") | .last_tool_call' ~/.gstack/projects/<slug>/evals/_partial-e2e.json
```

### Eval 持久化（`test/helpers/eval-store.ts`）

`EvalCollector` 积累测试结果，两种方式写入：

1. **增量：** 每个测试之后 `savePartial()` 写 `_partial-e2e.json`（原子：写 `.tmp`，`fs.renameSync`）。扛得住 kill。
2. **最终：** `finalize()` 写带时间戳的 eval 文件（如 `e2e-20260314-143022.json`）。partial 文件从不清理—它与最终文件并存供观测。

`eval:compare` diff 两次 eval 运行。`eval:summary` 聚合 `~/.gstack/projects/<slug>/evals/`（旧后备 `~/.gstack-dev/evals/`）里所有运行的统计。两者都分片感知（v1.63.0.0）：分片付费运行器（`scripts/test-paid-shards.ts`，经 `test:gate:sharded` / `test:periodic:sharded` 运行—`eval:bg:gate` / `eval:bg:periodic` 脚本现已指向它们）经 `GSTACK_EVAL_DIR` 环境变量给每个分片的 collector 自己的目录 `<evalDir>/shards/<slug>/`（`EvalCollector` 构造器尊重它），`eval:list` / `eval:compare` / `eval:summary` 扫描一层 `shards/<slug>/` 子目录（`eval:flake-rank` 递归读同一棵树，外加免费套件的 flake 台账）。基线查找排除 `_partial` 累积器（`eval-store.ts` 的 `isPartialEval` / `findLatestFinalizedRun`），因此自动对比绝不拿当前运行自己的 partial 文件当基线。

### 测试档位

下文付费档位的成本与速度估算早于当前模型默认值。
见 [eval 默认与覆盖](CONTRIBUTING.md#testing--evals)。

| 档位 | 内容 | 成本 | 速度 |
|------|------|-------|
| 1 — 静态校验 | 对注册表解析 `$B` 命令、Aside 契约钉扎、渲染包装钉扎、可观测性单元测试 | 免费 | <5s |
| 2 — 经 `claude -p` 的 E2E | 起真实 Claude 会话，跑每个 skill，扫错误 | 约 $3.85 | 约 20 分钟 |
| 3 — LLM-as-judge | 默认 `claude-fable-5-2` 按清晰度/完整性/可执行性给文档打分 | 约 $0.15 | 约 30 秒 |

Tier 1 每次 `bun run test` 都跑。Tier 2+3 以 `EVALS=1` 为闸。思路：免费抓 95% 的问题，LLM 只用于判断题与集成测试。

任何需要 Aside 本身的东西—`test/skill-e2e-aside.test.ts`、`test/aside-render.test.ts` 的实况往返—只在 Aside 应用开着的 Mac 上运行，别处自我跳过（`test/helpers/aside-available.ts` 的 `asideAvailable()`；`GSTACK_SKIP_ASIDE=1` 强制跳过）。渲染闸门是引擎无关的：make-pdf 的 `*-gate.test.ts` 与 `test/skill-e2e-diagram.test.ts` 经解析出的任一引擎运行（`test/helpers/browser-available.ts` 的 `browserAvailable()` = `asideAvailable() || resolveBrowseBin() !== null`），两者皆无时才跳过，于是 Linux CI 用 `bun run build:gates` 构建 browse 二进制并实况运行它们。兜底引擎自己的测试（`browse/test/`、`$B` 驱动的 E2E 用例）照旧在所有平台运行：Linux CI 实况证明兜底路径、静态证明 Aside 契约。

## 刻意不在这里的东西

- **`aside repl` 调用之间没有持久页面。** 每个 Aside 脚本都是全新会话，其标签随它而死。每脚本重新导航是这种模式诚实的税；`aside mcp` 以后可能解除它（TODOS.md）。
- **没有自己的搜索工具。** 研究先 Aside，再宿主的 WebSearch 工具，再分布内知识—每次降级都说出口。
- **没有 WebSocket 流。** HTTP 请求/响应更简单、可用 curl 调试、足够快。流式只为边际收益加复杂度。
- **没有 MCP 协议。** MCP 每请求加 JSON schema 开销且要求持久连接。纯 HTTP + 纯文本输出更省 token、更好调试。
- **没有多用户支持。** 每工作区一台服务器、一个用户。token 认证是纵深防御，不是多租户。
- **没有通用会话恢复。** OS 后备的 cookie 导入支持 macOS、Linux 与 DPAPI 兼容的 Windows 格式，不是每种加密方案或每个站点的认证状态。Windows 原生提取等待资格认定期间保持禁用，Chrome 受保护的默认目录不被绕过。
- **没有 iframe 自动发现。** `$B frame` 支持跨 frame 交互（CSS 选择器、@ref、`--name`、`--url` 匹配），但 ref 系统不在 `snapshot` 时自动爬 iframe。你必须先显式进入一个 frame 上下文。
