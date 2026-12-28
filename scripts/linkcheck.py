#!/usr/bin/env python3
import argparse
import json
import os
import re
import sys
from urllib.parse import unquote

LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+[^)]*)?\)")
REF_DEF_RE = re.compile(r"^\[[^\]]+\]:\s*(\S+)", re.M)

SKIP_PREFIXES = ("http://", "https://", "mailto:", "tel:", "//", "data:")


def is_external(link):
    return any(link.startswith(p) for p in SKIP_PREFIXES)


def strip_anchor(link):
    return link.split("#", 1)[0] if "#" in link else link


def collect_links(content):
    links = []
    for m in LINK_RE.finditer(content):
        links.append(m.group(1))
    for m in REF_DEF_RE.finditer(content):
        links.append(m.group(1))
    return links


def check_file(md_path, src_root, missing):
    with open(md_path, encoding="utf-8") as f:
        content = f.read()
    base = os.path.dirname(md_path)
    for link in collect_links(content):
        if is_external(link) or link.startswith("#"):
            continue
        target = unquote(strip_anchor(link))
        if not target:
            continue
        full = os.path.normpath(os.path.join(base, target))
        if os.path.exists(full):
            continue
        if not os.path.splitext(target)[1] and os.path.exists(full + ".md"):
            continue
        missing.append({
            "file": os.path.relpath(md_path, src_root),
            "link": link,
            "resolved": os.path.relpath(full, src_root),
        })


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--report", default="")
    ap.add_argument("--allow-missing", action="store_true")
    args = ap.parse_args()

    if not os.path.isdir(args.root):
        print(f"ERROR: {args.root} is not a directory", file=sys.stderr)
        sys.exit(2)

    missing = []
    for dirpath, _, filenames in os.walk(args.root):
        for fn in filenames:
            if fn.endswith(".md"):
                check_file(os.path.join(dirpath, fn), args.root, missing)

    if missing:
        print(f"Found {len(missing)} broken links:")
        for item in missing:
            print(f"  {item['file']}: [{item['link']}] -> {item['resolved']}")
    else:
        print("✓ No broken links")

    if args.report:
        with open(args.report, "w", encoding="utf-8") as f:
            json.dump({"total": len(missing), "missing": missing},
                      f, ensure_ascii=False, indent=2)

    if missing and not args.allow_missing:
        sys.exit(1)


if __name__ == "__main__":
    main()