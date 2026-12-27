<!-- AUTO-GENERATED from apple-release.md.tmpl — do not edit directly -->
<!-- Regenerate: bun run gen:skill-docs -->
> **中文汉化版** · 上游：[garrytan/gstack](https://github.com/garrytan/gstack) · 原文件：`ship/sections/apple-release.md` · License: MIT
> 翻译日期：2026-12-27 · 同步状态：上游 HEAD（2026-12-27 快照）· AI 辅助翻译 + 人工校对
> 术语以 [GLOSSARY.md](../../../../../GLOSSARY.md) 为准；代码块、命令与 frontmatter 字段名保持原文。本文件为翻译作品，非上游官方中文版。

<!-- Ported from time-attack/gstack (GStack 2) APPLE-RELEASE.md. Portions
     copyright (c) 2026 Sina Matian, time-attack/gstack, MIT. -->

适用于 Apple 应用的 App Store 或 TestFlight 发布。从用户当前所在分支开始工作，基分支也包括在内。只有当他们还想合入代码时，`/gstack-ship` 的步骤才适用。

全部用 fastlane 完成（缺失时 `brew install fastlane`）：`produce`（应用记录）、`cert` 与 `sigh`（签名）、`gym`（归档）、`pilot`（TestFlight）、`deliver`（商店信息与提交）。只有归档与上传需要 Mac。在其他平台上，把这两步放到 macOS CI runner 上运行，上传密钥作为 CI secret。

## 开工之前，一次问清

在同一个问题里：

1. 付费的 Apple Developer Program 会员（每年 99 美元）。没有就停下：没有 TestFlight，也没有 App Store。
2. 上传的许可，以及（如果用户想要）提交审核的许可。
3. 新应用：免费还是付费，以及定价。绝不要替用户选这个。
4. 供 App Review 使用的电话号码。姓名与邮箱取自 Apple ID。
5. 登录：由用户自己运行 `fastlane spaceauth -u <apple-id>`，让密码与验证码只交给 Apple。当 `~/.gstack/apple/api-key.json` 已存在且应用已有记录时，跳过这一步。

用 `gstack-decision-log`（scope `repo`）保存答案，下次先查它（`gstack-decision-search --scope repo --query "<topic>"`）。只对缺失的图标或缺失的截图重新发问：用户的自有文件、用 `frameit` 加边框的模拟器截图，或已安装的截图 skill。

## 归档之前先检查

- 测试通过，工作树干净。
- 已设置开发团队。build 号高于该版本已上传的每一个 build。
- `xcodebuild -resolvePackageDependencies` 成功。
- 应用有 1024 pt 图标、启动屏、每个受保护 API 的用途说明文案、privacy manifest，以及 `ITSAppUsesNonExemptEncryption`。

## 上传密钥

Apple 的上传工具需要 API key，而不是 web 会话。在 `produce` 建好应用记录之后，用已登录的会话自己生成它。不要向用户索要 app-specific password。用 fastlane 的 spaceship（`Spaceship::Tunes.login`）：

1. `POST https://appstoreconnect.apple.com/iris/v1/apiKeys`，body 为 `{data:{type:"apiKeys",attributes:{nickname:"gstack-upload",allAppsVisible:false,roles:["APP_MANAGER"],keyType:"PUBLIC_API"},relationships:{apps:{data:[{type:"apps",id:"<app id>"}]}}}}`。把权限限定在这一个应用；缺少 `apps` 部分，上传会失败。
2. `GET .../iris/v1/apiKeys/<id>?fields[apiKeys]=privateKey` 只能用一次。把它 Base64 解码到 `~/.appstoreconnect/private_keys/AuthKey_<id>.p8`，权限 0600。issuer ID 取自 `GET https://appstoreconnect.apple.com/olympus/v1/session` 的 `provider.publicProviderId`。
3. 把 key ID、issuer ID 与密钥按 fastlane 的 JSON 格式存入 `~/.gstack/apple/api-key.json`，权限 0600，并以 `api_key_path` 传入。换一个应用时，把该应用加进密钥的 `apps`（`PATCH .../iris/v1/apiKeys/<id>`）。

绝不打印、提交或作为参数传递任何密码、会话或密钥。如果 Apple 因为 Apple ID 不是 Admin 或 Account Holder 而拒绝该密钥，用户可以创建一个 app-specific password 并输入 fastlane 自己的提示符。

## 上传与提交

上传或提交都不可撤回，所以同一件事绝不做两次。

1. 用 `gym` 构建已签名的 `.ipa`。
2. 在 `pilot` 或 `deliver` 之前，先在 App Store Connect 里查这个 build，并在 `$GSTACK_STATE_ROOT/projects/$SLUG/apple-effects.log` 里查 `appstore.upload.<bundle-id>.<build>`。任何一处有记录，就不要再次上传。否则先追加该行，再上传。
3. 用 `POST /v1/appPriceSchedules` 设定价格；fastlane 的 `price_tier` 已损坏。`deliver` 发送描述、截图与 build。
4. 只有获得用户许可才提交，方式与步骤 2 相同，使用 `appstore.submit.<bundle-id>.<version>`。

401、403 或会话过期是登录问题：请用户重新登录。任何其他错误都关乎商店信息或 build：读懂它、修好它，然后重试。

付费应用还需要 Apple 的 Paid Apps 协议，含银行与税务信息。只有用户本人能在 App Store Connect 里签署。

## 收尾

说明上传或提交了什么，以及 App Review 通常需要一两天。如果你生成了密钥，补一句："这次创建了一个 App Store Connect 密钥（`gstack-upload`，仅限本应用）。可在 Users and Access、Integrations 下移除，或删除 `~/.gstack/apple/api-key.json`。"
