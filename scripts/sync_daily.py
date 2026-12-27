#!/usr/bin/env python3
"""每日上游同步引擎：比对 HEAD → 刷新原样件 → 记录变化 → 生成重译清单。

流程（对 data/manifest.json 的每个上游，跳过无收录文件的占位条目）：
  1. 取上游 HEAD sha，与 data/sync-state.json 比对；未变化则跳过。
  2. HEAD 变化：拉取上游 git tree（blob sha 全表），与本地逐一比对——
     - verbatim 件 blob sha 不一致 → 自动从上游刷新（下游同步，逐字节覆盖）；
     - 翻译件（SKILL.md / Agent 定义 / 规则）上游 blob sha 与上次快照不一致
       → 本地是中文译文无法字节比对，记入重译清单（对照 data/file-shas.json 的
       上次快照；首跑只建基线不报变更）。
  3. 变化写入 data/sync-log/YYYY-MM-DD.md；重译清单写 data/sync-pending-retranslation.md。
  4. 更新 sync-state 与 file-shas。

用法：
  python3 scripts/sync_daily.py             # 执行同步（本地或 CI）
  python3 scripts/sync_daily.py --dry-run   # 只比对与报告，不写任何文件

网络操作失败重试 5 次（仓库纪律）；全部失败该上游记 FAIL 不中断整体。
"""
from __future__ import annotations

import re
import json
import pathlib
import subprocess
import sys
from datetime import datetime, timezone

ROOT = pathlib.Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "data" / "manifest.json"
STATE = ROOT / "data" / "sync-state.json"
FILE_SHAS = ROOT / "data" / "file-shas.json"
LOG_DIR = ROOT / "data" / "sync-log"
PENDING = ROOT / "data" / "sync-pending-retranslation.md"
PENDING_STATE = ROOT / "data" / "sync-pending-state.json"
RETRIES = 5


def gh(*args: str, binary: bool = False) -> bytes | None:
    """gh api 调用，失败重试 RETRIES 次；最终失败返回 None。"""
    for attempt in range(1, RETRIES + 1):
        r = subprocess.run(["gh", "api", "--allow-escape-sequences", *args], capture_output=True)
        if r.returncode == 0:
            return r.stdout
        sys.stderr.write(f"gh api 重试 {attempt}/{RETRIES}: {args[0]} {r.stderr.decode()[:120]}\n")
    return None


def gh_bytes(repo: str, path: str) -> bytes | None:
    """取文件原始字节。

    不用 `-H Accept: …/raw`：文件里含终端转义序列时 gh 会拒绝输出
    （"the response contains terminal escape sequences"），于是整份文件永远刷新不了。
    改走默认 base64 JSON 自己解码 —— 对二进制与任意字节都安全。
    """
    out = gh(f"repos/{repo}/contents/{path}", "--jq", ".content")
    if out is None:
        return None
    import base64
    try:
        return base64.b64decode(out.decode().strip() or "")
    except Exception:
        return None


def head_sha(repo: str) -> str | None:
    out = gh(f"repos/{repo}/commits/HEAD", "--jq", ".sha")
    return out.decode().strip() if out else None


def tree_shas(repo: str) -> dict[str, str] | None:
    out = gh(f"repos/{repo}/git/trees/HEAD?recursive=1", "--jq",
             '.tree[] | select(.type=="blob") | .path + "\t" + .sha')
    if out is None:
        return None
    shas = {}
    for line in out.decode().splitlines():
        path, _, sha = line.partition("\t")
        if path and sha:
            shas[path] = sha
    return shas


def local_blob_sha(path: pathlib.Path) -> str | None:
    if not path.exists():
        return None
    r = subprocess.run(["git", "hash-object", str(path)], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else None


def fetch_raw(repo: str, upstream_path: str) -> bytes | None:
    """取上游文件原始字节。

    raw 媒体类型支持 >1MB 的文件；`--allow-escape-sequences` 让含 ANSI 转义序列的
    文件（如构建产物里的 HTML）不再被 gh 拒绝。raw 失败时退回 base64 解码。
    """
    out = gh(f"repos/{repo}/contents/{upstream_path}", "-H", "Accept: application/vnd.github.raw")
    if out is not None:
        return out
    return gh_bytes(repo, upstream_path)


def gen_status() -> None:
    """重生成 data/STATUS.md（工作状态：规模 / 监控 / 待重译 / 目录分布）。"""
    from datetime import datetime, timezone
    m = json.loads(MANIFEST.read_text(encoding="utf-8"))
    n_t = sum(len(u.get("files", [])) + len(u.get("translated_prose", [])) for u in m["upstreams"])
    n_v = sum(len(u.get("verbatim", [])) for u in m["upstreams"])
    n_up = sum(1 for u in m["upstreams"] if u.get("files") or u.get("verbatim") or u.get("translated_prose"))
    cats: dict[str, int] = {}
    for u in m["upstreams"]:
        for e in u.get("files", []):
            parts = e["local"].split("/")
            key = f"{parts[1]}/{parts[2]}" if len(parts) > 4 else parts[1]
            cats[key] = cats.get(key, 0) + 1
    pending = "有 —— 见 [data/sync-pending-retranslation.md](sync-pending-retranslation.md)" if PENDING.exists() else "无（全部翻译件与上游一致）"
    logs = sorted(LOG_DIR.glob("*.md")) if LOG_DIR.exists() else []
    last_log = logs[-1].name if logs else "无"
    lines = [f"# 工作状态（自动生成于 {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}，勿手改）", "",
             f"- **收录规模**：{n_up} 个上游 · {n_t} 个翻译件 · {n_v} 个原样件",
             f"- **监控状态**：sync-check CI 每日 UTC 02:00 运行（HEAD 比对 → 原样件自动刷新 → 翻译件变更转重译工单）",
             f"- **最近同步日志**：[data/sync-log/{last_log}](sync-log/{last_log})",
             f"- **待重译**：{pending}",
             f"- **快照 HEAD 总数**：{len(json.loads(STATE.read_text(encoding='utf-8'))['repos'])} 个上游已纳入监控", "",
             "## 按目录分布（翻译件）", ""]
    for k in sorted(cats):
        lines.append(f"- `skills/{k}/` — {cats[k]} 件")
    (ROOT / "data" / "STATUS.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    dry = "--dry-run" in sys.argv
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    state = json.loads(STATE.read_text(encoding="utf-8"))
    shas_store = json.loads(FILE_SHAS.read_text(encoding="utf-8")) if FILE_SHAS.exists() else {}
    pstate = json.loads(PENDING_STATE.read_text(encoding="utf-8")) if PENDING_STATE.exists() else {}
    baseline_first_run = not FILE_SHAS.exists()
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    log_lines: list[str] = [f"# 上游同步日志 {today}\n"]
    pending: list[str] = []
    refreshed = skipped = unchanged = failed = 0

    for up in manifest["upstreams"]:
        repo = up["repo"]
        verbatim = up.get("verbatim", [])
        # 翻译件 = SKILL.md/Agent 定义 + 已译散文（references/*.md 等）：
        # 已译散文与译文一样不能用字节比对，走"上游变更 → 重译工单"路径。
        translated = up.get("files", []) + up.get("translated_prose", [])
        if not verbatim and not translated:
            log_lines.append(f"- ⏭️ `{repo}` — 无收录文件（排除占位），跳过")
            skipped += 1
            continue

        new_head = head_sha(repo)
        if new_head is None:
            log_lines.append(f"- ❌ `{repo}` — HEAD 获取失败（重试 {RETRIES} 次后放弃）")
            failed += 1
            continue
        old_head = state["repos"].get(repo, "")
        short = new_head[:12]
        if old_head == new_head and repo in shas_store:
            # HEAD 未变化且翻译件基线已建：完全跳过
            unchanged += 1
            continue
        if not old_head:
            state["repos"][repo] = new_head
            log_lines.append(f"- 🆕 `{repo}` — 首次登记 HEAD `{short}`")

        shas = tree_shas(repo)
        if shas is None:
            log_lines.append(f"- ❌ `{repo}` — tree 获取失败（`{old_head[:12]}` → `{short}`），本次跳过，待下轮重试")
            failed += 1
            continue

        if old_head == new_head:
            # 仅补建翻译件基线（首跑或历史缺口），文件无变化
            prev = shas_store.setdefault(repo, {})
            for e in translated:
                want = shas.get(e["upstream"])
                if want is not None:
                    prev[e["upstream"]] = want
            unchanged += 1
            continue

        repo_changes: list[str] = []
        # verbatim：blob sha 不一致即刷新
        for e in verbatim:
            want = shas.get(e["upstream"])
            if want is None:
                repo_changes.append(f"  - ⚠️ verbatim `{e['upstream']}` 上游已不存在（本地保留，需人工评估）")
                continue
            local = ROOT / e["local"]
            if local_blob_sha(local) != want:
                blob = fetch_raw(repo, e["upstream"])
                if blob is None:
                    repo_changes.append(f"  - ❌ verbatim `{e['upstream']}` 刷新失败（网络）")
                    failed += 1
                    continue
                if not dry:
                    local.parent.mkdir(parents=True, exist_ok=True)
                    local.write_bytes(blob)
                repo_changes.append(f"  - 🔄 verbatim `{e['upstream']}` 已自动刷新")
                refreshed += 1
        # 翻译件：上游 blob sha 与快照比对 → 重译清单
        prev = shas_store.get(repo, {})
        for e in translated:
            want = shas.get(e["upstream"])
            if want is None:
                repo_changes.append(f"  - ⚠️ 翻译件 `{e['upstream']}` 上游已不存在（本地译文保留，需人工评估）")
                continue
            if prev.get(e["upstream"]) not in (None, want):
                repo_changes.append(f"  - ✏️ 翻译件 `{e['upstream']}` 上游有变更 → 需重译（本地：`{e['local']}`）")
                pending.append(f"- `{repo}` · `{e['upstream']}` → 本地 `{e['local']}`")
                pstate.setdefault(e["local"], {"first_seen": today, "upstream_sha": want, "local": e["local"]})
            prev[e["upstream"]] = want
        shas_store[repo] = prev

        # 有刷新失败（❌）时不得推进 HEAD 快照，否则失败件被静默标记为已同步
        hard_fail = any(l.startswith("  - ❌") for l in repo_changes)
        if hard_fail:
            log_lines.append(f"- ⛔ `{repo}`（`{old_head[:12]}` → `{short}`）存在刷新失败，HEAD 快照保留旧值，下轮重试")
            failed += 1
        elif repo_changes:
            log_lines.append(f"- 📦 `{repo}`（`{old_head[:12]}` → `{short}`）")
            log_lines.extend(repo_changes)
            state["repos"][repo] = new_head
        else:
            log_lines.append(f"- 🔎 `{repo}`（`{old_head[:12]}` → `{short}`）HEAD 变化但收录文件无变更")
            state["repos"][repo] = new_head

    # 写盘
    if not dry:
        STATE.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n")
        FILE_SHAS.write_text(json.dumps(shas_store, ensure_ascii=False, indent=2) + "\n")
        LOG_DIR.mkdir(parents=True, exist_ok=True)
        log_file = LOG_DIR / f"{today}.md"
        with log_file.open("a", encoding="utf-8") as f:
            if not log_file.exists():
                f.write(f"# 上游同步日志 {today}\n\n")
            f.write("\n".join(log_lines[1:]) + "\n")
        # 工单持久化：条目记录首次发现日期；只有译文声明块的同步快照日期 ≥ 首次发现日期才判定已重译。
        # 注意：不得从磁盘重读 pstate——内存中的 pstate 在本轮已并入新建工单（setdefault），
        # 重读会把本轮检测到的工单全部丢弃（2026-11-01 至 12-27 的 CI 均因此丢过工单）。
        live: dict[str, dict] = {}
        for entry in pstate.values():
            loc = entry.get("local", "")
            fp = ROOT / loc
            if not fp.exists():
                continue  # 文件被移除，视为已解决
            raw = fp.read_text(encoding="utf-8", errors="ignore")
            m_date = re.search(r"同步状态：上游 HEAD（(\d{4}-\d{2}-\d{2}) 快照）", raw)
            if m_date:
                decl_date = m_date.group(1)
            else:
                # 已译散文：声明块在文件头部，格式同 SKILL.md
                m2 = re.search(r"同步日期：(\d{4}-\d{2}-\d{2})", raw)
                decl_date = m2.group(1) if m2 else ""
            if entry.get("first_seen", "") > decl_date:
                live[loc] = entry  # 译文未跟上，继续挂单
        PENDING_STATE.write_text(json.dumps(live, ensure_ascii=False, indent=2) + "\n")
        if live:
            PENDING.write_text(
                f"# 待重译清单（{today} 更新；条目在译文声明块同步日期更新前持续存续）\n\n"
                + "\n".join(f"- `{k}`（首次发现 {v.get('first_seen','?')}）" for k, v in live.items()) + "\n",
                encoding="utf-8")
        elif PENDING.exists():
            PENDING.unlink()

    if not dry:
        gen_status()

    mode = "DRY-RUN" if dry else "SYNC"
    print(f"[{mode}] 未变化={unchanged} 首登/跳过={skipped} verbatim刷新={refreshed} 待重译={len(pending)} 失败={failed}")
    print("\n".join(log_lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
