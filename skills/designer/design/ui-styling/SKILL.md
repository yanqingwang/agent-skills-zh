---
name: ui-styling
description: 使用 shadcn/ui 组件（构建于 Radix UI + Tailwind 之上）、Tailwind CSS 工具类优先样式与基于画布的视觉设计，创建美观、无障碍的用户界面。适用于：构建用户界面、实现设计系统、创建响应式布局、添加无障碍组件（对话框、下拉菜单、表单、表格）、定制主题与颜色、实现深色模式、生成视觉设计与海报，或在多个应用间建立一致的样式规范。
argument-hint: "[component or layout]"
license: MIT
metadata:
  author: claudekit
  version: "1.0.0"
---

> **中文汉化版** · 上游：[nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) · 原文件：`.claude/skills/ui-styling/SKILL.md` · License: MIT
> 翻译日期：2026-12-27 · 同步状态：上游 HEAD（2026-12-27 快照）· AI 辅助翻译 + 人工校对
> 术语以 [GLOSSARY.md](../../../../GLOSSARY.md) 为准；代码块、命令与 frontmatter 字段名保持原文。本文件为翻译作品，非上游官方中文版。

# UI 样式 Skill

综合性 Skill：结合 shadcn/ui 组件、Tailwind CSS 工具类样式与基于画布的视觉设计体系，创建美观、无障碍的用户界面。

## 参考

- shadcn/ui: https://ui.shadcn.com/llms.txt
- Tailwind CSS: https://tailwindcss.com/docs

## 何时使用本 Skill

在以下场景使用：
- 使用 React 系框架（Next.js、Vite、Remix、Astro）构建 UI
- 实现无障碍组件（对话框、表单、表格、导航）
- 用工具类优先的 CSS 方式写样式
- 创建响应式、移动优先的布局
- 实现深色模式与主题定制
- 用一致的 token 构建设计系统
- 生成视觉设计、海报或品牌物料
- 快速原型并获得即时视觉反馈
- 添加复杂 UI 模式（数据表格、图表、命令面板）

## 核心技术栈

### 组件层：shadcn/ui
- 基于 Radix UI 原语预构建的无障碍组件
- 复制粘贴的分发模式（组件直接放在你的代码库里）
- TypeScript 优先，完整类型安全
- 可组合的原语，支撑复杂 UI
- 基于 CLI 的安装与管理

### 样式层：Tailwind CSS
- 工具类优先的 CSS 框架
- 构建期处理，零运行时开销
- 移动优先的响应式设计
- 一致的设计 token（颜色、间距、字体）
- 自动清除无用代码

### 视觉设计层：画布
- 博物馆级的视觉构图
- 以理念驱动的设计方法
- 精致的视觉传达
- 极少文字，最大视觉冲击
- 系统化模式与精炼美学

## 脚本路径

本 Skill 及其 `references/` 中的脚本路径相对于包含本 SKILL.md 的目录，而不是相对于项目：`scripts/<file>` 指本 Skill 自己的 `scripts/` 目录，`../<skill>/scripts/<file>` 指与之并列安装的兄弟子 Skill。从该目录拼出完整路径（Skill 加载时 Claude Code 会把它报告为 skill 的 base directory），并把工作目录保持在项目根目录—脚本以该根目录为基准读写 `docs/brand-guidelines.md`、`assets/design-tokens.json` 或 `src/` 等项目文件。

## 快速开始

### 组件 + 样式安装

**安装 shadcn/ui 与 Tailwind：**
```bash
npx shadcn@latest init
```

CLI 会询问框架、TypeScript、路径与主题偏好。这一步同时配置好 shadcn/ui 与 Tailwind CSS。

**添加组件：**
```bash
npx shadcn@latest add button card dialog form
```

**配合工具类样式使用组件：**
```tsx
import { Button } from "@/components/ui/button"
import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card"

export function Dashboard() {
  return (
    <div className="container mx-auto p-6 grid gap-6 md:grid-cols-2 lg:grid-cols-3">
      <Card className="hover:shadow-lg transition-shadow">
        <CardHeader>
          <CardTitle className="text-2xl font-bold">Analytics</CardTitle>
        </CardHeader>
        <CardContent className="space-y-4">
          <p className="text-muted-foreground">View your metrics</p>
          <Button variant="default" className="w-full">
            View Details
          </Button>
        </CardContent>
      </Card>
    </div>
  )
}
```

### 备选：仅 Tailwind 的安装方式

**Vite 项目：**
```bash
npm install -D tailwindcss @tailwindcss/vite
```

```javascript
// vite.config.ts
import tailwindcss from '@tailwindcss/vite'
export default { plugins: [tailwindcss()] }
```

```css
/* src/index.css */
@import "tailwindcss";
```

## 组件库指南

**完整的组件目录，含用法模式、安装与组合示例。**

见：`references/shadcn-components.md`

涵盖：
- 表单与输入组件（Button、Input、Select、Checkbox、Date Picker、表单校验）
- 布局与导航（Card、Tabs、Accordion、Navigation Menu）
- 浮层与对话框（Dialog、Drawer、Popover、Toast、Command）
- 反馈与状态（Alert、Progress、Skeleton）
- 展示组件（Table、Data Table、Avatar、Badge）

## 主题与定制

**主题配置、CSS 变量、深色模式实现与组件定制。**

见：`references/shadcn-theming.md`

涵盖：
- 用 next-themes 配置深色模式
- CSS 变量体系
- 颜色定制与调色板
- 组件变体定制
- 主题切换实现

## 无障碍模式

**ARIA 模式、键盘导航、屏幕阅读器支持与无障碍组件用法。**

见：`references/shadcn-accessibility.md`

涵盖：
- Radix UI 无障碍特性
- 键盘导航模式
- 焦点管理
- 屏幕阅读器播报
- 表单校验的无障碍性

## Tailwind 工具类

**布局、间距、字体、颜色、边框与阴影的核心工具类。**

见：`references/tailwind-utilities.md`

涵盖：
- 布局工具类（Flexbox、Grid、定位）
- 间距体系（padding、margin、gap）
- 字体排版（字号、字重、对齐、行高）
- 颜色与背景
- 边框与阴影
- 用于自定义样式的任意值

## 响应式设计

**移动优先断点、响应式工具类与自适应布局。**

见：`references/tailwind-responsive.md`

涵盖：
- 移动优先方法
- 断点体系（sm、md、lg、xl、2xl）
- 响应式工具类模式
- 容器查询
- 最大宽度查询
- 自定义断点

## Tailwind 定制

**配置文件结构、自定义工具类、插件与主题扩展。**

见：`references/tailwind-customization.md`

涵盖：
- 用于自定义 token 的 @theme 指令
- 自定义颜色与字体
- 间距与断点扩展
- 创建自定义工具类
- 自定义变体
- 层级组织（@layer base、components、utilities）
- 用于抽取组件的 @apply 指令

## 视觉设计体系

**基于画布的设计理念、视觉传达原则与精致构图。**

见：`references/canvas-design-system.md`

涵盖：
- 设计理念方法
- 视觉传达优先于文字
- 系统化模式与构图
- 颜色、形态与空间设计
- 极简文字融合
- 博物馆级完成度
- 多页设计体系

## 实用脚本

**用于组件安装与配置生成的 Python 自动化脚本。**

### shadcn_add.py
添加 shadcn/ui 组件并处理依赖：
```bash
python scripts/shadcn_add.py button card dialog
```

### tailwind_config_gen.py
生成带自定义主题的 tailwind.config.ts：
```bash
python scripts/tailwind_config_gen.py --colors brand:blue --fonts display:Inter
```

Tailwind CSS v4 不会自动加载该文件。在 v4 项目中，还要在主 CSS 文件的 `@import` 行下方加载它，路径相对该 CSS 文件：
```css
/* src/index.css */
@import "tailwindcss";
@config "../tailwind.config.ts";
```

当同级目录已存在 `tailwind.config.js`、`.cjs`、`.mjs` 或 `.ts` 文件时，生成器会拒绝创建或替换配置。先核对报告中的配置，确认确属有意覆盖后再传 `--force`：
```bash
python scripts/tailwind_config_gen.py --colors brand:blue --force
```

## 最佳实践

1. **组件组合**：用简单、可组合的原语搭建复杂 UI
2. **工具类优先**：直接使用 Tailwind 类；只有真正重复时才抽取组件
3. **移动优先响应式**：先写移动端样式，再叠加响应式变体
4. **无障碍优先**：善用 Radix UI 原语，补齐焦点状态，使用语义化 HTML
5. **设计 token**：使用一致的间距比例、调色板与字体体系
6. **深色模式一致性**：为所有主题化元素应用深色变体
7. **性能**：利用自动 CSS 清除，避免动态类名
8. **TypeScript**：用完整类型安全提升开发体验
9. **视觉层级**：让构图引导注意力，有意识地使用间距与颜色
10. **专家级匠心**：每个细节都重要—把 UI 当作一门手艺

## 参考导航

**组件库**
- `references/shadcn-components.md` - 完整组件目录
- `references/shadcn-theming.md` - 主题与定制
- `references/shadcn-accessibility.md` - 无障碍模式

**样式体系**
- `references/tailwind-utilities.md` - 核心工具类
- `references/tailwind-responsive.md` - 响应式设计
- `references/tailwind-customization.md` - 配置与扩展

**视觉设计**
- `references/canvas-design-system.md` - 设计理念与画布工作流

**自动化**
- `scripts/shadcn_add.py` - 组件安装
- `scripts/tailwind_config_gen.py` - 配置生成

## 常见模式

**带校验的表单：**
```tsx
import { useForm } from "react-hook-form"
import { zodResolver } from "@hookform/resolvers/zod"
import * as z from "zod"
import { Form, FormField, FormItem, FormLabel, FormControl, FormMessage } from "@/components/ui/form"
import { Input } from "@/components/ui/input"
import { Button } from "@/components/ui/button"

const schema = z.object({
  email: z.string().email(),
  password: z.string().min(8)
})

export function LoginForm() {
  const form = useForm({
    resolver: zodResolver(schema),
    defaultValues: { email: "", password: "" }
  })

  return (
    <Form {...form}>
      <form onSubmit={form.handleSubmit(console.log)} className="space-y-6">
        <FormField control={form.control} name="email" render={({ field }) => (
          <FormItem>
            <FormLabel>Email</FormLabel>
            <FormControl>
              <Input type="email" {...field} />
            </FormControl>
            <FormMessage />
          </FormItem>
        )} />
        <Button type="submit" className="w-full">Sign In</Button>
      </form>
    </Form>
  )
}
```

**深色模式响应式布局：**
```tsx
<div className="min-h-screen bg-white dark:bg-gray-900">
  <div className="container mx-auto px-4 py-8">
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      <Card className="bg-white dark:bg-gray-800 border-gray-200 dark:border-gray-700">
        <CardContent className="p-6">
          <h3 className="text-xl font-semibold text-gray-900 dark:text-white">
            Content
          </h3>
        </CardContent>
      </Card>
    </div>
  </div>
</div>
```

## 资源

- shadcn/ui 文档: https://ui.shadcn.com
- Tailwind CSS 文档: https://tailwindcss.com
- Radix UI: https://radix-ui.com
- Tailwind UI: https://tailwindui.com
- Headless UI: https://headlessui.com
- v0（AI UI 生成器）: https://v0.dev
