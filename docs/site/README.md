# docs/site —— 静态浏览页（GitHub Pages）

托管地址：`https://yanqingwang.github.io/agent-skills-zh/`（仓库 Settings → Pages → Source: `main` / `/docs`）

| 文件 | 作用 |
|---|---|
| `index.html` | 页面外壳（无构建步骤，纯静态） |
| `app.js` | 读 `manifest.json` 渲染目录：按角色筛选、搜索、分页、中/英切换 |
| `translate-adapter.js` | **Marak/translate.js 契约适配层**：保留其 `getLangs()` 语言表与 `translate.text(lang, text, cb)` 调用形态，只把已下线的 Google AJAX 传输换成可用的翻译服务 |
| `manifest.json` | `scripts/build_site.py` 生成的技能清单（335 条，含 frontmatter 摘要与上游仓库） |
| `i18n.json` | `scripts/site_zh2en.py` 预译缓存的英文摘要（未命中的条目由页面按需翻译） |

## 为什么不是直接 `npm i translate.js`

`Marak/translate.js` 的浏览器实现请求 `http://ajax.googleapis.com/ajax/services/language/translate`，
该端点 2011 年已下线；上游最后一次提交是 2018 年，且**仓库没有 LICENSE**，不能整份复制分发。
因此这里只沿用它的两个可用资产（语言表 + `translate.text` 调用形态），传输层自备。

## 重新生成

```bash
python3 scripts/build_site.py           # 技能清单有变化时
python3 scripts/site_zh2en.py           # 增量补英文摘要（--force 全量重译，--limit N 小批试跑）
python3 scripts/build_site.py --check   # CI 校验清单是否过期
```
