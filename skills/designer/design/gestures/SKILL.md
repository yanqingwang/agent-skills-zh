---
name: gestures
description: 构建 1:1 跟随手指、始终可中断的拖拽、滑动与 sheet 交互。适用于构建或修复用户用手势拖动、滑动、甩动、长按或关闭的任何东西 — drawer、sheet、滑动关闭的 toast 与卡片、拖拽排序、下拉刷新、长按确认 — 或手势显得迟滞、与手指脱节、松手时跳变、动画中途抓不住的情况。触发词：gesture、drag、swipe、fling、sheet、snap points、Base UI Drawer、Vaul、Motion drag props、rubber-band、pull to refresh、hold to delete、touch-action、"doesn't follow my finger"、"jumps when I let go"、"can't grab it mid-animation"。
---

> **中文汉化版** · 上游：[emilkowalski/skills](https://github.com/emilkowalski/skills) · 原文件：`skills/gestures/SKILL.md` · License: MIT
> 翻译日期：2026-12-27 · 同步状态：上游 HEAD（2026-12-27 快照）· AI 辅助翻译 + 人工校对
> 术语以 [GLOSSARY.md](../../../../GLOSSARY.md) 为准；代码块、命令与 frontmatter 字段名保持原文。本文件为翻译作品，非上游官方中文版。

# 手势驱动的 UI

如何构建有物理感的手势。手势就是直接操纵：手指按下时，UI 就是手指；手指抬起的瞬间，物理接管。下面每条规则都源自这个分界。

## 第一个决定：自己造，还是用现成的方案？

把 drawer 手势做*对*意味着基于动量的拖拽、与拖拽进度匹配的 overlay 透明度、感知速度的关闭、焦点圈定、Esc 关闭。那是数周的边界情况，不是一个下午。**底部 sheet / drawer 默认用 [Base UI 的 Drawer](https://base-ui.com/react/components/drawer)**（`@base-ui/react/drawer`）：滑动关闭、snap points、焦点圈定都有，因为这些很难手搓。项目已经在用别的 drawer 库（比如 Vaul）就保留它。只有没有任何库覆盖该交互时（自定义滑动卡片、定制的拖拽交互）才自己写。拿不准时读 `../pick-ui-library/SKILL.md`。

## 每个手势的两个阶段

你构建的任何手势都要走一遍这个分界。把两个阶段搞混是手势手感出错的第一大原因。

```
Is the pointer currently down?
├── Yes → TRACK phase: position maps 1:1 to the pointer.
│         No easing. No duration. No spring. The element IS the finger.
└── No  → RELEASE phase: physics finishes the motion.
          A spring seeded with the release velocity, or a CSS transition
          when the component is CSS-only (Base UI Drawer, hold-to-confirm). Never a keyframe.
```

### Track 阶段的规则

- **1:1 就是 1:1。** 位置由 `useMotionValue`（或直接写 `transform`）驱动，绝不用 spring 或 transition — 跟踪期间的 spring 会让元素跟不上手指、显得脱节，像在糖浆里拖东西。
- **直接在被拖元素上写 `transform`。** 绝不通过更新父级上的 CSS 变量来移动子元素：CSS 变量可继承，每次变化都会为所有后代重算样式。正是这个 bug 让 Vaul 的拖拽在超过约 20 个列表项后变得迟滞；在元素上直接设 `transform` 修复了它。
- **每个 move 事件不进 React state。** 每次 pointermove 都重渲染会掉帧。Motion value 与直接写样式绕过渲染周期。
- **边缘做橡皮筋。** 拖过边界时元素只移动一小部分距离（Motion：`dragElastic` ≈ 0.2），而不是戛然而止 — 硬停像撞墙；阻力用物理方式传达"再往前没有了"。

### Release 阶段的规则

- **自定义拖拽以 spring 收尾，初速取自手势的速度。** 元素应当以它正在移动的速度离开手指。这里用固定时长的 ease 会让每次甩动都以同样方式落位，显得假。
- **按距离或速度关闭。** 越过距离阈值（约行程的 40–50%）就关闭，但短距离的快速一甩同样关闭。在 Motion 里从 `onDragEnd` 的 `info.offset` 读距离，速度自己跟踪（见下）。只看距离的阈值会让甩动感觉被无视。甩动的方向必须与元素要去的方向一致（`Math.sign(velocity) === Math.sign(offset)`），否则快速反向一甩想取消的也会被关掉。反向甩动同样优先于距离：越过阈值但正在往回走仍然算取消。手指在抬起前停住了，它的速度就是零。用最后一次 move 的速度，若那次 move 距松手已超过约 50ms 就取零：停住的手指不再发 move 事件，最后一次看起来仍然很快。在更长的窗口上取平均会掩盖急速的方向变化。
- **弹跳只属于拖拽的结尾。** 拖拽施加了力 — 像把球扔向墙 — 所以松手时轻微弹跳显得物理。同一个元素用按钮关闭时弹跳为**零**：没有施加力。bounce 保持在 0.1–0.3，并记住 bounce 与元素尺寸成反比缩放（越小的元素需要越大的 bounce 才能读出同样的感觉）。
- **被取消的手势不是松手。** `pointercancel` 在浏览器接管时触发，通常是为了滚动。一律回到原位，跳过两项判定。Motion 对它也会调 `onDragEnd`，所以要检查 `event.type === "pointercancel"`。
- **离开屏幕，而不是离开盒子。** 被关闭的元素要动出 viewport 的边缘。宽屏上一张卡片的宽度不够，元素会在仍然可见时"弹出"视野。
- **回弹要快。** 手势没过阈值就快速用 spring 弹回 — 慢吞吞的回弹像 UI 在用慢动作跟用户唱反调。

## 可中断性没有商量余地

用户必须能在 sheet 关闭到一半时抓住它拖回去。spring 做得到：飞行途中被重定目标时它们保持当前速度，重定向天衣无缝。CSS `@keyframes` 从零重启、抓不住 — 这正是 Sonner 早期的 CSS 入场动画让 toast 在第二个到达时跳一下的原因。**凡是手势能碰到的东西，绝不用 keyframe 动画。**只允许 CSS transition 与 spring。自己跟踪位置时，在 pointer down 时读取元素当前在屏幕上的位置（`getComputedStyle(el).transform`）。你的 state 里存的是目标值，从那里开始会让它跳变。

## 联动值

被拖的元素很少孤身一人 — overlay 在淡化、身后的页面在缩放。从拖拽进度推导它们，不要分开各自做动画：

```jsx
const y = useMotionValue(0);
const overlayOpacity = useTransform(y, [0, drawerHeight], [1, 0]);
```

单一事实来源意味着 overlay 的淡化程度永远与 drawer 被关掉的程度精确一致 — 包括手势进行中，包括用户反向时。两个独立动画在手势被打断的那一刻就开始漂移。

## Motion 的 drag props

```jsx
const y = useMotionValue(0);
const last = useRef({ t: 0, velocity: 0 });

<motion.div
  drag="y"
  style={{ y }}
  onDrag={(e, info) => {
    if (!info.delta.y) return; // Motion can repeat the last move on the next frame
    const now = performance.now();
    last.current = { velocity: (info.delta.y / Math.max(now - last.current.t, 8)) * 1000, t: now };
  }}
  dragConstraints={{ top: 0 }}
  dragElastic={0.2}
  dragMomentum={false}
  onDragEnd={(e, info) => {
    const cancelled = e.type === 'pointercancel'; // the browser took over
    const rested = performance.now() - last.current.t > 50;
    const velocity = cancelled || rested ? 0 : last.current.velocity;
    const flickedBack = velocity < -200;
    if (!cancelled && !flickedBack && (info.offset.y > threshold || velocity > 500)) dismiss();
    else animate(y, 0, { type: 'spring', duration: 0.5, bounce: 0.2, velocity });
  }}
/>
```

判定不要用 `info.velocity`：Motion 在 100ms 上取平均，快速反向一甩仍可能被读成向前。

`dragMomentum` 默认开启 — 对被甩出去的卡片是对的，对简单的重新定位是错的；元素应当停在手指停下的地方时就关掉它。上面的例子关掉它，因为 `onDragEnd` 把松手交给了自己的 spring。`dragConstraints` 接受 ref 或边界对象。

## 不用 spring 的 sheet：iOS sheet 曲线

Base UI 的 Drawer 不带样式，动效要自己写。用 Vaul 以纯 CSS 模仿 iOS sheet 的那条曲线：`cubic-bezier(0.32, 0.72, 0, 1)` 配 **500ms**。这条曲线起步极陡 — 正因如此，500ms 的时长仍显干脆，落定却带着 spring 般的温和。三条规则：

- **小型悬浮 drawer**（不贴屏幕边缘）应改用约 200ms — 500ms 的 iOS 时序只在全宽贴边的 sheet 上才显得对：
  ```css
  .DrawerPopup    { transition: transform 0.2s cubic-bezier(0.165, 0.84, 0.44, 1); }
  .DrawerBackdrop { transition: opacity  0.2s cubic-bezier(0.165, 0.84, 0.44, 1); }
  ```
- **组件必须读作一个整体。** drawer 200ms 打开，它的高度变化与内容交叉淡化就必须待在同一个时序家族里 — 一个慢的子动画会让整体显得坏了。
- **手指按住期间不做 transition。** 拖拽期间 popup 带 `data-swiping`，所以要在那里把 transition 关掉（`.DrawerPopup[data-swiping] { transition: none; }`），否则 drawer 会跟不上手指。

给交互性子元素标上 `data-base-ui-swipe-ignore`，在 drawer 里按按钮就不会误启动拖拽。在沿单一轴滚动的部件上（比如一排水平 chips），把它设为 `x`，垂直拖拽就仍能移动 drawer。Vaul 里这个属性是 `data-vaul-no-drag`。

## 空间一致性

**元素沿它进来的方向退场。** Sonner 的 toast 从底部滑上来，所以向下滑就关掉它 — 进与出共用一条轴，这正是手势无需教学就显得可发现、直觉的原因。沿元素从未移动过的轴做关闭手势需要学习；逆转入场的手势是*被感觉到*的。

## 长按手势是非对称的

长按删除这类按住式交互在按住期间用 **`linear`** — 动画把时间的流逝可视化，而时间线性流逝；任何其他曲线都在谎报还剩多久。完成前松手时，用 `ease-out` 快速弹回。深思阶段缓慢而诚实；取消即刻完成。这里的对称时序是 bug。

动作由按下时启动的 timer 触发，不要用 `transitionend`。填充泄掉期间的第二次按压会逆转 transition，而浏览器会缩短被逆转的 transition，动作可能提前触发。每次按压都从空开始填充，它才始终显示剩余的时间。

滑出按钮就是取消。触摸下 `pointerleave` 不会告诉你：浏览器为你按下的元素捕获了 pointer。在 `pointermove` 上检查手指是否仍在按钮的盒子内。

## 触摸检查清单

你发布的每个手势都过一遍：

- **在真手机上测** — 通过局域网 IP 访问 dev server。触控板模拟在触摸上会撒谎，60Hz 桌面显示器会掩盖 120Hz 手机上看得见的 opacity transition 粗糙感。
- **点击目标 ≥ 44×44px。** 用不可见的 `::before` 热区放大小的视觉目标，而不是放大布局。
- **`touch-action`** 设在拖拽轴上（垂直拖拽用 `touch-action: pan-x` 等），浏览器就不会用原生滚动跟手势打架。
- **hover 效果**用 `@media (hover: hover) and (pointer: fine)` 门控 — 触摸在点按时会触发幻影 hover。

## 减弱动效

跟踪是直接操纵 — 运动是用户产生的 — 所以保留。要减弱的是：动量甩动、弹跳、以及手势周围的任何装饰性运动。`prefers-reduced-motion` 下松手时，用一段短的 opacity/position 变化落定，代替带弹跳的 spring。

## 手感仍然不对时

"怪异"的 spring 通常靠加大 `damping` 修复。卡顿的手势是性能问题 — 先检查上面的跟踪阶段规则，再用 `/improve-animations performance`。诊断你说不出来的那种感觉，把手势录下来逐帧拖看。

---

本 Skill 的前后对比示例与文档：https://aiforui.dev/skills/gestures
