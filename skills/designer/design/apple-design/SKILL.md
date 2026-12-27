---
name: apple-design
description: Apple 的界面设计方法与流畅、带物理感的动效，已翻译到 Web 平台。适用于构建或评审：手势驱动的 UI、spring 动画、拖拽/滑动/sheet 交互、动量与可中断过渡、半透明材质与纵深、排版（optical sizing、tracking、leading）、减弱动效，或 Apple 风格界面背后的设计基础（反馈、空间一致性、克制）。
---

> **中文汉化版** · 上游：[emilkowalski/skills](https://github.com/emilkowalski/skills) · 原文件：`skills/apple-design/SKILL.md` · License: MIT
> 翻译日期：2026-12-27 · 同步状态：上游 HEAD（2026-12-27 快照）· AI 辅助翻译 + 人工校对
> 术语以 [GLOSSARY.md](../../../../GLOSSARY.md) 为准；代码块、命令与 frontmatter 字段名保持原文。本文件为翻译作品，非上游官方中文版。

# Apple 设计

## 初始回应

如果用户单独运行本 Skill、没有附带请求，只回应以下内容：

> 我已准备好帮你在 Web 上构建流畅的 Apple 风格界面，我的知识来自 Apple 的 WWDC 设计演讲，已翻译到 Web。

否则直接开始处理请求。

Apple 如何构建不再像电脑、开始像你身体延伸的界面。这些知识来自 Apple 的 WWDC 设计演讲 — 主要是 *Designing Fluid Interfaces*（WWDC 2018）— 蒸馏并翻译到 Web 平台（CSS、Pointer Events、`requestAnimationFrame`、Motion/Framer Motion 这类 spring 库）。

贯穿始终的一条线：**当运动从当前屏幕值出发、继承用户的速度、把动量向前投影、并能在任何瞬间被抓取和反转时，界面才显得有生命。**spring 是让这一切变得自然的工具，因为它天然可中断、感知速度。

## 核心理念

> "当我们让界面与我们的思考和移动方式对齐时，神奇的事情发生了 — 它不再像一台电脑，开始像我们自身无缝的延伸。"

界面流畅，是当它像物理世界那样行事：东西即刻响应、连续移动、带着动量、在边界处受阻、并能在运动中途被改向。下面的一切都是逼近它的方法。

Apple 把设计视为服务四种人类需求：**安全/可预测、理解、成就、愉悦。**这里的每条规则都服务于其中之一。

## 1. 响应 — 消灭延迟

延迟一出现，直接感就"断崖式下跌"。响应是其余一切赖以建造的地基。

- **在 pointer-down 响应，而不是松开时。** 按下的瞬间就高亮按钮。等 `click`/touch-up 才给反馈显得死气沉沉。
- **对每一点延迟保持警惕。** 审计 debounce、人为 timer、transition 等待、以及约 300ms 的点按延迟。输入路径上任何非必需的东西都是回归。
- **反馈必须在交互*进行中*持续，而不只在结尾。** 对拖拽、滑块或 drawer，全程让 UI 与 pointer 1:1 同步 — 绝不只在手势完成时才动。

```css
/* Feedback lives on the press, and it's instant */
.button:active {
  transform: scale(0.97);
  transition: transform 100ms ease-out;
}
```

## 2. 直接操纵 — 1:1 跟踪

> "触摸与内容应当一起移动。"

用户拖动某个东西时，它必须粘在手指上 — 并尊重*他们抓住的位置*的偏移。抓住时吸附到元素中心会立刻打破幻觉。

- 用 Pointer Events 配 `setPointerCapture`，pointer 离开元素边界时跟踪仍然继续。
- 跟踪一小段**速度/位置历史**（最近几次 `pointermove` 事件），而不只是当前点 — 松手时你需要速度。

```js
el.addEventListener('pointerdown', (e) => {
  el.setPointerCapture(e.pointerId);
  const grabOffset = e.clientY - el.getBoundingClientRect().top; // respect where they grabbed
  // ...track position + timestamp history for velocity
});
```

## 3. 可中断性 — 最重要的单一原则

> "想法与手势并行发生。"

每个动画都必须能在任何时刻被中断和改向。用户必须能抓住飞行中的元素并反转它，而不必等动画播完。用户再次抓住的正在关闭的 modal 应当跟随手指 — 而不是先关完再重开。

- **绝不在过渡期间锁死输入。**
- **永远从*呈现*（当前）值开始动画，绝不从目标值。** 被打断时，读取元素当前在屏幕上的 live transform，从那里开始新动画。从逻辑值/目标值开始会造成可见的跳变。
- **手势驱动的东西避免用 CSS transition 和 `@keyframes`** — 它们没法在飞行途中被平滑抓住并反转。spring 默认从当前值开始动画，这正是中断所需要的。
- **手势反转时混合速度 — 不要硬切。** 在反转点上用一个动画替换另一个会造成速度不连续，一堵"砖墙"。在重定目标时携带速度的 spring 库可以避免。（iOS 的 *additive animations* 原生就是这么做的；Web 上选择能从当前速度重定目标的 spring 库。）
- **把 2D 运动分解成独立的 X 与 Y spring。** X 与 Y 速度不同时，作用在 2D 距离上的单个 spring 会失步。

## 4. 行为优先于动画 — 用 spring

> "把动画想成你与物体之间的对话，而不是界面规定好的东西。"

预先编排、固定时长的动画无法响应新输入。spring 可以 — 新输入只是改变目标，运动保持连续。凡是用户能碰的东西都用 spring。

Apple 刻意用两个对设计者友好的参数取代了物理三元组（mass/stiffness/damping）。用它们思考：

- **阻尼比** — 控制 overshoot。`1.0` = 临界阻尼，无弹跳，平滑落定。`< 1.0` = 会 overshoot 并振荡。越低越弹。
- **Response** — 值多快到达目标，以秒计。越低越干脆。**这不是"时长"** — spring 没有固定时长；落定时间从参数中涌现。

**默认值：**

- 大多数 UI 从**阻尼 `1.0`**（临界阻尼）起步 — 优雅且不抢注意力。
- 加弹跳（**阻尼约 `0.8`**）**只在手势本身带着动量时**（一甩、一扔、拖拽松手）。刚淡入的菜单上 overshoot 显得错；你甩出去的卡片上 overshoot 显得对。

**Apple 实际发布的取值：**

| 交互 | 阻尼 | Response |
| --- | --- | --- |
| 移动 / 重新定位（如 PiP） | `1.0` | `0.4` |
| 旋转 | `0.8` | `0.4` |
| Drawer / sheet | `0.8` | `0.3` |

**Web 对应（Motion / Framer Motion）：**`bounce` + `duration` 的 spring API 与 Apple 的阻尼 + response 紧密对应。稳妥的家法是默认处处用 `bounce: 0` 的 spring（Motion 的 `damping` 是物理系数，不是 Apple 的阻尼比）；bounce 留给动量驱动的物理交互。

```js
import { animate } from 'motion';

// Critically damped default (no overshoot)
animate(el, { y: 0 }, { type: 'spring', bounce: 0, duration: 0.4 });

// Momentum interaction — a little bounce, only because a flick preceded it
animate(el, { y: target }, { type: 'spring', bounce: 0.2, duration: 0.4 });
```

## 5. 速度交接 — 拖拽与动画之间的接缝

手势结束时，动画必须**以手指的精确速度继续**，拖拽与动画之间才没有可见接缝。这是最能区分"流畅"与"还行"的细节。

把 pointer 松开时的速度作为 spring 的初始速度传入。有些 spring API 要**相对**速度 — 用到目标的剩余距离归一化：

```
relativeVelocity = gestureVelocity / (targetValue − currentValue)
```

例：元素在 `y=50`，目标 `y=150`（还差 100px），手指以 50px/s 移动 → spring 初始速度 = `50 / 100 = 0.5`。Framer Motion / Motion 直接接受绝对 px/s 速度（`velocity` 选项），所以通常直接给原始值。

## 6. 动量投影 — 动到手势*要去*的地方

> "拿一个小的输入，做出大的输出。"

不要从*松手点*吸附到最近的边界。用速度**投影静止位置** — 与滚动减速完全一样 — 然后吸附到离投影点最近的目标。一甩感觉像把元素扔出去，靠的就是这个。

Apple 的精确投影函数（出自 *Designing Fluid Interfaces* 示例代码）：

```js
// decelerationRate ≈ 0.998 for normal scroll feel; 0.99 for snappier
function project(initialVelocity /* px/s */, decelerationRate = 0.998) {
  return (initialVelocity / 1000) * decelerationRate / (1 - decelerationRate);
}

const projectedEndpoint = currentPosition + project(releaseVelocity);
const target = nearestSnapPoint(projectedEndpoint);   // choose target from the projection
animateSpringTo(target, { velocity: releaseVelocity }); // then hand off velocity (§5)
```

注意：物理教科书上的 `v²/(2·decel)` *不是* Apple 实际发布的 — 用上面的指数衰减形式。这是优秀的 bottom sheet 与轮播（Vaul、Embla）的标准行为。

## 7. 空间一致性 — 对称的路径、锚定的原点

> "如果一个东西从某个方向消失，我们期待它从来的地方再出现。"

- **沿同一路径进与出。** 从右侧滑入的面板必须向右侧关闭。右进 / 底出显得脱节且令人困惑。
- **把交互锚定在它的源头。** menu、popover 或 sheet 应当从触发它的元素处出现 — 把 `transform-origin` 设为触发点，按钮与内容之间的空间关系才明显。（与 popover 从触发点而非中心缩放是同一个原点感知要点。）

## 8. 朝手势的方向给出预示

人类从轨迹预测最终状态。中间运动应当预告事物去向 — 控制中心的模块"朝着你的手指向上、向外生长"。让中间帧指向结果，而不是盲目插值过去。

## 9. 橡皮筋 — 柔软的边界

在边缘处渐进受阻，而不是硬停。硬停读作"冻住了"；持续的阻力读作"有响应，但这里再往前没有了"。施加随拖过边界的距离增加而增强的阻尼。

```js
// The further past the bound, the less the element follows — real things slow before they stop
function rubberband(overshoot, dimension, constant = 0.55) {
  return (overshoot * dimension * constant) / (dimension + constant * Math.abs(overshoot));
}
```

## 10. 手势设计细节（"手感"清单）

- **点按：** touch-*down* 时高亮（即刻），touch-*up* 时提交。在目标周围加约 10px 的迟滞/热区 padding，并允许拖远再拖回取消。
- **拖拽/滑动：** 先要求一个小的移动阈值（迟滞，约 10px）再确定方向，然后 1:1 跟踪。
- **从第一次移动起并行检测所有可能的手势**，意图一清晰就果断取消落选者。避免只报告*最终*状态的识别器（`swipeleft` 这类事件）— 它们丢掉了反馈所需的连续跟踪。
- **把消歧延迟降到最小。** 双击检测不可避免地延迟单击；只在真正存在双击的地方付这个代价。

## 11. 帧级流畅

流畅关乎*帧里装了什么*，而不只是帧率。

- 对非常快的运动，细微的**运动模糊/拉伸**能编码速度，比生硬锐利的一条道读起来更好。
- `requestAnimationFrame` 是 Web 上与显示器同步的时钟（Apple 用 `CADisplayLink`）。只动画对合成器友好的属性 — `transform` 与 `opacity` — 并且只有在实测到位移或掉帧后才加 `will-change`（见 `/improve-animations performance`）。

## 12. 材质与纵深 — 半透明传达层级

Apple 把半透明材质用作悬浮的功能层，带来结构而不抢焦点。Web 上用 `backdrop-filter` 近似。

- **把导航/工具栏/sheet 建成半透明层**（`backdrop-filter: blur()` + 半透明背景），内容从底下滚过 — 而不是占据固定条带的实心 bar。
- **材质的重量编码层级：**更深/更重的材质分隔结构区域（侧栏）；更轻的材质把注意力引向交互元素（按钮）。**绝不把浅色半透明表面叠在另一个之上** — 可读性崩塌。
- **更大的表面应当读起来更厚：**比小 chip 更强的 blur + 更深的阴影。考虑随上下文变化的阴影 — 在繁杂/文字内容上更重以求分离，在纯色背景上更轻。
- **调暗以聚焦，分离以保流畅。**模态任务让表面与调暗的 scrim 成对出现，把背景推远/压暗。并行、不阻塞的面板用半透明与偏移而*不*加 scrim，流程不被打断。堆叠的 sheet 逐层调暗并推远每个父层。
- **Vibrancy 让文字在变化的背景上保持可读。**在模糊/半透明表面上，不要用平灰文字 — 用更高对比、略重的字重，以及小幅 letter-spacing 提升。颜色放在实心层上，不要放在半透明前景上。
- **滚动边缘效果，而不是硬分隔线。**sticky header 之下不放 1px 边框，而是在内容与悬浮 chrome 相接处淡入一小段 blur/渐变 mask — 且只在悬浮 UI 真正压住内容的地方。
- **材质化登场，不只是淡入。**对玻璃/blur 表面，进出时把 blur 半径与 scale 一起动画，表面才读作一块真实材质的到来，而不是一次平淡的 opacity 淡入。

```css
.toolbar {
  background: rgba(255, 255, 255, 0.6);
  backdrop-filter: blur(20px) saturate(180%);
  border-top: 1px solid rgba(255, 255, 255, 0.4); /* bright top edge = light catching the material */
}
```

## 13. 多模态反馈 — 运动 + 声音 + 触觉

组合多种感官的三条规则（出自 *Designing Audio-Haptic Experiences*）：

1. **因果** — 什么引起了反馈必须一目了然。在实际的因果事件上触发（开关翻转、条目归位弹定），并让它的性格与动作的物理性匹配。
2. **和声** — 视觉、声音与触觉必须在**同一帧**触发。它们之间的延迟摧毁幻觉。别让 CSS transition 拖在音频/触觉（Vibration API）后面。
3. **效用** — 只在值得的地方加反馈。触觉/声音留给有意义的时刻（成功、出错、提交、归位）。反馈过度会训练用户无视所有反馈。

## 14. 减弱动效与无障碍

减弱动效不等于*没有*反馈 — 它意味着更温和的、不刺激前庭的等价物。响应三个独立信号，并做进你的组件里：

- **`prefers-reduced-motion: reduce`** — 用短的 opacity **交叉淡化或静态过渡**替代滑动/spring/视差。去掉弹性/overshoot。保留有助理解的 opacity/颜色变化。
- **`prefers-reduced-transparency: reduce`** — 让半透明表面更磨砂/实心：提高背景 opacity，去掉 blur。
- **`prefers-contrast: more`** — 接近实心的背景，配清晰的对比边框。

另外：避免全 viewport 的移动背景、缓慢的循环振荡（接近 0.2 Hz / 每 5 秒一个周期）、以及突兀的亮度跳变（dark↔light 主题切换加缓动）。大型运动物体移动途中做半透明；大表面大幅重新定位时淡出、落定后再淡入。

```css
@media (prefers-reduced-motion: reduce) {
  .sheet { transition: opacity 200ms ease; transform: none !important; }
}
/* After the light and dark rules, so these win. Set both the surface and its
   text, once per theme, or dark mode ends up with light text on white. */
@media (prefers-reduced-transparency: reduce), (prefers-contrast: more) {
  .toolbar { background: Canvas; color: CanvasText; backdrop-filter: none; }
}
```

`Canvas` 与 `CanvasText` 跟随元素的 `color-scheme`。应用有自己的主题类时，改用那个主题的实心表面与文字 token。两种设置同时开启检查，浅色与深色都要查。

不要给只有浅色版的应用加深色版本。否则工具栏会随系统变暗，而它的文字仍是黑色。

## 15. 排版 — optical sizing、tracking、leading

Apple 设计的字体随尺寸改变形状；同样的纪律适用于 Web。（出自 *The Details of UI Typography*，WWDC 2020。）

- **Tracking（letter-spacing）是随尺寸而定的 — 绝不一个值打天下。**大号 display 文字要*负* tracking（字变大后字母间距显得过开）；小文字要略*正*的 tracking 求可读性。固定的 `letter-spacing` 总在某处出错。标题收紧，正文保持在 `0` 附近。
- **Leading（line-height）与尺寸反向。**大标题紧，正文松。有高 ascender/descender 的文字体系要加大；信息密集的 UI 要收紧。
- **用字重 + 尺寸 + leading 作为一套来构建层级，**而不只靠尺寸。用字重强调 — 它增加存在感而不占更多空间。
- **尊重用户的文字尺寸设置**（Dynamic Type）。布局随文字一起缩放 — 间距用 `rem`/`em`，不用固定 px — 更大的字体才不会破坏布局。
- **先默认用平台系统字体**，再考虑自定义字体；它已自带 optical sizing、tracking 表与可读性调校。要有理由才覆写。

```css
:root { font: 100%/1.5 system-ui, sans-serif; } /* body: system font, comfortable leading */

.display {
  font-size: clamp(2rem, 5vw, 4rem);
  line-height: 1.05;        /* tight leading for large text */
  letter-spacing: -0.02em;  /* negative tracking as it grows */
  font-optical-sizing: auto;
}
```

## 16. 设计基础 — 八项原则

上面的运动与工艺服务于 Apple 的八项设计原则（*Principles of Great Design*，WWDC 2026）。把它们当作你推理时使用的名字：

1. **目的（Purpose）。**带着意图去造；决定*不*做什么。每个功能都在索取用户的时间、注意力与信任 — 这份预算只花在有回报的地方。
2. **掌控（Agency）。**让人保持掌控：提供选择，不强迫单一路径。以宽容兜底 — 失误易于撤销，确认对话框只留给真正破坏性、不可逆的操作（少用；滥用会训练人们无脑点过）。
3. **责任（Responsibility）。**为用户的利益行事。隐私：在合适的时机问、只问必需的、保持透明。安全：预见误用与伤害 — AI 尤其如此（过敏感知的食谱应用绝不能推荐有害成分）。加预览、确认、免责说明；砍掉风险大于价值的功能。
4. **熟悉（Familiarity）。**建立在人们已知的东西上。用既不过于直白也不过于抽象的隐喻（垃圾桶意味着删除），并尊重它们的物理。保持一致：看起来相同的东西必须行为相同、待在相同的位置（macOS 上关闭永远在左上角），人们才能预测接下来发生什么。只有能证明更好的时候才打破熟悉的模式 — 那就去测试，不要假设。
5. **灵活（Flexibility）。**为不同情境、设备与全部能力范围设计。适应平台（iPhone = 快速触摸；桌面 = 带精确指针控制的深度工作流），也适应具体情形。包容地设计（年龄、语言、专业度、无障碍）。没有单一布局适合所有人时，让人个性化 — 重排控件、隐藏用不到的。
6. **简洁 — 不是极简主义。**剥掉不必要的，让核心目的发光；把一切都埋进同一个地方看着极简，实则不简洁。要简明（平实的语言、无行话、更少的步骤）且清晰（用层级 — 顺序、间距、对比 — 让最重要的东西最显眼）。每个元素都要挣得自己的位置；有时*增加*上下文反而简化（显示剩余时间的视频 scrubber）。先展示常见路径，高级选项深入一层。
7. **工艺（Craft）。**对细节毫不妥协的关注建立信任。漂亮的排版、适应明暗的颜色、清晰的图标、以及给出即时自然反馈的响应式动画。没有什么是随机的 — 每个间距、时序与对齐值都是你能为之辩护的刻意选择。抖动的滚动、没对齐的图标、旋转就坏的布局读作敷衍。工艺需要迭代与长情 — 随功能与硬件的变化持续演进设计。
8. **愉悦（Delight）。**是把前七条做对的结果，不是撒在上面的彩带。决定你想让人们感受的情绪（平静、自信、兴奋），并在每个决策中强化它。

服务于这些的战术规则：

- **反馈分四种：**状态、完成、警告、错误。确认有意义的操作，暴露进行中的状态，问题发生前警告，就地校验（不要等提交）。
- **寻路。**每个屏幕都应回答：我在哪？我能去哪？那里有什么？我怎么出去？绝不困住用户。
- **分组与映射。**邻近暗示关系；把控件放在它影响的东西旁边，控件的排布镜像它们改变的东西。需要一个标签才能解释控件时，映射就是弱的。
- **直接、具体的标签胜过安全的泛称。**导航项按内容命名（"Progress"、"Library"），不用含糊的大伞（"Home"）。具体造就可预测。

## 17. 流程

- **交互式地做原型 — 一个可交互的 demo 顶得上"一百万张静态设计"。**你通过构建和把玩来发现界面；能跑的原型还立起一道具体的标尺，防止平庸的最终实现。
- **交互与视觉一起设计。**"你不该说得出哪里是交互的结束、视觉的开始。"动效不是像素完成后再加的一层。
- **与真实的人在真实情境中测试**，并用新鲜的眼光审动效 — 用慢速播放/逐帧回放捕捉全速时看不见的问题。

## 速查表

| 需求 | 技法 | 具体取值 |
| --- | --- | --- |
| 默认 UI spring | 临界阻尼，无 overshoot | `damping 1.0`、`response 0.3–0.4` |
| 动量 / 甩动 spring | 欠阻尼，轻微弹跳 | `damping ~0.8`、`response 0.3–0.4` |
| 手势 → spring 速度 | 交接松手速度 | 若需归一化：`gestureVelocity / (target − current)` |
| 甩动落点 | 投影动量 | `current + (v/1000)·d/(1−d)`，`d ≈ 0.998` |
| 干净地中断 | 从呈现（live）值开始 | 读取屏幕上的 transform |
| 避免反转"砖墙" | 重定目标时携带速度 | 混合速度的 spring |
| 判定反转还是提交 | 吸附到离投影终点最近的点 | 在松手时 |
| 1:1 拖拽 | Pointer Events + capture | 尊重抓取偏移 |
| 反馈 | pointer-down 时、持续 | 绝不只在结尾 |
| 边界 | 橡皮筋，不硬停 | 渐进阻力 |
| 半透明 chrome | `backdrop-filter` 层 | 内容从底下滚过 |
| 文字 tracking | 随尺寸而定，绝不定死 | 大文字收紧（`-0.02em`），正文近 `0` |
| 减弱动效 | 交叉淡化，而非滑动/spring | `@media (prefers-reduced-motion)` |

---

本 Skill 的前后对比示例与文档：https://aiforui.dev/skills/apple-design
