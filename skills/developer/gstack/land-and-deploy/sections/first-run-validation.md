<!-- AUTO-GENERATED from first-run-validation.md.tmpl — do not edit directly -->
<!-- Regenerate: bun run gen:skill-docs -->
> **中文汉化版** · 上游：[garrytan/gstack](https://github.com/garrytan/gstack) · 原文件：`land-and-deploy/sections/first-run-validation.md` · License: MIT
> 翻译日期：2026-12-27 · 同步状态：上游 HEAD（2026-12-27 快照）· AI 辅助翻译 + 人工校对
> 术语以 [GLOSSARY.md](../../../../../GLOSSARY.md) 为准；代码块、命令与生成注释保持原文。本文件为翻译作品，非上游官方中文版。

## Step 1.5（dry-run 流程）：首次运行 / 配置变更校验

你走到这里，是因为骨架中的 Step 1.5 检测打印了 `FIRST_RUN` 或 `CONFIG_CHANGED`（`CONFIRMED` 的运行绝不读本节）。还没有任何东西被 merge 或部署。

**CONFIG_CHANGED：** 说"你的部署配置变了；我会重新校验一遍。"
**FIRST_RUN：** 说"这是本项目的第一次运行。我会探测环境、测试只读访问，并在请求批准之前展示 merge 会触发什么。"
两者都走 1.5a-e。用平实的语言解释每项检查；这次 dry run 不部署任何东西。

### 1.5a：部署基础设施探测

运行部署配置引导，探测平台与设置：

```bash
# Check for persisted deploy config in CLAUDE.md
DEPLOY_CONFIG=$(grep -A 20 "## Deploy Configuration" CLAUDE.md 2>/dev/null || echo "NO_CONFIG")
echo "$DEPLOY_CONFIG"

# If config exists, parse it
if [ "$DEPLOY_CONFIG" != "NO_CONFIG" ]; then
  # Cut at the FIRST ": ", not the last. A greedy 's/.*: *//' ate the scheme of
  # any URL: "Production URL: https://x.com" became "//x.com", because the last
  # ":" belongs to "https:".
  PROD_URL=$(echo "$DEPLOY_CONFIG" | grep -i "production.*url" | head -1 | sed 's/^[^:]*: *//')
  PLATFORM=$(echo "$DEPLOY_CONFIG" | grep -i "platform" | head -1 | sed 's/^[^:]*: *//')
  echo "PERSISTED_PLATFORM:$PLATFORM"
  echo "PERSISTED_URL:$PROD_URL"
fi

# Auto-detect platform from config files
[ -f fly.toml ] && echo "PLATFORM:fly"
[ -f render.yaml ] && echo "PLATFORM:render"
([ -f vercel.json ] || [ -d .vercel ]) && echo "PLATFORM:vercel"
[ -f netlify.toml ] && echo "PLATFORM:netlify"
[ -f Procfile ] && echo "PLATFORM:heroku"
([ -f railway.json ] || [ -f railway.toml ]) && echo "PLATFORM:railway"

# Detect deploy workflows
for f in $(find .github/workflows -maxdepth 1 \( -name '*.yml' -o -name '*.yaml' \) 2>/dev/null); do
  [ -f "$f" ] && grep -qiE "deploy|release|production|cd" "$f" 2>/dev/null && echo "DEPLOY_WORKFLOW:$f"
  [ -f "$f" ] && grep -qiE "staging" "$f" 2>/dev/null && echo "STAGING_WORKFLOW:$f"
done
```

若在 CLAUDE.md 中找到了 `PERSISTED_PLATFORM` 与 `PERSISTED_URL`，直接使用它们并跳过手工探测。没有持久化配置时，用自动探测到的平台引导部署核验。什么都没探测到时，在下方决策树里经 AskUserQuestion 问用户。

想为以后的运行持久化部署设置时，建议用户运行 `/setup-deploy`。

解析输出并记录：探测到的平台、生产 URL、部署工作流（如有）、以及来自 CLAUDE.md 的任何持久化配置。

### 1.5b：命令校验

测试每条探测到的只读命令。在展示下方合并校验表之前，先在 1.5c 收集 staging 事实；本次 dry run 不运行任何部署触发。

```bash
# Test gh auth (already passed in Step 1, but confirm)
gh auth status 2>&1 | head -3

# Test platform CLI if detected
# Fly.io: fly status --app {app} 2>/dev/null
# Heroku: heroku releases --app {app} -n 1 2>/dev/null
# Vercel: vercel ls 2>/dev/null | head -3

# Test production URL reachability
# curl -sf {production-url} -o /dev/null -w "%{http_code}" 2>/dev/null
```

按探测到的平台运行相关的命令。把结果填进这张表：

```
╔══════════════════════════════════════════════════════════╗
║         DEPLOY INFRASTRUCTURE VALIDATION                  ║
╠══════════════════════════════════════════════════════════╣
║  Platform:    {platform} (from {source})                   ║
║  App:         {app name or "N/A"}                          ║
║  Prod URL:    {url or "not configured"}                    ║
║  COMMAND VALIDATION                                        ║
║  ├─ gh auth status:     ✓ PASS                             ║
║  ├─ {platform CLI}:     ✓ PASS / ⚠ NOT INSTALLED / ✗ FAIL ║
║  ├─ curl prod URL:      ✓ PASS (200 OK) / ⚠ UNREACHABLE   ║
║  └─ deploy workflow:    {file or "none detected"}          ║
║  STAGING DETECTION                                         ║
║  ├─ Staging URL:        {url or "not configured"}          ║
║  ├─ Staging workflow:   {file or "not found"}              ║
║  └─ Preview deploys:    {detected or "not detected"}       ║
║  WHAT WILL HAPPEN                                          ║
║  1. Wait for all CI on this head (gstack-ci-gate)         ║
║  2. Readiness checks and explicit merge approval          ║
║  3. Merge PR via {merge method}                            ║
║  4. {Wait for deploy workflow / Wait 60s / Skip}           ║
║  5. {Run canary verification / Skip (no URL)}              ║
║  MERGE METHOD: {squash/merge/rebase} (from repo settings)  ║
║  MERGE QUEUE:  {detected / not detected}                   ║
╚══════════════════════════════════════════════════════════╝
```

**校验失败是 WARNING，不是 BLOCKER**（`gh auth status` 除外—它在 Step 1 已失败）。`curl` 失败时注明"我连不上那个 URL—可能是网络问题、需要 VPN，或地址不对。健康核验不可用。"平台 CLI 未安装时注明"{platform} CLI 没装在这台机器上。平台状态不可用。HTTP 检查只能说明可达性，不能说明部署的版本；我需要配置的触发器及其部署证据。"

### 1.5c：staging 探测

按这个顺序检查 staging 环境：

1. **CLAUDE.md 持久化配置：** 在 Deploy Configuration 一节找 staging URL：
```bash
grep -i "staging" CLAUDE.md 2>/dev/null | head -3
```

2. **GitHub Actions staging 工作流：** 检查名称或内容带 "staging" 的工作流文件：
```bash
for f in $(find .github/workflows -maxdepth 1 \( -name '*.yml' -o -name '*.yaml' \) 2>/dev/null); do
  [ -f "$f" ] && grep -qiE "staging" "$f" 2>/dev/null && echo "STAGING_WORKFLOW:$f"
done
```

3. **Vercel/Netlify preview 部署：** 检查 PR 状态检查里的 preview URL：
```bash
gh pr checks "$PR_NUMBER" --repo "$REPO" --json name,state,bucket,link
```
找名称含 "vercel"、"netlify" 或 "preview" 的检查，并查看其链接中的 preview URL。检查详情链接不一定是 preview 本身。

记录的是候选，不是"该版本已部署"的证明。Step 3.5 每次运行都会刷新部署事实，并在 merge 之前处理任何真正的 staging-first 请求。

### 1.5d：就绪预览

告诉用户："merge 一个 PR 之前我问三件事：测试是否恰好在这个 commit 上通过、是否还有严重的未决项、以及不可撤销的改动是否获得过第二意见。我还会检查 changelog、文档与 PR 描述。下面是针对这个 PR 的检查结果。"

```bash
GH_REPO="$REPO" ~/.claude/skills/gstack/bin/gstack-land-check --pr "$PR_NUMBER" --sha "$(gh pr view "$PR_NUMBER" --repo "$REPO" --json headRefOid -q .headRefOid)"
```

用平实的语言展示它的各行；这里没有任何东西会停下。同时检查 CHANGELOG.md 与 VERSION 是否已更新。

### 1.5e：dry-run 确认

告诉用户："我探测到的就是这些。看看上面的表—这与你项目实际的部署方式一致吗？"

经 AskUserQuestion 把完整的 dry-run 结果呈现给用户：

- **重新锚定：** "这是 [project] 在 [branch] 分支上的首次部署 dry-run。上面是我对你部署基础设施的探测结果。还没有 merge 或部署任何东西—这只是我对你的环境的理解。"
- 展示上方 1.5b 的基础设施校验表。
- 列出命令校验的所有警告，配平实语言的解释。
- 探测到 staging 时："我发现了 {url/workflow}。staging URL 不能证明生产被守住。merge 之前我会检查触发器；之后我可以核验既有的 staging 部署，但生产可能已经上线。"
- 没探测到 staging 时："我没找到 staging。我会在请你批准之前识别 merge 触发了什么。"
- **RECOMMENDATION:** 全部校验通过选 A。有问题要修选 B。想先更细致地配置选 C，它会运行 /setup-deploy。
- A) 没错—我的项目就是这么部署的。开始吧。（完整度：10/10）
- B) 有些不对—让我告诉你哪里不对。（完整度：10/10）
- C) 我想先更仔细地配置一遍（运行 /setup-deploy）（完整度：10/10）

**选 A 时：** 说"环境确认。我会保存它的指纹、跳过无变化的 dry run，但在每次 merge 批准之前仍会刷新部署事实。"

保存部署配置指纹，以便日后检测变化：
```bash
~/.claude/skills/gstack/bin/gstack-deploy-fingerprint save
```
继续 Step 2。

**选 B 时：** **STOP。** "告诉我你的环境有什么不同，我来调整。你也可以运行 `/setup-deploy` 走一遍完整配置。"

**选 C 时：** **STOP。** "运行 `/setup-deploy` 会详细走一遍你的部署平台、生产 URL 与健康检查。它把所有东西存进 CLAUDE.md，下次我就确切知道该做什么。完成后重新运行 `/land-and-deploy`。"

---
