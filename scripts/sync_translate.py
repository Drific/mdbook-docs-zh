#!/usr/bin/env python3
import argparse
import json
import os
import re
import subprocess
import sys
import urllib.request

PLACEHOLDER_RE = re.compile(r"\[\[P_(\d+)\]\]")
LINK_RE = re.compile(r"(!?\[[^\]]*\]\()([^)\n]+)(\))")
CODE_FENCE_RE = re.compile(r"```.*?```", re.S)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
MD_EXTS = {".md"}
SYMLINK_MODE = "120000"
MAX_SYMLINK_DEPTH = 5


def run(cmd, cwd=None, check=True):
    return subprocess.run(cmd, cwd=cwd, check=check, text=True, capture_output=True)


def add_placeholder(store, text):
    idx = len(store)
    store.append(text)
    return f"[[P_{idx}]]"


def protect(text):
    store = []

    def sub_code_fence(m):
        return add_placeholder(store, m.group(0))

    def sub_inline_code(m):
        return add_placeholder(store, m.group(0))

    def sub_link(m):
        return m.group(1) + add_placeholder(store, m.group(2)) + m.group(3)

    text = CODE_FENCE_RE.sub(sub_code_fence, text)
    text = INLINE_CODE_RE.sub(sub_inline_code, text)
    text = LINK_RE.sub(sub_link, text)
    return text, store


def restore(text, store):
    missing = []

    def repl(m):
        i = int(m.group(1))
        if i >= len(store):
            missing.append(m.group(0))
            return m.group(0)
        return store[i]

    out = PLACEHOLDER_RE.sub(repl, text)
    if missing:
        raise RuntimeError(f"模型破坏了占位符: {missing[:5]}")
    if PLACEHOLDER_RE.search(out):
        raise RuntimeError("还原后仍残留占位符")
    return out


PROMPT = """You are a professional technical translator.
Translate the following Markdown content from English to Simplified Chinese.

Rules:
- Placeholders are tokens wrapped in double square brackets, containing "P_", a digit, and nothing else. Keep every such placeholder exactly unchanged.
- Keep Markdown structure: heading levels, list markers, tables, blockquotes.
- Do not add explanations, notes, or extra whitespace.
- Output only the translated Markdown.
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
    if translator == "mock":
        return chunk
    prompt = PROMPT + "\n\n" + chunk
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


def resolve_symlink_content(ref, path):
    """沿着符号链接展开，返回最终文件的字节内容。"""
    current = path
    for _ in range(MAX_SYMLINK_DEPTH):
        mode = file_mode(ref, current)
        if mode != SYMLINK_MODE:
            return git_show_bytes(ref, current)
        target = git_show(ref, current).strip()
        base = os.path.dirname(current)
        current = os.path.normpath(os.path.join(base, target))
    raise RuntimeError(f"符号链接层数超过 {MAX_SYMLINK_DEPTH}: {path}")


def target_path(guide_path):
    assert guide_path.startswith("guide/")
    rel = guide_path[len("guide/"):]
    return rel


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--upstream-url", default="https://github.com/rust-lang/mdBook.git")
    ap.add_argument("--translator", default="mock", choices=["mock", "ollama"])
    ap.add_argument("--model", default="hunyuan-mt")
    ap.add_argument("--endpoint", default="http://127.0.0.1:11434/api/generate")
    ap.add_argument("--commit-file", default=".latest_build_source_commit")
    args = ap.parse_args()

    repo_root = os.getcwd()
    run(["git", "remote", "add", "upstream", args.upstream_url], check=False)
    run(["git", "remote", "set-url", "upstream", args.upstream_url])

    run(["git", "fetch", "upstream", "main"])

    prev_path = os.path.join(repo_root, args.commit_file)
    first_run = not os.path.exists(prev_path)

    if first_run:
        prev = None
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
    else:
        for status, guide_path, _ in changes:
            rel = target_path(guide_path).strip()
            dest = os.path.join(repo_root, rel)

            if status == "D":
                if os.path.exists(dest) or os.path.islink(dest):
                    os.remove(dest)
                    print(f"删除 {rel}")
                continue

            parent = os.path.dirname(dest)
            os.makedirs(parent, exist_ok=True)

            mode = file_mode("upstream/main", guide_path)
            raw = resolve_symlink_content("upstream/main", guide_path)
            suffix = " [symlink]"
            if mode != SYMLINK_MODE:
                suffix = ""

            if os.path.splitext(dest)[1] in MD_EXTS:
                content = raw.decode("utf-8")
                content = translate_text(content, args.translator, args.model, args.endpoint)
                with open(dest, "w", encoding="utf-8") as f:
                    f.write(content)
            else:
                with open(dest, "wb") as f:
                    f.write(raw)
            print(f"{status} {rel}{suffix}")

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