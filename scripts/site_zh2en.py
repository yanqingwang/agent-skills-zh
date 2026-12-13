#!/usr/bin/env python3
"""把 docs/site/manifest.json 的界面文案译成英文：生成 docs/site/i18n.json。

来源是 Marak/translate.js 的 translate.text() 契约（本机以翻译服务适配层实现，
因为该库上游依赖的 Google AJAX Language API 已下线）。只在内容变化时重跑，
结果落盘，页面加载不再调用翻译服务。

用法：
    python3 scripts/site_zh2en.py            # 缺什么补什么（增量）
    python3 scripts/site_zh2en.py --force    # 全部重译
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys
import time
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "docs" / "site"
TARGET = SITE / "i18n.json"
ENDPOINT = "https://api.mymemory.translated.net/get"


def translate(text: str, src: str = "zh-CN", dst: str = "en") -> str:
    """One chunk through the service; MyMemory caps a request at 500 chars."""
    if not text.strip():
        return text
    if len(text) > 480:
        parts, buf = [], ""
        for ch in text:
            if len(buf) + 1 > 480:
                parts.append(buf)
                buf = ""
            buf += ch
        if buf:
            parts.append(buf)
        return " ".join(translate(p, src, dst) for p in parts)
    q = urllib.parse.urlencode({"q": text, "langpair": f"{src}|{dst}"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(f"{ENDPOINT}?{q}", timeout=20) as r:
                data = json.loads(r.read().decode("utf-8", "ignore"))
            out = (data.get("responseData") or {}).get("translatedText") or ""
            if out and "QUERY LENGTH LIMIT" not in out.upper():
                return out.replace("&#39;", "'").replace("&quot;", '"')
        except Exception:
            pass
        time.sleep(1.5 * (attempt + 1))
    return ""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--limit", type=int, default=0, help="本次最多翻译多少条（默认不限）")
    args = ap.parse_args()

    skills = json.loads((SITE / "manifest.json").read_text(encoding="utf-8"))["skills"]
    current = json.loads(TARGET.read_text(encoding="utf-8")) if TARGET.exists() and not args.force else {"names": {}, "descriptions": {}}
    names, descs = current.setdefault("names", {}), current.setdefault("descriptions", {})
    todo_names = []
    for s in skills:
        if s["roleLabel"] not in names:
            todo_names.append(("names", s["roleLabel"]))
        if s["category"] not in names:
            todo_names.append(("names", s["category"]))
        key = s["path"]
        if key not in descs and s["description"]:
            todo_names.append(("descriptions", key))
    seen, queue = set(), []
    for bucket, key in todo_names:
        if (bucket, key) in seen:
            continue
        seen.add((bucket, key))
        queue.append((bucket, key))
    if args.limit:
        queue = queue[: args.limit]
    done = 0
    for bucket, key in queue:
        src = key if bucket == "descriptions" else key
        if bucket == "descriptions":
            entry = next(s for s in skills if s["path"] == key)
            src = entry["description"]
        out = translate(src)
        if out:
            (names if bucket == "names" else descs)[key] = out
            done += 1
            TARGET.write_text(json.dumps(current, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        time.sleep(0.4)
    print(f"translated {done} of {len(queue)} pending -> {TARGET.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
