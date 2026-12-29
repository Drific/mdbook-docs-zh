#!/usr/bin/env python3
import argparse
import json
import os
import re
import sys
from urllib.parse import unquote

LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+[^)]*)?\)")
REF_DEF_RE = re.compile(r"^\[([^\]]+)\]:\s*(\S+)", re.M)
CODE_FENCE_RE = re.compile(r"```[\s\S]*?```")
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
FOOTNOTE_RE = re.compile(r"^\[\^")
SKIP_PREFIXES = ("http://", "https://", "mailto:", "tel:", "//", "data:")


def is_external(link):
    return any(link.startswith(p) for p in SKIP_PREFIXES)


def strip_anchor(link):
    return link.split("#", 1)[0] if "#" in link else link


def collect_links(content):
    content = CODE_FENCE_RE.sub("", content)
    content = INLINE_CODE_RE.sub("", content)
    links = []
    for m in LINK_RE.finditer(content):
        links.append(m.group(1))
    for m in REF_DEF_RE.finditer(content):
        id_ = m.group(1).strip()
        if FOOTNOTE_RE.match(f"[{id_}"):
            continue
        links.append(m.group(2))
    return links


def resolve_candidates(base, target):
    full = os.path.normpath(os.path.join(base, target))
    candidates = [full]
    if target.endswith(".html"):
        candidates.append(full[:-5] + ".md")
        if target.endswith("index.html"):
            candidates.append(os.path.join(os.path.dirname(full), "README.md"))
    elif not os.path.splitext(target)[1]:
        candidates.append(full + ".md")
        candidates.append(os.path.join(full, "README.md"))
        candidates.append(os.path.join(full, "index.md"))
    return candidates


def is_ref_like(id_):
    if not id_:
        return False
    if len(id_) > 50:
        return False
    if any(c in id_ for c in "./\\:|{}[]<>"):
        return False
    if any(c in id_ for c in "。，！？；：,;!?"):
        return False
    if id_ != id_.strip():
        return False
    return True


def check_urls(md_path, src_root, missing):
    with open(md_path, encoding="utf-8") as f:
        content = f.read()
    base = os.path.dirname(md_path)
    for link in collect_links(content):
        if is_external(link) or link.startswith("#"):
            continue
        target = unquote(strip_anchor(link))
        if not target:
            continue
        candidates = resolve_candidates(base, target)
        if any(os.path.exists(c) for c in candidates):
            continue
        missing.append({
            "file": os.path.relpath(md_path, src_root),
            "link": link,
            "resolved": os.path.relpath(candidates[0], src_root),
        })


def check_refs(md_path, src_root, dangling):
    with open(md_path, encoding="utf-8") as f:
        content = f.read()
    content = CODE_FENCE_RE.sub("", content)
    content = INLINE_CODE_RE.sub("", content)

    defs = set()
    for m in REF_DEF_RE.finditer(content):
        id_ = m.group(1).strip().lower()
        if FOOTNOTE_RE.match(f"[{id_}"):
            continue
        defs.add(id_)

    if not defs:
        return

    content_no_defs = REF_DEF_RE.sub("", content)
    content_no_defs = re.sub(r"!?\[[^\]]*\]\([^)]*\)", "", content_no_defs)

    dangling_ids = set()
    for m in re.finditer(r"\[([^\]]+)\]", content_no_defs):
        raw = m.group(1)
        id_ = raw.strip().lower()
        if not id_ or id_.startswith("^"):
            continue

        # `[text][ref]` 的 text 部分，跳过
        after = content_no_defs[m.end():m.end() + 1]
        if after == "[":
            continue

        # 图片 `![alt]`，跳过
        before = content_no_defs[m.start() - 1:m.start()] if m.start() > 0 else ""
        if before == "!":
            continue

        # GFM 任务列表：- [x] / - [ ] / * [X] / + [ ]
        if id_ in ("", "x"):
            line_start = content_no_defs.rfind("\n", 0, m.start()) + 1
            prefix = content_no_defs[line_start:m.start()].rstrip()
            if prefix.endswith(("-", "*", "+")):
                continue

        if not is_ref_like(raw):
            continue

        if id_ not in defs:
            dangling_ids.add(id_)

    for id_ in dangling_ids:
        dangling.append({
            "file": os.path.relpath(md_path, src_root),
            "id": id_,
        })


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--report", default="")
    ap.add_argument("--allow-missing", action="store_true")
    ap.add_argument("--skip-files", default="")
    args = ap.parse_args()

    if not os.path.isdir(args.root):
        print(f"ERROR: {args.root} is not a directory", file=sys.stderr)
        sys.exit(2)

    skip_files = {s.strip() for s in args.skip_files.split(",") if s.strip()}

    missing = []
    dangling = []

    for dirpath, _, filenames in os.walk(args.root):
        for fn in filenames:
            if not fn.endswith(".md"):
                continue
            full_path = os.path.join(dirpath, fn)
            rel = os.path.relpath(full_path, args.root)
            if rel in skip_files:
                print(f"  skip: {rel}")
                continue
            check_urls(full_path, args.root, missing)
            check_refs(full_path, args.root, dangling)

    if missing:
        print(f"\nBroken URL links ({len(missing)}):")
        for item in missing:
            print(f"  {item['file']}: [{item['link']}] -> {item['resolved']}")
    if dangling:
        print(f"\nDangling ref ids ({len(dangling)}):")
        for item in dangling:
            print(f"  {item['file']}: [{item['id']}] referenced but not defined")
    if not missing and not dangling:
        print("✓ No broken links or dangling refs")

    if args.report:
        with open(args.report, "w", encoding="utf-8") as f:
            json.dump(
                {"missing_links": missing, "dangling_refs": dangling},
                f, ensure_ascii=False, indent=2,
            )

    if (missing or dangling) and not args.allow_missing:
        sys.exit(1)


if __name__ == "__main__":
    main()