#!/usr/bin/env python3
import argparse
import datetime
import os
import re
import sys
import tomllib

LINK_RE = re.compile(r"!?\[[^\]]*\]\([^)]*\)")
REF_DEF_RE = re.compile(r"^\[([^\]]+)\]:\s*(\S+)", re.M)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
FOOTNOTE_RE = re.compile(r"^\[\^")

DEFAULT_IGNORE_FILE = ".dr_ignore"

def strip_code_blocks(content):
    lines = content.split("\n")
    out = []
    fence_char = None
    fence_len = 0
    for line in lines:
        if fence_char is not None:
            if line.strip() == fence_char * fence_len:
                fence_char = None
                out.append("")
            else:
                out.append("")
            continue
        m = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if m:
            fence_char = m.group(1)[0]
            fence_len = len(m.group(1))
            out.append("")
        else:
            out.append(line)
    return "\n".join(out)

def load_ignore(path):
    if not path or not os.path.exists(path):
        return {}
    try:
        with open(path, "rb") as f:
            return tomllib.load(f)
    except Exception as e:
        print(f"WARN: failed to load ignore file {path}: {e}", file=sys.stderr)
        return {}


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


def find_dangling_in_file(md_path, src_root, ignore):
    result = []
    with open(md_path, encoding="utf-8") as f:
        content = f.read()
    content = strip_code_blocks(content)
    content = INLINE_CODE_RE.sub("", content)

    defs = set()
    for m in REF_DEF_RE.finditer(content):
        id_ = m.group(1).strip().lower()
        if FOOTNOTE_RE.match(f"[{id_}"):
            continue
        defs.add(id_)

    if not defs:
        return result

    rel = os.path.relpath(md_path, src_root).replace(os.sep, "/")
    skip_list = ignore.get(rel, [])
    if skip_list == "*" or (isinstance(skip_list, list) and "*" in skip_list):
        return result
    skip_ids = {s.lower() for s in skip_list} if isinstance(skip_list, list) else set()

    content_no_defs = REF_DEF_RE.sub("", content)
    content_no_defs = LINK_RE.sub("", content_no_defs)

    seen = set()
    for m in re.finditer(r"\[([^\]]+)\]", content_no_defs):
        raw = m.group(1)
        id_ = raw.strip().lower()
        if not id_ or id_.startswith("^"):
            continue
        after = content_no_defs[m.end():m.end() + 1]
        if after == "[":
            continue
        before = content_no_defs[m.start() - 1:m.start()] if m.start() > 0 else ""
        if before == "!":
            continue
        if id_ in ("", "x"):
            line_start = content_no_defs.rfind("\n", 0, m.start()) + 1
            prefix = content_no_defs[line_start:m.start()].rstrip()
            if prefix.endswith(("-", "*", "+")):
                continue
        if not is_ref_like(raw):
            continue
        if id_ in skip_ids:
            continue
        if id_ not in defs and id_ not in seen:
            seen.add(id_)
            result.append({"file": rel, "id": id_})
    return result


def scan_dangling(root, ignore, skip_files):
    dangling = []
    for dirpath, _, filenames in os.walk(root):
        for fn in sorted(filenames):
            if not fn.endswith(".md"):
                continue
            full_path = os.path.join(dirpath, fn)
            rel = os.path.relpath(full_path, root).replace(os.sep, "/")
            if rel in skip_files:
                continue
            dangling.extend(find_dangling_in_file(full_path, root, ignore))
    return dangling


def load_lychee_markdown(path):
    if not path or not os.path.exists(path):
        return None
    try:
        with open(path, encoding="utf-8") as f:
            content = f.read().strip()
        return content if content else None
    except Exception as e:
        print(f"WARN: failed to load lychee report {path}: {e}", file=sys.stderr)
        return None


def format_report(lychee_md, dangling):
    lines = []
    lines.append("# Link Check Report")
    lines.append("")
    lines.append(f"Generated: {datetime.datetime.now().isoformat()}")
    lines.append("")

    lines.append("## URL Links")
    lines.append("")
    lines.append("Checked by lychee. **Failures here block the build.**")
    lines.append("")
    if lychee_md:
        lines.append(lychee_md)
    else:
        lines.append("*(lychee report not available)*")
    lines.append("")

    lines.append("## Dangling Reference IDs")
    lines.append("")
    lines.append("`[id]` references in the body with no matching `[id]: url` definition. **Warnings only — do not fail the build.**")
    lines.append("")
    lines.append("To silence a specific entry, add it to `.dr_ignore` in repo root (TOML format):")
    lines.append("")
    lines.append("```toml")
    lines.append('"format/mdbook.md" = ["rust 在线游乐场"]')
    lines.append("```")
    lines.append("")
    if not dangling:
        lines.append("✓ None")
    else:
        lines.append(f"Found **{len(dangling)}** dangling refs:")
        lines.append("")
        by_file = {}
        for item in dangling:
            by_file.setdefault(item["file"], []).append(item["id"])
        for f in sorted(by_file):
            lines.append(f"### `{f}`")
            lines.append("")
            for id_ in by_file[f]:
                lines.append(f"- `[{id_}]` — referenced but not defined")
            lines.append("")

    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--lychee-report", default="")
    ap.add_argument("--output", default="linkcheck-report.md")
    ap.add_argument("--ignore-file", default=DEFAULT_IGNORE_FILE)
    ap.add_argument("--skip-files", default="")
    args = ap.parse_args()

    if not os.path.isdir(args.root):
        print(f"ERROR: {args.root} is not a directory", file=sys.stderr)
        sys.exit(2)

    ignore = load_ignore(args.ignore_file)
    if ignore:
        print(f"Loaded ignore list: {len(ignore)} entries from {args.ignore_file}")

    skip_files = {s.strip() for s in args.skip_files.split(",") if s.strip()}

    dangling = scan_dangling(args.root, ignore, skip_files)
    lychee_md = load_lychee_markdown(args.lychee_report)

    report = format_report(lychee_md, dangling)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(report)
    print(f"Report written: {args.output}")

    print()
    if lychee_md:
        print("URL links: see lychee section in report")
    else:
        print("URL links: no lychee report available")

    if dangling:
        print(f"Dangling refs: {len(dangling)} (warnings only)")
        for item in dangling:
            print(f"  ⚠ {item['file']}: [{item['id']}]")
    else:
        print("Dangling refs: ✓ none")

    sys.exit(0)


if __name__ == "__main__":
    main()