<!-- AUTO-GENERATED from proposal-and-preview.md.tmpl — do not edit directly -->
<!-- Regenerate: bun run gen:skill-docs -->
<!-- The font-selection procedure and the three-looks calibration in this section are derived from pbakaus/impeccable reference/new-work.md (Apache-2.0), rewritten and modified. See NOTICE.md. -->
> **中文汉化版** · 上游：[garrytan/gstack](https://github.com/garrytan/gstack) · 原文件：`design-consultation/sections/proposal-and-preview.md` · License: MIT
> 翻译日期：2026-12-27 · 同步状态：上游 HEAD（2026-12-27 快照）· AI 辅助翻译 + 人工校对
> 术语以 [GLOSSARY.md](../../../../../GLOSSARY.md) 为准；代码块、命令与生成注释保持原文。本文件为翻译作品，非上游官方中文版。

## Phase 3：完整提案

完整阅读本节，然后应用其设计/字体规则 → 独立起草 → 提供外部声音 → 综合出 Q2。预览与写入需要各自后续的批准。

### 你的设计知识（用来支撑提案—不要以表格形式展示）

**校准：三种既视外观。** 避免可预测的构图：奶油底/衬线/陶土色；近黑/霓虹/发光边缘；或报纸发丝线/斜体衬线/细字距等宽。只有 brief 要求时才用其中之一。否则选择一条扎根于这些用户的方向，而不是品类刻板印象或其显而易见的反面。例如，一个图书产品可以从书衣与布纹取色，而不是默认奶油与衬线。

**美学方向**（选适合产品的那个）：
- Brutally Minimal — 只有文字与留白。无装饰。现代主义。
- Maximalist Chaos — 密集、分层、图案化。Y2K 遇上当代。
- Retro-Futuristic — 复古科技怀旧。荧光色板、位图字体、暖色等宽字体呈现数据（无光晕、无格纸背景）。
- Luxury/Refined — 衬线、高对比、慷慨留白、贵金属。
- Playful/Toy-like — 圆润、弹性（不过冲）、大胆三原色。亲切有趣。
- Editorial/Magazine — 强排版层级、非对称栅格、引文突出。
- Brutalist/Raw — 暴露结构、单一功能性 grotesk、可见栅格、不抛光（仅当用户点名要求时用系统字体栈）。
- Art Deco — 几何精确、金属点缀、对称、装饰边框。
- Organic/Natural — 大地色、圆润形体、手绘质感、颗粒。
- Industrial/Utilitarian — 功能优先、数据密集、等宽点缀、收敛色板。

**装饰层级：** minimal（排版包办一切）/ intentional（细微质感、颗粒或背景处理）/ expressive（完整创意方向、分层深度、图案）

**布局手法：** grid-disciplined（严格分栏、可预测对齐）/ creative-editorial（非对称、重叠、破格）/ hybrid（应用用栅格、营销用创意）

**配色手法：** Restrained（1 个强调色 + 中性色，颜色稀少而有意义）/ Committed（一个色相拥有页面，中性色由其派生）/ Full palette（主色 + 次色 + 语义色构成层级）/ Drenched（颜色是首要设计工具，表面承载它）

**动效手法：** minimal-functional（只保留帮助理解的过渡）/ intentional（细微入场动画、有意义的状态过渡）/ expressive（完整编排、滚动驱动、俏皮）

**选字体：一套流程，不是一张菜单。** (1) 点名受众的世界（他们阅读的出版物、记号、身份或物件）与模式：Persuade（营销）、Operate（任务）、Read（长内容）、Experience（沉浸）。匹配其语气。(2) 每个角色 display/body/label/mono 各出一份三人候选。(3) 应用角色排除规则。(4) 经 WebSearch/Aside 核查每个拟用字族在 Google Fonts/Fontshare 官方列表中的确切名称、所需字重、许可证与加载 URL；本地字体则检查其文件与许可证。无法核实的字体省略。(5) 写明经核实的加载来源与策略。

**字体核实回退：** 跳过竞品研究不免除字体核实。离线时检查本地文件/许可证。否则描述角色/字重/比例；在 DESIGN.md 中把字体选择标为待核实。继续配色/布局；把预览推迟到字体可核实之时，或尊重用户的跳过。绝不发明字体或 URL。

**作为 display 过度使用**（在任何表面都绝不作为 display 声音；下方 body/UI 例外是唯一的例外；检测器把其中若干标为 `overused-font`）：Inter、Roboto、Arial、Helvetica、Open Sans、Lato、Montserrat、Poppins、Space Grotesk、Space Mono、Fraunces、Playfair Display、Cormorant、Lora、Crimson、Newsreader、Syne、IBM Plex Sans、IBM Plex Serif、DM Sans、DM Serif、Outfit、Plus Jakarta Sans、Instrument Sans、Geist。

**在 Operate 或 Read 表面、提案明确说明时可作为 body/UI：** DM Sans、Instrument Sans、IBM Plex Sans。**数据与代码的 mono：** JetBrains Mono、IBM Plex Mono、Fira Code。

**任何角色都禁用：** Papyrus、Comic Sans、Lobster、Impact、Jokerman、Bleeding Cowboys、Permanent Marker、Bradley Hand、Brush Script、Hobo、Trajan、Raleway、Clash Display、Courier New。

**不在默认清单上、可自由使用的字体**（2026-09-08 已核实；会话内重新核实；离线见字体核实回退）：Satoshi、General Sans、Clash Grotesk、Cabinet Grotesk（Fontshare）；Instrument Serif、Source Sans 3、JetBrains Mono、Fira Code（Google Fonts）。刻意保持短。一张长长的"好字体"清单正是上次收敛的原因。

用户点名要求清单中的字体：照办，并说一次取舍。

**反收敛指令：** 跨项目代际变化美学、字体与色板；重复要有理由。亮 vs 暗不是其中一个旋钮：把它固定到使用场景（谁、在哪里、什么光线）直到场景变化。无理由的收敛就是 slop。

**AI slop 反模式**（绝不放进你的建议）：
- 紫/堇/靛渐变背景或蓝到紫配色
- **三栏功能栅格：** 彩色圆圈里的图标 + 粗体标题 + 两行描述，3 次对称重复。最容易辨认的 AI 布局。
- 彩色圆圈里的图标做小节装饰（SaaS 启动模板脸）
- 全部居中（所有标题、描述、卡片都 `text-align: center`）
- 每个元素统一的圆润圆角（到处同一个大半径）
- 装饰性色块、漂浮圆圈、波浪 SVG 分隔（小节显得空需要更好的内容，不是装饰）
- emoji 当设计元素（标题里的火箭、emoji 当项目符号）
- 卡片上的彩色左边框（`border-left: 3px solid <accent>`）
- 泛泛的 hero 文案（"Welcome to [X]"、"Unlock the power of..."、"Your all-in-one solution for..."）
- 千篇一律的小节节奏（hero → 3 个功能 → 证言 → 定价 → CTA，每节同高）
- system-ui 或 `-apple-system` 当 PRIMARY display/body 字体—"我放弃排版了"的信号。选一款真字体。
- 圆角卡上的一条彩边：穿了戏服的 side-tab。用背景色染色、图标或标签表达状态。
- 训练数据默认字体当 display 声音，说明你停止寻找了。作为 Operate 或 Read 表面的 body 或 UI，其中几款没问题。说清是哪几款、为什么。
- 标题与正文只差一步字号。定一套刻度，让层级差超过一个字重。
- 强调 = 加粗或放大。渐变文字是穿了戏服的强调。
- 奶油底、衬线 display、陶土强调色：外观第一号。brief 要求时没问题；没要求时就是默认偷懒。
- 卡里套卡永远是错的。卡片是偷懒的容器；嵌套它们是偷懒容器的平方。
- 用 CSS 形状拼的插图顶替素材。产出素材，或者什么也不上。
- 深色表面上的发光边缘：外观第二号。深度有偏移；零偏移的彩色光晕是装饰。
- hero 内容背后的径向渐变光晕。又是外观第二号。
- 洗过页面顶部的聚光灯光晕。与光晕同族。
- 无限滚动的 logo 条。logo 重要就静态展示；不重要就砍掉。
- 每个标题上面的圆角方块图标。试试并排，或去掉容器。
- 外观第三号：斜体 display 衬线，伸手够编辑级可信度。要么用内容挣来，要么把 display 摆正。
- hero 大标题上方漂浮的胶囊形标签。大标题自己扛得住；砍掉这个小胶囊。
- 标题上方的 kicker 是那里最强的默认：大标题自己扛得住，所以删掉标签。用户坚持要就照办，并说一次取舍。
- "Seamless"、"effortless"、"supercharge"、"streamline"：什么都不描述的词。说清产品做什么。
- 短。有力。碎句。每句都是口号。要像一个人在解释事情那样写。
- 非海报页面上超过 6rem 的 display 字号。大小不是层级。
- "Built for the way you work"、"Designed for teams like yours"、"Meet your new..."：表演发布的短语，而不是描述发布。
- 渐变按钮当主 CTA。一种实色，由色板拥有。
- 泛泛的图库照片 hero，或顶替它的灰色占位 div。展示产品，或什么都不展示。
- 圆角卡加投影当一切的容器。堆叠卡片拼成的应用 UI 不是布局。
- 头像、五星、没人说过的引语组成的证言行。真名实claim，或者砍掉。
- 千篇一律的 hero：标题左、截图右、两个按钮。每个生成器都先抓这个模板。
- "Get Started" 与 "Learn More" 当仅有的 CTA。点出这次点击买到什么结果。
- hero 下面三个大数字配小标签（"10k+ users"、"99.9%"）。模板在数数，产品不在。
- 同形状、同图标槽、同两行文字的卡片栅格。重量不均的内容塞进相等的盒子。
- 毛玻璃面板加模糊背景当默认表面。在能解释深度的地方用一层半透明，不是处处。
- 生成的 SVG 涂鸦与吉祥物顶替艺术指导。委托或授权一个素材，或者不用。
- 所有次要动作都塞进模态。内联、侧面板或新页面通常让用户花得更少。
- 火花线、进度环、假头像填补内容该在的空间。真数据，或诚实的空态。
- 因为是开发工具所以深色、因为是健康所以浅色。亮或暗来自使用场景：谁、在哪里、什么光线。
- 只设计了 happy path。空态、加载、错误与长内容状态都是组件的一部分。

### 一致性校验

任何覆写之后，温和指出不匹配并提供替代：Brutalist/Minimal + expressive 动效 → 更安静的动效、或有意保留；Drenched + minimal 装饰 → 补充装饰；editorial + 密集数据 → hybrid 布局。绝不阻塞；接受用户的最终选择并继续。

### 独立提案，然后综合

从 brief 起草你自己的方向：在派出任一声音之前，填好 Q2 的美学、色板、分角色字体、布局、间距、动效与两个刻意风险。那份草稿不进任何评审者的 prompt；发送的是同一份 brief，不是你的答案。外部声音只在用户 opt-in 之后运行；`enabled` 记录该选择，第二次 harness 检查守护后续派生。

## 设计外部声音（独立）

用 AskUserQuestion：
> "Want outside design voices? Codex proposes an independent design direction; Claude subagent does an independent design direction proposal."
>
> A) Yes — run outside design voices
> B) No — proceed without

用户选 B 时，按下文记录一条 declined 结果，跳过两个声音，带着你的草稿进入 Q2。

**接受时：** 为 Phase 1 的产品 brief 创建一个私有文件，包含 Phase 2 的研究状态：
```bash
_DESIGN_BRIEF=$(mktemp "${TMPDIR:-/tmp}/gstack-design-brief-XXXXXXXX") || exit 1
printf 'DESIGN_BRIEF=%s\n' "$_DESIGN_BRIEF"
```
把产品 brief 写到那个路径；跨新 Bash 调用记住其绝对路径。两个声音都不继承上下文：给它们同一份 brief。把其完整内容放进给 Codex 的外部 prompt 文件，附上下方的设计方向请求；把其 shell 引号化的绝对路径替换调用中的字面量 <prepared-prompt-file>。你的草稿方向不进两个 prompt；给原生 Agent 它的绝对路径（产品 brief 的路径，不是 Codex prompt 文件）。绝不把 brief 文本粘进 shell 源码。

**检查 Codex 可用性：**
```bash

if { case "$(printf '%s' "${GSTACK_NO_VOICE:-}" | tr '\r\n\t\v\f' '     ' | tr '[:upper:]' '[:lower:]' | sed 's/^ *//;s/ *$//')" in 1|true) true ;; *) false ;; esac || [ "$(printf '%s' "${CODEX_MODE:-}" | tr '\r\n\t\v\f' '     ' | tr '[:upper:]' '[:lower:]' | sed 's/^ *//;s/ *$//')" = "disabled" ]; } || ! _OUTSIDE_CFG=$("$HOME/.claude/skills/gstack/bin/gstack-config" get --stored codex_reviews) || [ "$_OUTSIDE_CFG" = disabled ]; then
  echo 'CODEX_MODE: disabled'
elif ( # GSTACK_ACTIVE_HOST names the harness, never the model.
if { [ -n "${CODEX_THREAD_ID:-}" ] || [ -n "${CODEX_SANDBOX:-}" ] || [ "${GSTACK_ACTIVE_HOST:-}" = codex ]; }; then
  echo 'Codex outside review unavailable: harness mismatch; no outside process started. Missing coverage.' >&2
  if { [ -n "${CLAUDECODE:-}" ] || [ "${GSTACK_ACTIVE_HOST:-}" = claude ]; } && { [ -n "${CODEX_THREAD_ID:-}" ] || [ -n "${CODEX_SANDBOX:-}" ] || [ "${GSTACK_ACTIVE_HOST:-}" = codex ]; }; then
    echo 'Inherited harness markers conflict. Run setup --host <actual-harness> (claude or codex); do not guess a replacement provider.' >&2
  else
    echo 'Repair installed skills: run setup --host codex from your gstack checkout.' >&2
  fi
  exit 78
fi
); then
  if case "$(printf '%s' "${GSTACK_OFFLINE:-}" | tr '\r\n\t\v\f' '     ' | tr '[:upper:]' '[:lower:]' | sed 's/^ *//;s/ *$//')" in ""|0|false|off|no) false ;; *) true ;; esac; then echo 'CODEX_MODE: offline'; elif command -v codex >/dev/null 2>&1; then echo 'CODEX_MODE: ready'; else echo 'CODEX_MODE: not_installed'; fi
else
  echo 'CODEX_MODE: under_current_harness'
fi
```

历史变量 `CODEX_MODE` 描述这里 **Codex** 的可用性。`CODEX_MODE: disabled` 或某次发送的 `consent_missing` 行：`codex_reviews` 关闭或不可读；不问；记录 `outside_status: disabled`。认证与配置模型的有效性由实际调用检查，两者都不被覆盖。CLI 缺失/损坏：安装或修复 Codex；认证失败：运行 `codex login`。否则尊重该调用方的 opt-in/跳过选择。任何非 ready 的结果都是缺失外部覆盖；遵循调用方既有的回退。绝不替换别的外部供应商。

`CODEX_MODE: disabled` 或 CLI 非 ready：保留任何修复提示，只用原生声音。调用会在派生之前刻意重查 harness；原生成功绝不替代外部覆盖。

**就绪时**，运行两个声音并在综合之前等两者。支持时重叠调用；保持原生调用阻塞。

1. **Codex 设计声音**（经 Bash）：
Prompt（包含真实的计划/产品/前端源码上下文，不只是文件路径）：

"Given this product context, propose a complete design direction:
- Visual thesis: one sentence describing mood, material, and energy
- Typography: specific font names with display/body/UI roles (no Inter/Roboto/Arial/system defaults); the parent verifies font availability before adoption
- Color system: hex values and CSS variables for background, surface, primary text, muted text, accent
- Layout: composition-first, not component-first. First viewport as poster, not document
- Differentiation: 2 deliberate departures from category norms
- Anti-slop: none of purple gradient palette, the 3-column feature grid, centered everything, decorative blobs and dividers, nested cards, kicker above heading, icon tile above every heading, dark-mode glow

Be opinionated. Be specific. Do not hedge. This is YOUR design direction — own it.

End with Recommendation: <direction> because <product-specific reason>."

把**完整 prompt 与上下文**，包括真实计划/spec/源码，写进一个私有文件。把其 shell 引号化的路径替换 `<prepared-prompt-file>`；绝不把用户文本内插进 shell 源码。要求以 Recommendation: <direction> because <product-specific reason> 结尾的完整设计提案。

```bash
# GSTACK_ACTIVE_HOST names the harness, never the model.
if { [ -n "${CODEX_THREAD_ID:-}" ] || [ -n "${CODEX_SANDBOX:-}" ] || [ "${GSTACK_ACTIVE_HOST:-}" = codex ]; }; then
  echo 'Codex outside review unavailable: harness mismatch; no outside process started. Missing coverage.' >&2
  if { [ -n "${CLAUDECODE:-}" ] || [ "${GSTACK_ACTIVE_HOST:-}" = claude ]; } && { [ -n "${CODEX_THREAD_ID:-}" ] || [ -n "${CODEX_SANDBOX:-}" ] || [ "${GSTACK_ACTIVE_HOST:-}" = codex ]; }; then
    echo 'Inherited harness markers conflict. Run setup --host <actual-harness> (claude or codex); do not guess a replacement provider.' >&2
  else
    echo 'Repair installed skills: run setup --host codex from your gstack checkout.' >&2
  fi
  exit 78
fi

_REPO_ROOT=$(git rev-parse --show-toplevel) || { echo 'ERROR: not in a git repo' >&2; exit 1; }
_OUTSIDE_TMP=$(mktemp -d "${TMPDIR:-/tmp}/gstack-outside.XXXXXXXX") || exit 1
trap 'rm -r "$_OUTSIDE_TMP"' EXIT
_OUTSIDE_INPUT="$_OUTSIDE_TMP/prompt"
cat -- '<prepared-prompt-file>' >"$_OUTSIDE_INPUT" || exit 1
_CODEX_PROBE="$HOME/.claude/skills/gstack/bin/gstack-codex-probe"
_CODEX_OUT=$("$_CODEX_PROBE" select-model exec) || exit 1
_CODEX_SEL=$(echo "$_CODEX_OUT" | sed -n 's/^CODEX_SEL: //p')
_CODEX_SANDBOX_MODE=$(echo "$_CODEX_OUT" | sed -n 's/^CODEX_SANDBOX: //p')
"$_CODEX_PROBE" check-sandbox || exit 1
"$_CODEX_PROBE" show-first-use-notice
_OUTSIDE_EXIT=0
"$_CODEX_PROBE" run-with-timeout --effort medium 300 codex exec - -C "$_REPO_ROOT" -s "${_CODEX_SANDBOX_MODE:?}" -c "model=\"${_CODEX_SEL:?}\"" -c skills.include_instructions=false -c 'web_search="cached"' --json -o "$_OUTSIDE_TMP/text" <"$_OUTSIDE_INPUT" >"$_OUTSIDE_TMP/events" 2>"$_OUTSIDE_TMP/stderr" || _OUTSIDE_EXIT=$?
cat "$_OUTSIDE_TMP/text" 2>/dev/null || tail -n 20 "$_OUTSIDE_TMP/events"

cat "$_OUTSIDE_TMP/stderr" >&2 || { [ "$_OUTSIDE_EXIT" -ne 0 ] || _OUTSIDE_EXIT=1; }
_OUTSIDE_RC=0
bun --no-env-file --config=/dev/null --tsconfig-override=/dev/null "$HOME/.claude/skills/gstack/lib/outside-review-result.ts" --label 'Codex outside review' --exit "$_OUTSIDE_EXIT" --stderr "$_OUTSIDE_TMP/stderr" --events "$_OUTSIDE_TMP/events" proposal "$_OUTSIDE_TMP/text" || _OUTSIDE_RC=$?
case "$_OUTSIDE_RC" in
  0|3) ;;
  4) echo 'OUTSIDE_STATUS: unverified provider=codex host=claude'; exit 4 ;;
  *) [ "$_OUTSIDE_EXIT" -ne 0 ] && exit "$_OUTSIDE_EXIT"; exit 1 ;;
esac
echo 'OUTSIDE_STATUS: completed provider=codex host=claude'
```

Bash 用 `timeout: 360000`；在 `tool-output` 围栏中展示完整响应。要求执行成功且标记有效。拒绝、空/畸形输出、缺 Recommendation 标记、超时或 CLI 失败都意味着 `outside_status: unavailable`。P0/P1 发现像原生发现一样阻断；`OUTSIDE_STATUS: unverified` 是缺失覆盖。已完成的提案继续使用；原生完成不算外部覆盖。任一结果之后，只删除你的私有 prompt；草稿清理是自动的。

2. **Claude 设计 subagent**（Agent 工具，可用时 `run_in_background: false`；等待其结果。收到启动回执说明它进了后台：等它的完成通知。）：
"Read the complete product brief at [the absolute DESIGN_BRIEF path printed above].

Propose a surprising indie-studio direction beyond conventional enterprise UI.
- Propose an aesthetic direction, typography stack (specific font names), color palette (hex values)
- 2 deliberate departures from category norms
- What emotional reaction should the user have in the first 3 seconds?

Do not fall back on these defaults: a cream ground with a high-contrast serif and terracotta accent; near-black with one neon accent and glowing edges; broadsheet hairlines with an italic display serif and tiny tracked mono labels; italic accent words inside headlines; numbered 01 / 02 / 03 section labels; pill-shaped buttons; purple gradient palette, the 3-column feature grid, centered everything, decorative blobs and dividers, nested cards, kicker above heading, icon tile above every heading, dark-mode glow. If your first idea is one of these, name it and choose again.

Be bold and specific."

**错误处理（全部不阻塞）：**
- **认证失败：** stderr 含 "auth"、"login"、"unauthorized" 或 "API key" 时："Codex authentication failed. Run `codex login` to authenticate."
- **超时：** "Codex timed out after 5 minutes."
- **空响应：** "Codex returned no response."
- 任何 Codex 错误：只以 Claude subagent 输出继续；标明它是唯一完成独立提案的声音。
- Claude subagent 也失败时："Outside voices unavailable — continuing to Q2 with my draft direction."

只呈现已完成的、可用的声音输出，附其真实来源与状态。
输出标题：`CODEX SAYS (design direction):` 与 `CLAUDE SUBAGENT (design direction):`。

**交接：** 保留每个已完成的提案（两份、一份或零份）及其来源/状态。不要在这里选方向。Q2 把这些提案与你早先的草稿比较。
两个声音都结束（含失败）之后，用记住的绝对路径只删除你创建的私有 brief。

**记录结果：** 用户接受时，命令运行两次：每个声音一条记录，包括不可用的声音。用户拒绝时运行一次，STATUS=skipped、SOURCE=none、OUTSIDE_STATUS=skipped。
```bash
~/.claude/skills/gstack/bin/gstack-review-log '{"skill":"design-outside-voices","timestamp":"'"$(date -u +%Y-%m-%dT%H:%M:%SZ)"'","status":"STATUS","source":"SOURCE","host":"claude","outside_provider":"codex","outside_status":"OUTSIDE_STATUS","phase":"design","commit":"'"$(git rev-parse --short HEAD)"'"}'
```
从实际完成的提案填日志字段。品味差异是备选项，不是问题；STATUS=issues_found 只用于带未解决产品约束的可用品味提案。

| 结果 | STATUS | SOURCE | OUTSIDE_STATUS |
|---|---|---|---|
| 用户两个都拒绝（一条记录） | skipped | none | skipped |
| Codex 完成且标记有效 | clean 或 issues_found | codex | completed |
| Codex 不可用或无效 | unavailable | none | unavailable |
| 原生 subagent 完成 | clean 或 issues_found | in-host | 实际 Codex 结果：completed 或 unavailable |
| 原生 subagent 不可用 | unavailable | none | 实际 Codex 结果：completed 或 unavailable |

SOURCE 是完成的 provider 或 in-host，否则 "none"。两条接受运行的记录都保留，即使一个声音失败。

两条记录都携带实际的 CLI 结果：OUTSIDE_STATUS=completed 仅限成功执行且标记有效，否则 unavailable。`outside_provider`/`outside_status` 描述外部覆盖，不是每条记录的来源。仅原生的成功是 STATUS=clean、SOURCE=in-host、outside_status="unavailable"。

保留历史 Skill 标识符。历史 source:"claude" 仍指原生 Claude subagent。保留报告的 modelUsage，包括多个模型；未知模型身份保持未知。

比较已完成的外部提案：解释一致、分歧，以及采纳了哪些想法并注明出处。采纳任何新建议的字体之前，用上方的同一流程核实它们。把推荐系到"令人记住的东西"的答案上。不把一致当投票，不发明缺失的提案。Q2 点名已完成、不可用或被拒绝的声音并呈现推荐。

**AskUserQuestion Q2 — 以 SAFE/RISK 分解呈现完整提案：**

```
Based on [product context] and [research findings / my design knowledge]:

AESTHETIC: [direction] — [one-line rationale]
DECORATION: [level] — [why this pairs with the aesthetic]
LAYOUT: [approach] — [why this fits the product type]
COLOR: [approach] + proposed palette (hex values) — [rationale]
TYPOGRAPHY: [display, body, label, mono assignments; a face may serve multiple roles] — [why these fonts]
SPACING: [base unit + density] — [rationale]
MOTION: [approach] — [rationale]

This system is coherent because [explain how choices reinforce each other].

INDEPENDENT INPUT: [completed/unavailable/skipped voices; agreements, differences, ideas adopted and product-specific reasons — omit comparisons if none completed]

SAFE CHOICES (category baseline — your users expect these):
  - [2-3 decisions that match category conventions, with rationale for playing safe]

RISKS (where your product gets its own face):
  - [2-3 deliberate departures from convention]
  - For each risk: what it is, why it works, what you gain, what it costs

Safe choices meet category expectations; risks make the product memorable.
Which risks appeal to you? Try others or adjust anything else?
```

只有一致性会显得平庸：总是至少提议 2 个风险（字体、强调色、间距、布局或动效）。

**选项：** A) 很好—字体核实通过就进入 Phase 5。B) 调整 [小节]—Phase 4，然后再次 Q2。C) 换风险—修改提案，然后再次 Q2。D) 重来—用同一份确认的 brief 起草另一个方向。E) 跳过预览—进入 Phase 6 的 Q-final，不是直接开写。

修订会重新核查字体与一致性。产品 brief 变化时，把旧提案标为过期并提供新的独立声音；不要声称它们评审过新上下文。

---

## Phase 4：深挖（仅当用户要求调整）

每个请求的深挖用一次聚焦的 AskUserQuestion：**字体：** 3-5 个经核实的候选，带角色、理由/气质与预览提议；**配色：** 2-3 组 hex 色板与色彩理论；**美学：** 适配产品的方向与理由；**布局/间距/动效：** 具体的产品专属取舍。把选中的调整带进完整 Q2 提案，并在再次问 Q2 之前重新核查其字体核实与一致性。

---

## Phase 5：设计系统预览（默认 ON）

Q2 批准之后：字体待核实或跳过预览 → 带限制进入 Phase 6。生成不可用/失败 → 提供 Path B 或跳过，不是无限重试。

### Path A：AI Mockup（DESIGN_READY 时）

把提议的系统应用到真实的产品屏幕：

```bash
SLUG=$(~/.claude/skills/gstack/bin/gstack-slug --get SLUG 2>/dev/null)
GSTACK_STATE_ROOT=$(~/.claude/skills/gstack/bin/gstack-paths --get GSTACK_STATE_ROOT); : "${GSTACK_STATE_ROOT:?gstack-paths failed; reinstall with ./setup or /gstack-upgrade}"
_DESIGN_DIR="$GSTACK_STATE_ROOT/projects/$SLUG/designs/design-system-$(date +%Y%m%d)"
mkdir -p "$_DESIGN_DIR"
echo "DESIGN_DIR: $_DESIGN_DIR"
```

Brief：Phase 3 的美学/配色/字体/间距/布局加 Phase 1 的产品上下文，写进一个私有文件：

```bash
_GT="$(git rev-parse --show-toplevel 2>/dev/null || pwd)/.gstack/tmp"
mkdir -p "$_GT" && chmod 700 "$_GT" || { echo "Not sent: cannot create $_GT for the text file." >&2; exit 1; }
_EX=$(git rev-parse --git-path info/exclude 2>/dev/null) && mkdir -p "$(dirname "$_EX")" && { grep -qxF '/.gstack/tmp/' "$_EX" 2>/dev/null || echo '/.gstack/tmp/' >> "$_EX"; }
BRIEF_FILE=$(mktemp "${_GT:?}/brief.XXXXXX") || { echo "Not sent: mktemp failed in $_GT." >&2; exit 1; }; echo "BRIEF_FILE: $BRIEF_FILE (name: ${BRIEF_FILE##*/})"
```

用文件写入工具把文本写进每个被打印的文件（Claude Code 的 Write 工具需要先 Read 一次空文件），与应当出现的样子完全一致。文本绝不进入 shell 命令、heredoc 或带引号的参数。写入失败或被拒时不发送：打印原因、文件路径与下方命令，供手工发送。

Brief 形状：`Product name: [name]. Product type: [type]. Aesthetic: [direction]. Colors: primary [hex], secondary [hex], neutrals [range]. Typography: display [font], body [font]. Layout: [approach]. Show a realistic [page type] screen with [specific content for this product].` 然后把被打印的名字替换 `<brief-file-name>`：

```bash
BRIEF_FILE="$(git rev-parse --show-toplevel 2>/dev/null || pwd)/.gstack/tmp/<brief-file-name>"
[ -s "$BRIEF_FILE" ] || { echo "Not run: $BRIEF_FILE is missing or empty. Write the brief, then rerun this block." >&2; exit 1; }
_OUT=$($D variants --brief "$(cat "$BRIEF_FILE")" --count 3 --output-dir "$_DESIGN_DIR/"); _RC=$?
printf '%s\n' "$_OUT"; echo "EXIT: $_RC"
```

<!-- design:round-accounting -->
**轮次记账：** 名字绝不覆写（被占用的会顺延），所以只用打印的 `saved` 路径。告诉用户 `requested` 张付费图片保存了几张，并点名每条 `failures` 条目。Exit 2 意味着什么都没保存：报告 `failures` 并到此为止（提供 Path B 或跳过）；不运行任何 `$D check` 或对比板。

对每个已保存路径运行质量检查，从第一张开始，对照同一 brief 文件；绝不包含失败变体：

```bash
BRIEF_FILE="$(git rev-parse --show-toplevel 2>/dev/null || pwd)/.gstack/tmp/<brief-file-name>"
[ -s "$BRIEF_FILE" ] || { echo "Not run: $BRIEF_FILE is missing or empty. Write the brief, then rerun this block." >&2; exit 1; }
$D check --image "<first path from the printed saved list>" --brief "$(cat "$BRIEF_FILE")"
```

读 JSON，不是退出码：`pass: false` 意味着针对 `issues` 重新生成，然后重查。`pass: true` 且带 unavailable/skipped 警告是缺失自动化覆盖；披露它并人工目检。

**呈现之前先自我把关：** 人类设计师会不好意思在每个变体上署名吗？会就丢弃重生成。硬拒绝：紫色渐变 hero、三栏 SaaS 栅格、全部居中、过度使用的 display 字体、泛泛图库照片、system-ui、渐变 CTA、到处气泡圆角。任何命中都要求重新生成。

内联 Read 每张被接受的 PNG，然后先打开带这些路径的对比板，再邀请选择/remix。

### 对比板 + 反馈循环

<!-- design:board -->
把本轮的对比板图片（通过检查的、按序的已打印路径）用 Write 工具写成 JSON 数组存到 `$_DESIGN_DIR/board-images.json`；板上的字母 A、B、C 按该顺序。然后把更早的 Submit 归档，使其无法批准这些图片，并构建对比板：

```bash
[ -f "${_DESIGN_DIR:?set _DESIGN_DIR to the design dir printed above}/feedback.json" ] && mv "${_DESIGN_DIR:?}/feedback.json" "${_DESIGN_DIR:?}/feedback-$(date -u +%Y%m%dT%H%M%SZ).json"
$D compare --images-file "$_DESIGN_DIR/board-images.json" --output "$_DESIGN_DIR/design-board.html" --serve
```

这会发布到常驻 daemon、打开对比板并退出。读捕获的 stderr 找启动标记；PID 不等于就绪。Exit 0 且带 `BOARD_URL` 意味着 daemon 在服务。保存其完整 `http://127.0.0.1:N/<secret>/boards/<id>/` URL。只有 legacy `--no-daemon` 需要宿主后台任务；`SERVE_STARTED: port=N` 给出根 URL `http://127.0.0.1:N/`。

**用 AskUserQuestion 等待：** "Review <BOARD_URL>, Submit or request new variants, then tell me; or paste preferences here." 对比板做选择；提问只等待。不要轮询。

响应之后，在板 HTML 旁边读当前反馈：
- `feedback.json`：Submit（preferred/overall 可为 null）：
```json
{"preferred":"A","ratings":{"A":4},"comments":{"A":"Good spacing"},"overall":"Go with A","regenerated":false}
```
- `feedback-pending.json`：Regenerate：
```json
{"preferred":"B","ratings":{"B":4},"comments":{},"overall":"Keep layout","regenerated":true,"regenerateAction":"more_like_B"}
```

`regenerateAction`：`different`、`match`、`more_like_<letter>` 或自定义文本（含 remix）。板使用文本；它不会发出必需的 `remixSpec`。有粘贴的映射（`{"layout":"A","colors":"B"}`）就尊重；缺细节就澄清。

**板或聊天：** 修订走重生成；最终选择需要摘要确认；跳过则不带 mockup 进入 Phase 6。没有选择/细节就问；绝不从缺失的文件推断批准。带修订备注的 Submit 是一次修订。

**重生成：**
1. 在 brief 文件中修改 brief，保留无关约束。归档本轮的反馈文件，让旧 Submit 无法批准新图（重建时对比板块会这么做）。
2. 用新 brief 运行 `$D variants`（无 session），用同样的捕获与轮次记账。对每张新图（其打印路径）重跑质量检查与视觉自我把关。
3. 用上方的板块重建（它重写 board-images.json），不带 `--serve`。
4. 在保存的 URL 处刷新（保留其按板的路径；legacy 用根）：
   `jq -nc --arg html "$_DESIGN_DIR/design-board.html" '{html: $html}' | curl -sS -X POST "${BOARD_URL}api/reload" -H 'Content-Type: application/json' --data-binary @-`
5. 确认刷新成功，然后在同一 URL 用 AskUserQuestion 直到最终选择、跳过或停止。生成/刷新失败用回退，不是再等一次。

**SERVER FALLBACK：** 非零退出或没有就绪标记：用 Read 内联展示每个变体，然后 AskUserQuestion："The comparison board server failed to start. Which variant? Any changes?" 聊天反馈按上文路由。

**收到反馈之后（任一路径）：** 摘要 PREFERRED、RATINGS、YOUR NOTES、DIRECTION；AskUserQuestion "Is this right?" 确认的最终选择才允许 Write `$_DESIGN_DIR/approved.json`，含 `approved_variant`、`approved_path`（该字母条目在本板 `board-images.json` 中的文件名，绝不是目录列表）、`feedback`、`date`（UTC）、`screen`（选定 mockup 描绘的产品页面）与 `branch`（当前 `git branch --show-current` 结果，detached 时为空）。用合法 JSON，绝不 shell 内插。这只批准图片；Q-final 把关项目写入。

最终图片确认之后，`$D extract` 会在 Git 仓库里写 DESIGN.md：只在全新的非仓库草稿目录运行。把 `$D` 与 `APPROVED_IMAGE`（确认字母的 `board-images.json` 条目）绑定到绝对路径：

```bash
_EXTRACT_DIR=$(mktemp -d "${TMPDIR:-/tmp}/gstack-design-extract-XXXXXXXX") || exit 1
(
  cd "$_EXTRACT_DIR" || exit 1
  if git rev-parse --show-toplevel >/dev/null 2>&1; then
    echo "Extraction refused: scratch directory resolves to a Git repository" >&2
    exit 1
  fi
  "$D" extract --image "$APPROVED_IMAGE"
)
```

把提取出的 token 与已批准图片及经核实字体对比；在 Q-final 展示差异。空数组、"Unable to extract" 心情或命令失败 → 披露回退到 Phase 3 的值，绝不发明测量 token。

晚到的视觉改动回到反馈循环：重生成、重查、再确认，然后再提取。只有 `generate` 提供 `sessionFile` 给 `$D iterate --session "<returned sessionFile>" --feedback "$(cat "$FEEDBACK_FILE")" --output "$_DESIGN_DIR/refined.png"`；用其打印的 `outputPath`。变体必须重生成。

**计划模式：** 把已批准的 mockup 路径/token 带进 Phase 6 的"## Proposed DESIGN.md"计划小节。其 Q-final 批准管理保存该内容；真正的 DESIGN.md 推迟到实现。

### Path B：HTML 预览页（DESIGN_NOT_AVAILABLE 时的回退）

创建并打开 HTML 预览：

```bash
PREVIEW_FILE="/tmp/design-consultation-preview-$(date +%s).html"
```

把预览 HTML 写到 `$PREVIEW_FILE`，然后打开：

```bash
open "$PREVIEW_FILE"
```

### 预览页要求（仅 Path B）

写一个**单一、自包含的 HTML 文件**，无框架：

1. **加载提议的字体**，经 `<link>`，来自其第 (4) 步核实的 Google Fonts/Fontshare/自托管来源。
2. **通篇使用提议的色板**。
3. **hero 显示产品名**，不是 Lorem Ipsum。
4. **字体样本小节：**
   - 每个候选在其 hero/body/button/table 角色；用真实领域内容（如 civic tech：政府数据）并排比较同角色备选。
5. **配色小节：**
   - 命名的 hex 色样；primary/secondary/ghost 按钮、卡片、输入框、success/warning/error/info 提醒；背景/文字对比对。
6. **真实的产品 mockup：** 用完整系统、产品名、领域内容与提议的间距/布局/圆角渲染 2-3 个 Phase 1 产品类型布局：
   - **Dashboard/web app：** 指标表、侧栏导航、头像头部、统计卡。
   - **营销：** 真实文案的 hero、功能、证言、CTA。
   - **设置/管理：** 带标签的输入、开关、下拉、保存。
   - **登录/onboarding：** 品牌化登录、社交按钮、校验状态。
7. **亮/暗切换：** CSS 自定义属性加一个 JS 按钮。
8. **干净、专业的布局。**
9. **每个宽度都响应式。**

展示他们的产品会是什么感觉，而不只是字体/颜色清单。

`open` 失败（无头环境）时告诉用户："I wrote the preview to [path] — open it in your browser to see the fonts and colors rendered."

用户说跳过预览时，直接进 Phase 6。

---

## Phase 6：写 DESIGN.md 并确认

只有 Path A 调用 `$D extract`，按上文隔离。Path B 用已批准 HTML 预览的 CSS 值。没有预览：用批准的 Phase 3 值；只把未核实字体标为 pending。保留理由与未变的既有决策。

**写入之前先确认。** 准备下方的完整 DESIGN.md 内容，标明每个 token 的来源（已批准 mockup 提取、已批准 HTML、或 Phase 3 回退），把任何未核实字体标为 pending，并展示你将新增或更新的确切 CLAUDE.md 指导。把决策与 agent 选定的默认值连同该预览一起展示。AskUserQuestion Q-final：
- A) 批准—写 DESIGN.md 与 CLAUDE.md；计划模式下只把 Proposed DESIGN.md 存进计划
- B) 修改—回到 Phase 3，然后再次确认
- C) 重来—回到 Phase 1

等待。只有 A 允许下方写入；B/C 不动项目文件。尊重用户已对这批确切写入做过的明确批准，不再重问。任何后续的 token、字体或方向变化都使该批准失效：更新提案、重新核实受影响的字体/预览，并再次问 Q-final。产品 brief 变化同样使既往独立提案失效。

**计划模式下：** 把 DESIGN.md 内容作为 "## Proposed DESIGN.md" 小节写进计划文件。不要写真实文件—那发生在实现时。

**非计划模式：** 应用批准的 Phase 0 格式选择，然后写根目录 `DESIGN.md`。新建、全新与转换的文件用下方 google-labs-code/design.md 格式：全部 token 归入五个规范 YAML 组；散文解释理由/用法而不重复值。保留第 2 行的格式标记。保持 legacy 或未知格式的 Update 则保留其自身形状；仅为所选 legacy 路径持久化 `legacy-keep`。全新替换之前把原文件存一份备份。

```markdown
---
# gstack: design-md-format=spec
name: [Project Name]
description: [one sentence: mood, material, energy]
colors:
  primary: "#..."          # descriptive slugs; hex, or the project's canonical color space
  on-primary: "#..."
  surface: "#..."
  text: "#..."
  text-muted: "#..."
  accent: "#..."
  success: "#..."
  warning: "#..."
  error: "#..."
typography:
  display:
    fontFamily: [face]
    fontWeight: [weight]
    fontSize: [clamp() or rem]
    letterSpacing: [em]
  body:
    fontFamily: [face]
    fontSize: 1rem
    lineHeight: 1.5
  label:
    fontFamily: [face]
    fontSize: 0.75rem
    letterSpacing: 0.04em
  mono:
    fontFamily: [face]
    fontFeature: tnum
rounded:
  sm: 4px
  md: 8px
  lg: 12px
  full: 9999px
spacing:
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 32px
  2xl: 48px
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.md}"
  button-primary-hover:
    backgroundColor: "#..."
  input:
    borderColor: "{colors.text-muted}"
    rounded: "{rounded.sm}"
  card:
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.lg}"
  nav-link:
    textColor: "{colors.text}"
---

# [Project Name]

## Overview

**Creative North Star:** [one sentence: aesthetic + why it fits these users]
**Product context:** [product, users, category/peers, project type]
**Mode per surface:** [one line each: Persuade / Operate / Read / Experience]
**Reference sites:** [URLs, if research was done]
**Key characteristics:** [3-5 bullets: first-five-second impressions]

## Colors

**Strategy:** [Restrained / Committed / Full palette / Drenched] — [why]
**Light or dark:** [decided by the use scene: who, where, under what light]
[Explain which tokens signal interaction or emphasis, how neutrals derive from the palette, and how dark-mode surfaces preserve hierarchy rather than merely inverting lightness.]

## Typography

[Faces' source world, mode/register, roles and display boundaries; loading, scale rationale, justified overused-list exceptions]

## Layout

[Breakpoint grids, max width, density, large/small spacing rhythm, intentional grid breaks]

## Elevation & Depth

[Depth: offset + soft-blur shadows, tints, borders; no zero-offset glow]

## Shapes

[Radius hierarchy/uses; nested inner radius = outer radius − gap]

## Components

[Per component: hover/focus-visible/active/disabled states, invariants and adaptations]

## Do's and Don'ts

- Do: [3-5 specific, checkable rules]
- Don't: [3-5 system-specific anti-patterns, including this category's tempting catalog entries]

## Motion

- **Approach:** [minimal-functional / intentional / expressive]
- **Easing:** ease-out `cubic-bezier(0.16, 1, 0.3, 1)` to enter and exit, ease-in-out `cubic-bezier(0.65, 0, 0.35, 1)` to move, `linear` if constant; never ease-in on UI
- **Duration:** UI 100-150ms press and hover, 150-250ms controls and popovers, 300ms max; 250-400ms dialogs, drawers, sheets, toasts; website sections 50-700ms; showcase slower
- **The one authored moment:** [what it is]

## Decisions Log
| Date | Decision | Rationale |
|------|----------|-----------|
| [today] | Initial design system created | Created by /design-consultation based on [product context / research] |
```

使用真实 token 值，没有占位符；省略发明的 `components` 条目与未核实的 fontFamily 值。改为用散文描述待定字体角色。计划模式之外，Update 模式先把既有 DESIGN.md 存一份临时副本；写完 DESIGN.md 之后运行 `bun --no-env-file --config=/dev/null --tsconfig-override=/dev/null run ~/.claude/skills/gstack/bin/gstack-design-md.ts check DESIGN.md`（new/fresh/converted/spec 文件要求 `DESIGN_MD_FORMAT: spec`，保持的 legacy 文件要求带 `legacy-keep` 的 `legacy`，保留的未知文件则为披露的 `unknown` 格式），对 spec 文件运行 `bun --no-env-file --config=/dev/null --tsconfig-override=/dev/null run ~/.claude/skills/gstack/bin/gstack-design-md.ts lint DESIGN.md`，并在 Update 模式运行 `bun --no-env-file --config=/dev/null --tsconfig-override=/dev/null run ~/.claude/skills/gstack/bin/gstack-design-md.ts diff <temp-copy> DESIGN.md`，在删除副本之前抓出丢失的 token 或决策。绝不为让校验说 spec 而转换一个保持的文件。

**计划模式之外，更新 CLAUDE.md**（不存在则创建）—追加这一节：

```markdown
## Design System
Read DESIGN.md before visual work, and ask before departing from it.
```

DESIGN.md 交付之后，若会话产出了屏幕级 mockup 或页面布局（不只是系统级 token），建议：
"Want to see this design system as a finished page? Run /design-html."

---
