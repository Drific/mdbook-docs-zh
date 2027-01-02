#!/usr/bin/env bash
# Patch guide/book.toml for the Chinese translation site.
#
# Replaces 5 fields:
#   title, language, site-url, git-repository-url, edit-url-template
#
# Behavior:
#   - Replaces the value of each field regardless of its current content
#     (sed matches `^field = ".*"` so it works whether the file is currently
#     English or already patched Chinese)
#   - Warns but does NOT fail if a field is not found in the file
#     (upstream may have removed a field — we surface it without blocking)

set -uo pipefail

FILE="${1:-guide/book.toml}"

if [[ ! -f "$FILE" ]]; then
    echo "⚠ $FILE not found, skipping patch"
    exit 0
fi

sed -i 's|^title = ".*"|title = "mdBook 文档"|' "$FILE"
sed -i 's|^language = ".*"|language = "zh-CN"|' "$FILE"
sed -i 's|^site-url = ".*"|site-url = "/"|' "$FILE"
sed -i 's|^git-repository-url = ".*"|git-repository-url = "https://github.com/Drific/mdbook-docs-zh"|' "$FILE"
sed -i 's|^edit-url-template = ".*"|edit-url-template = "https://github.com/Drific/mdbook-docs-zh/edit/master/guide/{path}"|' "$FILE"

echo "== Verify patched fields =="
check() {
    local field="$1" expected="$2"
    if grep -qF "$expected" "$FILE"; then
        echo "✓ $field"
    else
        echo "⚠ $field NOT patched (upstream value may have changed)"
    fi
}

check "title"            'title = "mdBook 文档"'
check "language"         'language = "zh-CN"'
check "site-url"         'site-url = "/"'
check "git-repository-url" 'git-repository-url = "https://github.com/Drific/mdbook-docs-zh"'
check "edit-url-template"  'edit-url-template = "https://github.com/Drific/mdbook-docs-zh/edit/master/guide/{path}"'

exit 0