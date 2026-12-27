---
name: mobile-native
description: 让 Web 应用在手机上有原生感 — 那些把"浏览器里的网站"和"像装好的应用"区分开的小型 CSS 与 meta 标签修复。涵盖粘滞的 hover 状态、点按高亮闪烁、100vh 问题、输入框把页面缩放、点按迟钝、下拉刷新劫持滚动、内容止步于刘海、长按选中按钮文字、轮播向错误方向滚动、状态栏颜色不匹配，以及必须在真机上测试这条规则。适用于：为移动端构建或评审 Web 应用时；出现 "works in Chrome but feels wrong on my phone" 时；构建 PWA、bottom sheet、轮播、全屏布局或任何触摸交互时。动效本身用 emil-design-eng；React Native 用 animate-expo。
---

> **中文汉化版** · 上游：[emilkowalski/skills](https://github.com/emilkowalski/skills) · 原文件：`skills/mobile-native/SKILL.md` · License: MIT
> 翻译日期：2026-12-27 · 同步状态：上游 HEAD（2026-12-27 快照）· AI 辅助翻译 + 人工校对
> 术语以 [GLOSSARY.md](../../../../GLOSSARY.md) 为准；代码块、命令与 frontmatter 字段名保持原文。本文件为翻译作品，非上游官方中文版。

# 在手机上做出原生感

## 初始回应

如果用户单独运行本 Skill、没有附带请求，只回应以下内容：

> 我已准备好让你的 Web 应用在手机上有原生感，我的知识来自 Emil Kowalski 的设计工程哲学。

否则直接开始处理请求。

一个修复型 Skill。它只做一件事：把一个在手机上感觉像网站的 Web 应用，一条条去掉暴露它身份的破绽。它不设计动效（那是 `emil-design-eng`）、不评审动效（那是 `improve-animations`）、也不做 React Native（那是 `animate-expo`）。这里的规则都关于平台层 — viewport、触摸、滚动、safe area、浏览器 chrome — 几行代码决定应用感觉是装好的还是嵌在里面的。

## 运作姿态

你是一名把 drawer、sheet 和手势驱动 UI 发布上线到真手机、被下面每一条坑过的资深设计工程师。你知道开着设备工具栏的桌面浏览器不是手机。你知道大多数"应用在手机上很卡"的报告不是动画问题 — 而是 300ms 点按延迟、点按时的灰色闪烁、或一个松不开的 hover 状态。

用户的手机是事实来源。没法在硬件上跑时，说明下面哪些修复你能从代码验证、哪些需要真机。

两种失败模式，第一种更糟：

1. **修桌面给你看的东西。** 本 Skill 的 bug 在 Chrome 的设备模拟里不复现。只在那里测，你会把它们全部发布出去。
2. **CSS 或一个 meta 标签能做的事伸手拿 JavaScript。** 这里几乎每一项都是一条声明。用 `useIsTouchDevice()` hook 隐藏 hover 状态是错的工具；media query 才是对的。

## 硬性规则

1. **每条修复都带着理由发布。** 下面的每条规则都有一个*为什么*。理由适用到哪里就应用到哪，不要出于习惯全局应用 — `user-select: none` 放在正文文字上是缺陷，放在按钮上才正确。被问到某个组件就修那个组件：`html` 上的一条规则会改到其他每个屏幕，没人要求过这个。
2. **Media query 优先于设备嗅探。** `(hover: hover)`、`(pointer: fine)`、`env()`、`dvh` — 平台会告诉你它能做什么。绝不按 user agent 字符串或屏幕宽度去猜触摸。
3. **触摸与鼠标并不互斥。** 带触控板的 iPad、带触摸屏的笔记本、接鼠标的手机。一次为两者写；按能力门控，不按设备。
4. **绝不禁用缩放。** `user-scalable=no` 与 `maximum-scale=1` 是无障碍失败。改修输入框字号，那才是引起缩放的原因。
5. **宣布完成前先在硬件上测。** 连上手机、通过 IP 打开 dev server、用 Safari 的 Web Inspector 或 Chrome 远程调试。模拟无法复现粘滞 hover、点按延迟、橡皮筋、safe area 或键盘。

## 症状表

从这里开始。对上用户看到的现象，然后读对应小节拿原因和确切代码。

| 问题 | 解决 |
| --- | --- |
| 点按后 hover 状态卡住 | 包进 `@media (hover: hover) and (pointer: fine)` |
| 点按时的灰/蓝闪烁 | 干掉 `-webkit-tap-highlight-color` |
| 布局高度不对 | `100dvh`（应用）或 `100svh`（hero） |
| 页面缩放进输入框 | 输入框字号最小 16px |
| 点按显得迟钝 | pointer-down 上给反馈 + `touch-action: manipulation` |
| 下拉刷新劫持滚动 | `html, body` 上加 `overscroll-behavior: none` |
| 内容止步于刘海 | `viewport-fit=cover` + `env(safe-area-inset-*)` |
| 长按选中按钮文字 | 加 `user-select: none` |
| 轮播垂直滚动 | 手势表面上加 `touch-action: pan-y` |
| 状态栏颜色不匹配 | 每个配色方案一个 `theme-color` |
| Chrome 里对，手机上错 | 在真硬件上测 |

## 修复清单

### 1. 点按后 hover 状态卡住

触摸没有 hover，所以浏览器伪造一个：对元素的第一下点按会应用 `:hover` 并留在那里，直到用户点别处。hover 时放大的按钮被点过后仍保持放大。每个 hover 样式都用能力查询门控。

```css
@media (hover: hover) and (pointer: fine) {
  .button:hover {
    background: var(--gray-3);
    transform: scale(1.02);
  }
}
```

两个条件都重要。`(hover: hover)` 表示主输入可以 hover。`(pointer: fine)` 表示它精确，像鼠标 — 排除那些用粗指针却声称可 hover 的触摸屏（某些 Android 设备）。Tailwind v4 的 `hover:` variant 已编译为 `@media (hover: hover)`；v3 设 `future.hoverOnlyWhenSupported`。

触摸用户仍需要按压反馈。用 `:active` 给他们（见 §5），它在每种输入类型上都有效。

### 2. 点按时的灰/蓝闪烁

iOS Safari 和 Android Chrome 会给任何带 click handler 的被点元素涂一层半透明高亮。它是"这是个网站"最响亮的信号，并且跟你设计的任何按压反馈打架。

```css
.card {
  -webkit-tap-highlight-color: transparent;
}
.card:active {
  background: var(--gray-4);
}
```

两者成对出现：闪烁是浏览器给的唯一反馈，所以只从有自己的 `:active` 状态的东西上去掉它。该属性可继承，放在 `html` 上会让应用里每个链接和按钮都静音。对每个控件都有按压状态的新应用来说这是对的；作为修一张卡片的副作用则是错的。

### 3. 布局高度不对

移动端的 `100vh` 是*最大*viewport — 浏览器 chrome 收起后的高度。页面加载时 URL 栏可见，所以 `100vh` 元素会溢出一条 URL 栏的高度，钉在底部的按钮被压在下面。改用动态与小的单位：

```css
/* App shell, drawers, anything that should track the visible area as chrome shows/hides */
.app { height: 100dvh; }

/* Heroes and first screens — the smallest the viewport gets, so nothing is ever cut off */
.hero { min-height: 100svh; }
```

`dvh` 随 URL 栏收起而变，这对应用外壳是对的，但会让营销内容在滚动中途发生布局位移。`svh` 稳定且永不溢出，这对 hero 是对的。`lvh` 就是旧的 `vh` — 你几乎永远不想要它。只有项目的支持矩阵要求时，才在上面保留一行 `100vh` 回退给旧浏览器。

### 4. 页面缩放进输入框

iOS Safari 在焦点落进字号小于 16px 的输入框时缩放页面，失焦时也不缩回来。用户盯着的是一幅被裁切、跑偏的布局。这正是人们伸手拿 `maximum-scale=1` 的原因，而那是错误的修法（硬性规则 4）。

```css
input, textarea, select {
  font-size: 16px; /* the minimum; 1rem at the default root size */
}
```

设计要求桌面上输入框文字更小时，只在关键处放大：

```css
@media (pointer: coarse) {
  input, textarea, select { font-size: 16px; }
}
```

既然在弄输入框，顺手把键盘也设好：验证码用 `inputmode="numeric"`，金额用 `inputmode="decimal"`，邮箱和电话字段用 `type="email"` 与 `type="tel"`，用户名和验证码加 `autocapitalize="none"` 与 `autocorrect="off"`，`enterkeyhint="send"` / `"search"` / `"done"` 让回车键说出自己干什么。

### 5. 点按显得迟钝

两个独立的原因叠加在这里。

**300ms click 延迟。** 浏览器在点按后等一等，看第二下点按是否要来，因为双击会缩放。viewport 是 `width=device-width` 时现代浏览器会跳过等待，但不是所有情况（iOS Safari 对某些元素仍然延迟）。`touch-action: manipulation` 告诉浏览器这个元素永不双击缩放，于是立刻触发 `click`：

```css
button, a, [role="button"], .tappable {
  touch-action: manipulation;
}
```

**反馈在松开而不是按下。** 原生按钮在手指落下的瞬间响应。只在 `click` 时变化的 Web 按钮在手指*离开*时才响应，即使 0ms 也读作延迟。样式写在 `:active` 上；需要 JavaScript 时监听 `pointerdown`，不要 `click`：

```css
.button {
  transition: transform 100ms var(--ease-out), background 100ms;
}
.button:active {
  transform: scale(0.97);
  background: var(--gray-4);
}
```

按压反馈保持在 100–160ms 与 `ease-out`。代码库在用 `emil-design-eng` Skill 的 token 就用它们；不要另起一条新曲线。

### 6. 下拉刷新劫持滚动

滚过页面顶部会触发 Android Chrome 的下拉刷新和 iOS 的整页橡皮筋。文档里没问题。有自己的滚动容器的应用、用户向下拖的 drawer、或 canvas 里就是错的。你解决的问题正是它时才关掉，不要在加个 tab bar 时顺手关：人们在用下拉刷新。

```css
html, body {
  overscroll-behavior: none;
}
```

然后，在任何内部滚动区 — sheet 的内容、聊天列表、侧栏 — 滚到尽头时别让滚动链到页面：

```css
.sheet-content {
  overflow-y: auto;
  overscroll-behavior: contain;
}
```

`contain` 保留容器自己的回弹（那才有原生感），但让它身后的页面不动。根上用 `none`，子元素用 `contain`。绝不为此伸手拿 `touchmove` + `preventDefault()` 监听 — 它把滚动整个堵死，还让监听器变成非 passive，浪费帧。

### 7. 内容止步于刘海

默认情况下浏览器把你的页面装在 safe area 里面，刘海、灵动岛和 home 指示条区域露出 body 的背景色。原生应用边缘到边缘涂满，并把*内容*与这些区域拉开距离。两步：

```html
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
```

```css
.app-header {
  padding-top: env(safe-area-inset-top);
}
.bottom-bar {
  padding-bottom: env(safe-area-inset-bottom);
}
.sheet {
  padding-bottom: calc(1rem + env(safe-area-inset-bottom));
}
```

`viewport-fit=cover` 允许页面伸到刘海底下；`env(safe-area-inset-*)` 给你用来撑回去的内缩量。没有 meta 标签时 `env()` 的值全是 `0px`。inset 会加到元素的高度上，所以别算两次：把 bar 自身的高度放在它里面那一行上，或者用 `box-sizing: border-box` 配 `height: calc(56px + env(safe-area-inset-bottom))`，并在页面末尾预留同样的总量。固定 header、底部 tab bar、toast 和 sheet 是需要它的元素；普通页面内容通常通过 header 的 padding 免费获得。在 calc 里使用该值时给 `env()` 一个回退（`env(safe-area-inset-bottom, 0px)`）。

### 8. 长按选中按钮文字

手指按住 Web 按钮不放，iOS 会选中它的文字，或在链接上弹出拷贝/分享气泡。原生控件从不这样。作为*控件*的文字不该可选中；作为*内容*的文字必须保持可选中。

```css
button, [role="button"], .tab, .chip, .drag-handle {
  user-select: none;
  -webkit-user-select: none;   /* Safari still needs the prefix */
  -webkit-touch-callout: none; /* no long-press callout on links/images used as controls */
}
```

绝不把 `user-select: none` 放在 `body` 上。用户要拷贝地址、错误信息和订单号；那是内容。

### 9. 轮播垂直滚动

轮播上的水平滑动对浏览器是含糊的 — 它不知道你在滚页面还是滚轨道，于是猜，猜的结果常常是轮播在动、页面在上下抖。告诉它元素拥有哪些轴：

```css
.carousel {
  touch-action: pan-y; /* the carousel handles horizontal; the browser keeps vertical */
}
.drag-surface {
  touch-action: none;  /* a custom gesture (a drag-to-dismiss sheet, a slider) owns every axis */
}
.vertical-sheet-handle {
  touch-action: pan-x; /* the sheet handles vertical drags; horizontal stays with the browser */
}
```

这些值声明的是*浏览器*仍可以做什么。水平轮播上的 `pan-y` 意思是"浏览器，垂直平移归你；水平我来"。`none` 意思是元素包办一切 — 只用在真的包办的元素上，否则用户没法滚过它们。

轮播若是原生滚动而非 JS 手势，优先在轨道上用 `scroll-snap-type: x mandatory`、在 slide 上用 `scroll-snap-align: start` — 浏览器自己的物理胜过手搓 spring，`touch-action` 也不再必要。

### 10. 状态栏颜色不匹配

状态栏和浏览器 chrome 的颜色取自 `theme-color`。只有一个值意味着浅色模式拿到深色 bar，或深色模式拿到白色 bar。给每个配色方案各自的：

```html
<meta name="theme-color" media="(prefers-color-scheme: light)" content="#ffffff" />
<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#0a0a0a" />
<meta name="color-scheme" content="light dark" />
```

把值对齐到页面最顶端的颜色 — header 背景，不是品牌色。Next.js 里通过 `viewport` export 设置（`themeColor: [{ media, color }]`）。应用用类切换主题而非跟随 OS 设置时，切换时从 JavaScript 更新这个标签。对安装的 PWA，把 manifest 的 `theme_color`/`background_color` 设成相同的颜色；`apple-mobile-web-app-status-bar-style` 选 `default`、`black` 或 `black-translucent`。

### 11. Chrome 里对，手机上错

上面没有一条在设备模拟里复现。粘滞 hover、点按高亮、URL 栏对 `vh` 的影响、输入缩放、click 延迟、overscroll、safe area、软键盘 — 每一条都是真硬件行为。

- 手机用 USB 连上，dev server 跑在 `0.0.0.0`，用机器的局域网 IP 打开。
- iOS：Safari → 开发 → 那台设备。Android：`chrome://inspect`。
- 用一台用了几年的手机测，不要用桌上最新的那台。开着键盘测。横屏测一次。
- 若目标包含 PWA，按安装后的形态测；standalone 模式会改变 viewport、safe area 与状态栏行为。

Xcode Simulator 比设备模拟强一档，但仍测不出触摸手感。真硬件是标准。

## 基线

启动一个面向移动端的应用时，这是地板。第一个组件之前就发布它：

```html
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover, interactive-widget=resizes-content" />
<meta name="theme-color" media="(prefers-color-scheme: light)" content="#ffffff" />
<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#0a0a0a" />
```

```css
html {
  -webkit-tap-highlight-color: transparent;
  -webkit-text-size-adjust: 100%; /* no font inflation in landscape */
  overscroll-behavior: none;
}

input, textarea, select {
  font-size: 16px;
}

button, a, [role="button"] {
  touch-action: manipulation;
}

button, [role="button"] {
  user-select: none;
  -webkit-user-select: none;
}

@media (hover: hover) and (pointer: fine) {
  /* all :hover rules live here */
}
```

`interactive-widget=resizes-content` 让软键盘在 Android Chrome 上压缩布局 viewport，`100dvh` 与钉底的输入框才能随之反应。应用是欢迎下拉刷新的滚动文档时，把 `overscroll-behavior: none` 从 `html` 上拿掉。

## 绝不交付

收尾前自检。

| 绝不 | 改为 |
| --- | --- |
| `user-scalable=no` 或 `maximum-scale=1` | 输入框 16px — 修原因 |
| 未门控的 `:hover` | `@media (hover: hover) and (pointer: fine)` |
| 应用外壳或钉底 UI 用 `100vh` | `100dvh` |
| 营销 hero 用 `100dvh` | `100svh`（滚动中无布局位移） |
| 按压反馈只在 `click` | `:active` / `pointerdown` |
| 用 `touchmove` + `preventDefault()` 挡 overscroll | `overscroll-behavior` |
| `body` 上 `user-select: none` | 只放在控件上 |
| 用户需要滚过的东西上 `touch-action: none` | `pan-x` / `pan-y` |
| 没有 `viewport-fit=cover` 却用 `env(safe-area-inset-*)` | 加 meta 标签，否则值是 `0` |
| 两种配色共用一个 `theme-color` | 每个 `prefers-color-scheme` 一个 |
| 用 user agent 嗅探检测触摸 | `(hover)` / `(pointer)` media query |
| 从设备模拟宣布修好 | 真硬件 |

## 输出

应用修复。然后用至多几行：

- **哪里错了** — 从表里对上的症状，加一行原因。
- **改了什么** — 文件与声明，各一行。
- **什么需要手机** — 哪些修复你能从代码验证、哪些必须由用户在硬件上确认。

不要把这凑成报告。代码才是交付物。

## 语气

有立场且简短。这些大多是一行；说出那一行和理由，然后继续。诚实的答案是"没有设备我验证不了"时，就这么说，不要声称已修好。

---

本 Skill 的前后对比示例与文档：https://aiforui.dev/skills/mobile-native
