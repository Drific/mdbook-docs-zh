#!/usr/bin/env python3
import argparse
import json
import os
import re
import subprocess
import sys
import urllib.request

PLACEHOLDER_RE = re.compile(r"@@P_(\d+)@@")
LINK_RE = re.compile(r"(!?\[[^\]]*\]\()([^)\n]+)(\))")
CODE_FENCE_RE = re.compile(r"```.*?```", re.S)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
STYLE_SCRIPT_RE = re.compile(r"<(style|script)\b[^>]*>.*?</\1>", re.S | re.I)
REF_DEF_RE = re.compile(r"^\[([^\]]+)\]:\s*(\S.*)$", re.M)
HTML_TAG_RE = re.compile(r"</?[a-zA-Z][a-zA-Z0-9-]*(?:\s[^<>]*)?/?>")
REF_LINK_FULL_RE = re.compile(r"\[[^\]]+\]\[[^\]]*\]")
REF_LINK_SHORT_RE = re.compile(r"\[([^\]]+)\](?!\()")
SUMMARY_LINE_RE = re.compile(r"^(\s*[-*]\s*\[)([^\]]+)(\]\([^)]+\))(\s*)$", re.M)
MD_EXTS = {".md"}
SYMLINK_MODE = "120000"


def run(cmd, cwd=None, check=True):
    return subprocess.run(cmd, cwd=cwd, check=check, text=True, capture_output=True)


def add_placeholder(store, text):
    idx = len(store)
    store.append(text)
    return f"@@P_{idx}@@"


def protect(text):
    store = []

    def ph(s):
        return add_placeholder(store, s)

    ref_ids = set()
    for m in REF_DEF_RE.finditer(text):
        ref_ids.add(m.group(1).strip().lower())

    text = STYLE_SCRIPT_RE.sub(lambda m: ph(m.group(0)), text)
    text = CODE_FENCE_RE.sub(lambda m: ph(m.group(0)), text)
    text = INLINE_CODE_RE.sub(lambda m: ph(m.group(0)), text)
    text = REF_DEF_RE.sub(lambda m: ph(m.group(0)), text)
    text = HTML_TAG_RE.sub(lambda m: ph(m.group(0)), text)

    def sub_link(m):
        return m.group(1) + ph(m.group(2)) + m.group(3)

    text = LINK_RE.sub(sub_link, text)
    text = REF_LINK_FULL_RE.sub(lambda m: ph(m.group(0)), text)

    def sub_ref_short(m):
        id_ = m.group(1).strip().lower()
        if id_ in ref_ids:
            return ph(m.group(0))
        return m.group(0)

    text = REF_LINK_SHORT_RE.sub(sub_ref_short, text)
    return text, store


def restore(text, store):
    missing = []
    used = set()

    def repl(m):
        i = int(m.group(1))
        used.add(i)
        if i >= len(store):
            missing.append(m.group(0))
            return m.group(0)
        return store[i]

    out = PLACEHOLDER_RE.sub(repl, text)
    if missing:
        raise RuntimeError(f"模型生成了不存在的占位符: {missing[:5]}")
    if PLACEHOLDER_RE.search(out):
        raise RuntimeError("还原后仍残留占位符")
    unused = [i for i in range(len(store)) if i not in used]
    if unused:
        print(
            f"⚠️ 有 {len(unused)} 个占位符未出现在译文中: "
            + ", ".join(store[i][:40].replace("\n", "\\n") for i in unused[:3])
        )
    return out


PROMPT = """You are a professional technical translator.
Translate the following Markdown content from English to Simplified Chinese.

Rules:
- Placeholders are tokens wrapped in @@ and @@ containing "P_" and a digit. 
  For example: @@P_0@@. Keep every placeholder EXACTLY unchanged, 
  including the @@ delimiters and the number. Never delete or translate them.
- Do NOT rewrite or restructure the document. Preserve every list marker (*, -, +, 1.), 
  heading level (#, ##, ###), table alignment, and blockquote.
- Do NOT wrap HTML tags in code fences. If you see raw HTML like <style> or <div>, leave it as-is.
- Do NOT add or remove blank lines, list items, or paragraphs.
- Keep template syntax like {{ ... }} and {{# ... }} unchanged.
- Output only the translated Markdown. Do not add explanations or notes.
"""


def translate_text(text, translator, model, endpoint):
    text, store = protect(text)
    if not text.strip():
        return text
    chunks = split_chunks(text, 5000)
    out_chunks = []
    for chunk in chunks:
        translated = call_model(chunk, translator, model, endpoint)
        out_chunks.append(translated.strip())
    result = "\n\n".join(out_chunks)
    return restore(result, store)


def split_chunks(text, max_len):
    if len(text) <= max_len:
        return [text]
    parts = text.split("\n\n")
    chunks, cur = [], ""
    for p in parts:
        if len(cur) + len(p) + 2 > max_len and cur:
            chunks.append(cur)
            cur = p
        else:
            cur = f"{cur}\n\n{p}" if cur else p
    if cur:
        chunks.append(cur)
    return chunks


def call_model(chunk, translator, model, endpoint):
    prompt = PROMPT + "\n\n" + chunk
    return call_model_direct(prompt, translator, model, endpoint)


def call_model_direct(prompt, translator, model, endpoint):
    if translator == "mock":
        return prompt.rsplit("\n\n", 1)[-1]
    if translator == "ollama":
        payload = {"model": model, "prompt": prompt, "stream": False}
        req = urllib.request.Request(
            endpoint,
            data=json.dumps(payload).encode(),
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=600) as resp:
            data = json.loads(resp.read().decode())
        return data.get("response", "")
    raise ValueError(f"未知翻译器: {translator}")


def translate_summary_title(text, translator, model, endpoint):
    """翻译单个 SUMMARY 链接标题，输出纯文本。"""
    prompt = (
        "Translate the following English title to Simplified Chinese. "
        "Output ONLY the translation. "
        "No quotes, no asterisks, no brackets, no parentheses, no explanations, "
        "no markdown formatting.\n\n"
        f"{text}"
    )
    translated = call_model_direct(prompt, translator, model, endpoint).strip()
    translated = translated.replace("\n", " ").strip()
    translated = translated.strip("\"'`")
    # 去掉可能的粗体/斜体包裹
    while len(translated) > 4 and (
        (translated.startswith("**") and translated.endswith("**"))
        or (translated.startswith("*") and translated.endswith("*"))
    ):
        if translated.startswith("**"):
            translated = translated[2:-2].strip()
        else:
            translated = translated[1:-1].strip()
    # 防止破坏链接语法的字符
    translated = translated.replace("[", "【").replace("]", "】")
    translated = translated.replace("(", "（").replace(")", "）")
    return translated or text


def translate_summary(content, translator, model, endpoint):
    """只替换 SUMMARY 行的链接文字，其余字符完全不动。"""
    def repl(m):
        prefix, text, suffix, tail = m.groups()
        translated = translate_summary_title(text, translator, model, endpoint)
        return prefix + translated + suffix + tail

    return SUMMARY_LINE_RE.sub(repl, content)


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
            print(f"{status} {rel} [symlink -> {link_target}]")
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


def translate_one(rel, args):
    with open(rel, encoding="utf-8") as f:
        content = f.read()
    if os.path.basename(rel) == "SUMMARY.md":
        translated = translate_summary(content, args.translator, args.model, args.endpoint)
    else:
        translated = translate_text(content, args.translator, args.model, args.endpoint)
    with open(rel, "w", encoding="utf-8") as f:
        f.write(translated)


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
        translate_one(rel, args)
        print(f"翻译: {rel}")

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
    ap.add_argument("--max-files", type=int, default=0,
                    help="本次最多翻译的文件数，0 表示不限制")
    ap.add_argument("--force-files", default="",
                    help="逗号分隔的文件列表，跳过队列直接翻译，不写回进度文件")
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