#!/usr/bin/env python3
"""生成 docs/site/manifest.json：静态浏览页的数据源。

只读 data/manifest.json 与 skills/ 目录，不改任何译文。输出：
    { "generated": "...", "skills": [ {path, name, description, role, category, upstream, license} ] }
用法：
    python3 scripts/build_site.py            # 写入 docs/site/manifest.json
    python3 scripts/build_site.py --check    # 只比对，不写（CI 用）
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
from datetime import datetime, timezone

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "docs" / "site" / "manifest.json"
ROLE_LABEL = {
    "developer": "开发者",
    "writer": "写作者",
    "designer": "设计师",
    "researcher": "研究者",
    "growth": "产品与增长",
    "gamedev": "游戏开发者",
    "creator": "创作者",
    "corporate": "企业职能",
    "toolbox": "通用工具",
}
FRONT = re.compile(r"^---\n(.*?)\n---\n", re.S)


def read_frontmatter(text: str) -> dict:
    m = FRONT.match(text)
    if not m:
        return {}
    out = {}
    for line in m.group(1).splitlines():
        if ":" not in line or line.startswith((" ", "\t")):
            continue
        key, value = line.split(":", 1)
        out[key.strip()] = value.strip().strip('"')
    return out


def upstream_map() -> dict[str, dict]:
    """local path -> {repo, license}（来自 data/manifest.json 的 files 列表）。"""
    data = json.loads((ROOT / "data" / "manifest.json").read_text(encoding="utf-8"))
    out = {}
    for entry in data.get("upstreams", []):
        repo, lic = entry.get("repo", ""), entry.get("license", "")
        for f in entry.get("files", []) + entry.get("translated_prose", []):
            local = f.get("local")
            if local:
                out[local] = {"repo": repo, "license": lic}
    return out


def collect() -> dict:
    ups = upstream_map()
    skills = []
    for path in sorted((ROOT / "skills").rglob("SKILL.md")):
        rel = path.relative_to(ROOT).as_posix()
        parts = rel.split("/")
        if len(parts) < 4:
            continue
        fm = read_frontmatter(path.read_text(encoding="utf-8"))
        up = ups.get(rel, {})
        skills.append({
            "path": rel,
            "dir": "/".join(parts[:-1]),
            "name": fm.get("name") or parts[-2],
            "description": fm.get("description", ""),
            "role": parts[1],
            "roleLabel": ROLE_LABEL.get(parts[1], parts[1]),
            "category": parts[2],
            "upstream": up.get("repo", ""),
            "license": up.get("license", ""),
        })
    return {"generated": datetime.now(timezone.utc).strftime("%Y-%m-%d"), "skills": skills}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="只比对，不写文件")
    args = ap.parse_args()
    payload = collect()
    text = json.dumps(payload, ensure_ascii=False, indent=1) + "\n"
    if args.check:
        current = SITE.read_text(encoding="utf-8") if SITE.exists() else ""
        if current != text:
            print("docs/site/manifest.json 已过期，请运行 python3 scripts/build_site.py", file=sys.stderr)
            return 1
        print(f"site manifest ok: {len(payload['skills'])} skills")
        return 0
    SITE.parent.mkdir(parents=True, exist_ok=True)
    SITE.write_text(text, encoding="utf-8")
    print(f"wrote {SITE.relative_to(ROOT)}: {len(payload['skills'])} skills")
    return 0


if __name__ == "__main__":
    sys.exit(main())
