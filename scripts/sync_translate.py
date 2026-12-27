#!/usr/bin/env python3
import argparse
import datetime
import json
import os
import subprocess
import sys
import urllib.request

MD_EXTS = {".md"}
SYMLINK_MODE = "120000"

SYSTEM_PROMPT = """You are a professional translator. Translate the user's Markdown from English to Simplified Chinese.

# CRITICAL: Reference-style links must stay paired

A markdown file has two kinds of reference lines that MUST use the SAME identifier:

1. In the body: `[search]` or `[search] support` — this uses the id as visible link text.
2. At the bottom: `[search]: guide/reading.md` — this defines the id.

If you translate the body to `[搜索]`, you MUST also change the definition to `[搜索]: guide/reading.md`.
If you keep the body as `[search]`, keep the definition as `[search]:`.
The two MUST match character-for-character (same Chinese characters, same spacing).

CORRECT example:
  Input body:  See [search] for details.
  Input def:   [search]: guide/reading.md
  Output body: 参见 [搜索] 了解详情。
  Output def:  [搜索]: guide/reading.md

WRONG example (this breaks the link):
  Output body: 参见 [搜索] 了解详情。    ← translated
  Output def:  [search]: guide/reading.md  ← NOT translated

Apply this to ALL reference ids in the file. Check every `[id]: url` line at the bottom and its matching `[id]` in the body.

# Template and HTML

- Keep template syntax `{{ ... }}` and `{{# ... }}` unchanged, BUT translate visible English text around them.
  Example: "Version: {{ mdbook-version }}" → "版本: {{ mdbook-version }}"
- Keep HTML tags `<style>`, `<div>`, `<span>` unchanged. Translate visible English inside them.
  Example: `<div class="mdbook-version">\\nVersion: {{ mdbook-version }}\\n</div>` → `<div class="mdbook-version">\\n版本: {{ mdbook-version }}\\n</div>`

# Markdown structure

- Translate all English text: paragraphs, headings, list items, table cells, link text, image alt text.
- Keep Markdown syntax: #, ##, **bold**, *italic*, - lists, 1. numbered lists, > blockquotes, | tables |.
- Keep fenced code blocks (``` ... ```) and inline code (`...`) unchanged.
- Keep URLs in [text](url) unchanged. Translate only the text part.
- Keep proper nouns unchanged: mdBook, Rust, Markdown, GitHub, MathJax, SUMMARY.md, index.hbs, init, trpl.

# FORBIDDEN behaviors

- Do NOT summarize the content.
- Do NOT explain what the content means.
- Do NOT produce "Here's a summary", "This section controls", "breakdown of each", or any analytical text.
- Do NOT respond in English. The output must be Chinese (except code, URLs, proper nouns).
- If the content contains configuration examples or TOML/YAML/code blocks, keep them intact — do not explain them.

# Output

- Output only the translated Markdown.
- No explanations, no notes, no preamble, no code fences around the whole output."""

PROMPT_ECHO_MARKERS = [
    "专有名词保持不变",
    "仅输出",
    "不要解释",
    "占位符表示受保护",
    "Keep proper nouns",
    "Output only",
    "No explanations",
    "No preamble",
    "CRITICAL: Reference-style",
]

META_MARKERS = [
    "Here's a summary",
    "Here is a summary",
    "breakdown of each",
    "This section configures",
    "This section controls",
    "In summary",
    "To summarize",
]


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
            "stream": True,
            "think": False,
        }
        req = urllib.request.Request(
            chat_endpoint,
            data=json.dumps(payload).encode(),
            headers={"Content-Type": "application/json"},
        )
        chunks = []
        print("    ↓ streaming...", flush=True)
        with urllib.request.urlopen(req, timeout=600) as resp:
            for raw_line in resp:
                line = raw_line.decode("utf-8").strip()
                if not line:
                    continue
                try:
                    data = json.loads(line)
                except json.JSONDecodeError:
                    continue
                msg = data.get("message") or {}
                content = msg.get("content", "")
                if content:
                    chunks.append(content)
                    sys.stdout.write(content)
                    sys.stdout.flush()
                if data.get("done"):
                    break
        sys.stdout.write("\n    ↑ done\n")
        sys.stdout.flush()
        return "".join(chunks)
    raise ValueError(f"未知翻译器: {translator}")


def looks_like_bad_translation(original, translated):
    if not translated.strip():
        return "empty output"

    cjk = sum(1 for c in translated if "\u4e00" <= c <= "\u9fff")
    total = len(translated)
    if total > 200 and cjk / total < 0.05:
        return f"mostly non-Chinese (cjk={cjk}/{total})"

    for marker in META_MARKERS:
        if marker in translated:
            return f"meta-marker: {marker!r}"

    echo_hits = [m for m in PROMPT_ECHO_MARKERS if m in translated]
    if len(echo_hits) >= 2:
        return f"prompt echo: {echo_hits[:3]}"

    return None


def translate_file(rel, translator, model, endpoint, max_attempts=2):
    with open(rel, encoding="utf-8") as f:
        content = f.read()
    if not content.strip() or not has_english(content):
        print("    skip (no English)")
        return ("skipped", "no English", 0)

    last_reason = None
    for attempt in range(1, max_attempts + 1):
        try:
            translated = call_model(
                SYSTEM_PROMPT, content, translator, model, endpoint
            ).strip()
        except Exception as e:
            last_reason = f"exception: {e}"
            print(f"    attempt {attempt}: exception {e}")
            continue

        bad = looks_like_bad_translation(content, translated)
        if bad is None:
            with open(rel, "w", encoding="utf-8") as f:
                f.write(translated + "\n")
            status = "ok" if attempt == 1 else "ok_retry"
            return (status, None, attempt)

        last_reason = bad
        print(f"    attempt {attempt}: bad ({bad})")

    return ("failed", last_reason, max_attempts)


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

    report = []
    for rel in md_files:
        if not os.path.exists(rel):
            print(f"跳过（不存在）: {rel}")
            report.append({"file": rel, "status": "missing", "attempts": 0, "reason": "file not found"})
            continue
        print(f"翻译: {rel}")
        try:
            status, reason, attempts = translate_file(
                rel, args.translator, args.model, args.endpoint
            )
            print(f"  → {status} (attempts={attempts}{', ' + reason if reason else ''})")
            report.append({
                "file": rel,
                "status": status,
                "attempts": attempts,
                "reason": reason,
            })
        except Exception as e:
            print(f"  失败: {e}")
            report.append({
                "file": rel,
                "status": "error",
                "attempts": 0,
                "reason": str(e),
            })

    if persist:
        with open(changed_file, "w", encoding="utf-8") as f:
            for rel in remaining:
                f.write(rel + "\n")
        print(f"本批完成 {len(md_files)} 个，剩余 {len(remaining)} 个")

    if args.report_file:
        report_obj = {
            "generated_at": datetime.datetime.now().isoformat(),
            "files": report,
        }
        with open(args.report_file, "w", encoding="utf-8") as f:
            json.dump(report_obj, f, ensure_ascii=False, indent=2)
        print(f"Report written: {args.report_file}")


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
    ap.add_argument("--report-file", default="")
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