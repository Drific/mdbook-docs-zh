#!/usr/bin/env python3
import argparse
import json
import os
import re
import subprocess
import sys
import urllib.request

STYLE_SCRIPT_RE = re.compile(r"<(style|script)\b[^>]*>.*?</\1>", re.S | re.I)
CODE_FENCE_RE = re.compile(r"```[\s\S]*?```")
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
TEMPLATE_RE = re.compile(r"\{\{[^}]+\}\}")
REF_DEF_RE = re.compile(r"^\[([^\]]+)\]:\s*(\S.*)$", re.M)
HTML_TAG_RE = re.compile(r"<[^>]+>")
LINK_RE = re.compile(r"(!?\[[^\]]*\])(\([^)\n]*\))")
REF_FULL_RE = re.compile(r"\[[^\]]+\]\[([^\]]*)\]")
REF_SHORT_RE = re.compile(r"\[([^\]]+)\](?!\(|\[|\{)")
PLACEHOLDER_RE = re.compile(r"\{(\d+)\}")
MD_EXTS = {".md"}
SYMLINK_MODE = "120000"

BODY_SYSTEM = (
    "You are a professional translator. "
    "Translate the user's Markdown content from English to Simplified Chinese.\n"
    "Rules:\n"
    "- Tokens wrapped in curly braces with a number inside are placeholders. Keep them exactly as-is.\n"
    "- Keep proper nouns unchanged: mdBook, Rust, Markdown, GitHub, MathJax, SUMMARY.md, index.hbs, init, trpl.\n"
    "- Output only the translation. No explanations, no notes, no preamble."
)

REF_ID_SYSTEM = (
    "You are a professional translator. "
    "The user gives you link reference identifiers from mdBook documentation. "
    "Translate each identifier to a natural Simplified Chinese link label.\n"
    "Rules:\n"
    "- Keep the leading numbering in your output.\n"
    "- Keep proper nouns unchanged: Rust, Markdown, MathJax, mdBook, GitHub, trpl.\n"
    "- Keep code-like identifiers unchanged (trpl, init, index.hbs).\n"
    "- Output one line per input line, format: N. translation\n"
    "- No alternatives, no explanations, no bracketed English."
)

SUMMARY_SYSTEM = (
    "You are a professional translator. "
    "The user gives you chapter titles from the table of contents of an mdBook guide. "
    "Translate each title to concise Simplified Chinese.\n"
    "Rules:\n"
    "- Keep the leading numbering in your output.\n"
    "- One short Chinese title per line.\n"
    "- Keep proper nouns unchanged: mdBook, Rust, MathJax, SUMMARY.md, index.hbs, init, Markdown.\n"
    "- No alternatives, no explanations, no bracketed English.\n"
    "- Output one line per input line, format: N. translation"
)

PROMPT_ECHO_MARKERS = [
    "专有名词保持不变",
    "仅输出",
    "不要解释",
    "占位符表示受保护",
    "Keep proper nouns",
    "Output only",
    "No explanations",
    "No preamble",
]

SUMMARY_HEADING_RE = re.compile(r"^(#{1,6}\s+)(.+)$", re.M)
SUMMARY_LINK_TITLE_RE = re.compile(r"\[([^\]]+)\](?=\()")


def run(cmd, cwd=None, check=True):
    return subprocess.run(cmd, cwd=cwd, check=check, text=True, capture_output=True)


def has_english(text):
    return any(("a" <= c <= "z") or ("A" <= c <= "Z") for c in text)


def call_model(system_prompt, user_content, translator, model, endpoint):
    if translator == "mock":
        return user_content
    if translator == "ollama":
        chat_endpoint = endpoint.replace("/api/generate", "/api/chat")
        payload = {
            "model": model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_content},
            ],
            "stream": False,
            "think": False,
        }
        req = urllib.request.Request(
            chat_endpoint,
            data=json.dumps(payload).encode(),
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=600) as resp:
            data = json.loads(resp.read().decode())
        return data.get("message", {}).get("content", "")
    raise ValueError(f"未知翻译器: {translator}")


def looks_like_prompt_echo(translated):
    return sum(1 for m in PROMPT_ECHO_MARKERS if m in translated) >= 2


def parse_numbered(text, count):
    result = {}
    for line in text.splitlines():
        m = re.match(r"^\s*(\d+)\s*[.、)．]\s*(.+)$", line)
        if m:
            idx = int(m.group(1)) - 1
            if 0 <= idx < count:
                result[idx] = m.group(2).strip()
    return result


def translate_ref_ids(text, translator, model, endpoint):
    ids = [m.group(1) for m in REF_DEF_RE.finditer(text)]
    if not ids:
        return text
    unique_ids = list(dict.fromkeys(ids))
    numbered = "\n".join(f"{i+1}. {id_}" for i, id_ in enumerate(unique_ids))
    response = call_model(
        REF_ID_SYSTEM, numbered, translator, model, endpoint
    )
    parsed = parse_numbered(response, len(unique_ids))
    if len(parsed) < len(unique_ids):
        print(f"    ⚠️ ref ids: {len(unique_ids)} expected, {len(parsed)} parsed")
    result = text
    for i, orig in enumerate(unique_ids):
        trans = parsed.get(i)
        if not trans:
            continue
        trans = trans.strip('"\'`“”')
        if trans == orig:
            continue
        result = re.sub(
            rf"^\[{re.escape(orig)}\]:", f"[{trans}]:", result, flags=re.M
        )
        result = re.sub(
            rf"\[{re.escape(orig)}\](?!\(|\[|\{{)", f"[{trans}]", result
        )
    return result


def translate_summary(text, translator, model, endpoint):
    items = []
    for m in SUMMARY_HEADING_RE.finditer(text):
        title = m.group(2).strip()
        if title.lower() == "summary":
            continue
        if has_english(title):
            items.append((m.start(2), m.end(2), title))
    for m in SUMMARY_LINK_TITLE_RE.finditer(text):
        title = m.group(1).strip()
        if has_english(title):
            items.append((m.start(1), m.end(1), title))
    items.sort()

    if not items:
        return text

    numbered = "\n".join(f"{i+1}. {t[2]}" for i, t in enumerate(items))
    response = call_model(
        SUMMARY_SYSTEM, numbered, translator, model, endpoint
    )
    parsed = parse_numbered(response, len(items))
    if len(parsed) < len(items):
        print(f"    ⚠️ summary: {len(items)} expected, {len(parsed)} parsed")
        for i in range(len(items)):
            if i not in parsed:
                print(f"        missing: {items[i][2]!r}")

    result = text
    for i in range(len(items) - 1, -1, -1):
        start, end, orig = items[i]
        trans = parsed.get(i)
        if not trans:
            continue
        trans = trans.strip('"\'`“”')
        trans = re.sub(r"^[\u4e00-\u9fffA-Za-z]+[：:]\s*", "", trans)
        if not trans or trans == orig:
            continue
        result = result[:start] + trans + result[end:]
    return result


def protect_block(block, ref_ids):
    store = []

    def ph(s):
        idx = len(store)
        store.append(s)
        return f"{{{idx}}}"

    text = block
    text = STYLE_SCRIPT_RE.sub(lambda m: ph(m.group(0)), text)
    text = CODE_FENCE_RE.sub(lambda m: ph(m.group(0)), text)
    text = INLINE_CODE_RE.sub(lambda m: ph(m.group(0)), text)
    text = TEMPLATE_RE.sub(lambda m: ph(m.group(0)), text)

    def sub_ref_def(m):
        return f"[{m.group(1)}]: {ph(m.group(2))}"
    text = REF_DEF_RE.sub(sub_ref_def, text)

    text = HTML_TAG_RE.sub(lambda m: ph(m.group(0)), text)

    def sub_link(m):
        return m.group(1) + ph(m.group(2))
    text = LINK_RE.sub(sub_link, text)

    def ph_short(m):
        if m.group(1).strip().lower() in ref_ids:
            return ph(m.group(0))
        return m.group(0)
    text = REF_SHORT_RE.sub(ph_short, text)

    def ph_full(m):
        if m.group(1).strip().lower() in ref_ids:
            return ph(m.group(0))
        return m.group(0)
    text = REF_FULL_RE.sub(ph_full, text)

    return text, store


def restore(text, store):
    def repl(m):
        i = int(m.group(1))
        if i >= len(store):
            return m.group(0)
        return store[i]
    return PLACEHOLDER_RE.sub(repl, text)


def translate_body(text, translator, model, endpoint):
    all_ref_ids = {m.group(1).strip().lower() for m in REF_DEF_RE.finditer(text)}
    blocks = text.split("\n\n")
    out = []
    for block in blocks:
        if not block.strip():
            out.append(block)
            continue
        protected, store = protect_block(block, all_ref_ids)
        remaining = PLACEHOLDER_RE.sub("", protected)
        if not has_english(remaining):
            out.append(block)
            continue
        if len(remaining.strip()) < 30:
            out.append(block)
            continue
        translated = call_model(
            BODY_SYSTEM, protected, translator, model, endpoint
        ).strip()
        if looks_like_prompt_echo(translated):
            print(f"    ⚠️ prompt echo detected, using original block")
            out.append(block)
            continue
        missing = [i for i in range(len(store)) if f"{{{i}}}" not in translated]
        if missing:
            print(f"    ⚠️ placeholder missing: {missing[:5]}")
        out.append(restore(translated, store))
    return "\n\n".join(out)


def translate_file(rel, translator, model, endpoint):
    with open(rel, encoding="utf-8") as f:
        content = f.read()
    if os.path.basename(rel) == "SUMMARY.md":
        translated = translate_summary(content, translator, model, endpoint)
    else:
        translated = translate_ref_ids(content, translator, model, endpoint)
        translated = translate_body(translated, translator, model, endpoint)
    with open(rel, "w", encoding="utf-8") as f:
        f.write(translated)


def git_show(ref, path):
    return run(["git", "show", f"{ref}:{path}"]).stdout


def git_show_bytes(ref, path):
    r = subprocess.run(["git", "show", f"{ref}:{path}"], check=True, capture_output=True)
    return r.stdout


def file_mode(ref, path):
    out = run(["git", "ls-tree", ref, "--", path]).stdout.strip()
    if not out:
        return None
    return out.split()[0]


def target_path(guide_path):
    assert guide_path.startswith("guide/")
    return guide_path


def do_sync(repo_root, changes, changed_files_path):
    changed_md = []
    for status, guide_path, _ in changes:
        rel = target_path(guide_path).strip()
        dest = os.path.join(repo_root, rel)
        if status == "D":
            if os.path.lexists(dest):
                os.remove(dest)
                print(f"删除 {rel}")
            continue
        parent = os.path.dirname(dest)
        os.makedirs(parent, exist_ok=True)
        if os.path.lexists(dest):
            os.remove(dest)
        mode = file_mode("upstream/main", guide_path)
        if mode == SYMLINK_MODE:
            link_target = git_show("upstream/main", guide_path).strip()
            os.symlink(link_target, dest)
            print(f"{status} {rel} [symlink]")
            continue
        raw = git_show_bytes("upstream/main", guide_path)
        if os.path.splitext(dest)[1] in MD_EXTS:
            with open(dest, "w", encoding="utf-8") as f:
                f.write(raw.decode("utf-8"))
            changed_md.append(rel)
            print(f"{status} {rel} [md]")
        else:
            with open(dest, "wb") as f:
                f.write(raw)
            print(f"{status} {rel}")
    existing = []
    if os.path.exists(changed_files_path):
        with open(changed_files_path, encoding="utf-8") as f:
            existing = [line.strip() for line in f if line.strip()]
    merged = existing + [r for r in changed_md if r not in existing]
    with open(changed_files_path, "w", encoding="utf-8") as f:
        for rel in merged:
            f.write(rel + "\n")
    print(f"记录变更 md: 新增 {len(changed_md)} 个，队列共 {len(merged)} 个")


def do_translate(args):
    changed_file = args.changed_files
    if args.force_files:
        md_files = [line.strip() for line in args.force_files.split(",") if line.strip()]
        remaining = []
        persist = False
    else:
        if not os.path.exists(changed_file):
            print(f"没有 {changed_file}，跳过翻译")
            return
        with open(changed_file, encoding="utf-8") as f:
            all_files = [line.strip() for line in f if line.strip()]
        if not all_files:
            print("无待翻译文件")
            return
        if args.max_files > 0:
            md_files = all_files[: args.max_files]
            remaining = all_files[args.max_files :]
        else:
            md_files = all_files
            remaining = []
        persist = True
    for rel in md_files:
        if not os.path.exists(rel):
            print(f"跳过（不存在）: {rel}")
            continue
        print(f"翻译: {rel}")
        try:
            translate_file(rel, args.translator, args.model, args.endpoint)
        except Exception as e:
            print(f"  失败: {e}")
    if persist:
        with open(changed_file, "w", encoding="utf-8") as f:
            for rel in remaining:
                f.write(rel + "\n")
        print(f"本批完成 {len(md_files)} 个，剩余 {len(remaining)} 个")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", default="sync", choices=["sync", "translate"])
    ap.add_argument("--upstream-url", default="https://github.com/rust-lang/mdBook.git")
    ap.add_argument("--translator", default="mock", choices=["mock", "ollama"])
    ap.add_argument("--model", default="hunyuan-mt")
    ap.add_argument("--endpoint", default="http://127.0.0.1:11434/api/generate")
    ap.add_argument("--commit-file", default=".latest_build_source_commit")
    ap.add_argument("--changed-files", default=".changed_md_files")
    ap.add_argument("--max-files", type=int, default=0)
    ap.add_argument("--force-files", default="")
    args = ap.parse_args()
    if args.mode == "translate":
        do_translate(args)
        return
    repo_root = os.getcwd()
    run(["git", "remote", "add", "upstream", args.upstream_url], check=False)
    run(["git", "remote", "set-url", "upstream", args.upstream_url])
    run(["git", "fetch", "upstream", "main"])
    prev_path = os.path.join(repo_root, args.commit_file)
    first_run = not os.path.exists(prev_path)
    if first_run:
        print("首次运行：全量同步 guide/")
        listing = run(
            ["git", "ls-tree", "-r", "--name-only", "upstream/main", "--", "guide/"]
        ).stdout.splitlines()
        changes = [("A", p, None) for p in listing if p]
    else:
        prev = open(prev_path).read().strip()
        run(["git", "fetch", "upstream", prev])
        raw = run(
            ["git", "diff", "--name-status", prev, "upstream/main", "--", "guide/"]
        ).stdout
        changes = []
        for line in raw.splitlines():
            parts = line.split("\t")
            if not parts:
                continue
            status = parts[0]
            if status.startswith("R") and len(parts) >= 3:
                changes.append(("D", parts[1], None))
                changes.append(("A", parts[2], None))
            elif status.startswith("C") and len(parts) >= 3:
                changes.append(("A", parts[2], None))
            elif len(parts) >= 2:
                changes.append((status[0], parts[1], None))
    if not changes:
        print("guide/ 无变更")
    do_sync(repo_root, changes, os.path.join(repo_root, args.changed_files))
    latest = run(["git", "rev-parse", "upstream/main"]).stdout.strip()
    with open(prev_path, "w", encoding="utf-8") as f:
        f.write(latest + "\n")
    print(f"更新 {args.commit_file} -> {latest}")


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as e:
        print(e.stdout, file=sys.stderr)
        print(e.stderr, file=sys.stderr)
        sys.exit(1)