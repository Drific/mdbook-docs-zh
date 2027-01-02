# mdbook-docs-zh

> [!important]
> **非官方中文翻译（个人维护）**。这是 [mdBook] 文档的非官方中文版，与 `rust-lang/mdBook` 官方无关。翻译可能存在偏差，以 [官方英文文档][mdBook] 为准。

在线阅读：[drific-mdbook-docs.pages.dev](https://drific-mdbook-docs.pages.dev)

## 简介

[mdBook] 文档的非官方中文翻译版，个人维护。CI 自动同步 [上游][mdBook] `guide/` 目录的更新，增量翻译后重新构建站点。

- 源仓库：[Drific/mdbook-docs-zh](https://github.com/Drific/mdbook-docs-zh)
- 上游仓库：[rust-lang/mdBook][mdBook]
- 翻译模型：`Qwen/Qwen3.8-Flash-Next`（通过 ModelScope API-Inference）

## 翻译如何工作

```
上游 guide/ 更新
    │
    ▼
sync 阶段 ── 对比 .latest_build_source_commit，找出 guide/ 下的变更文件并替换
    │
    ▼
translate 阶段 ── 仅翻译变更的 .md，保留代码块 / HTML / 模板 / 链接 URL
    │
    ▼
commit 变更到本仓库 master 分支
    │
    ▼
build-guide 阶段 ── linkcheck → mdbook build → CloudFlare Pages 自动部署
```

**关键约束**：

- 所有 `.md` 文件翻译后**直接替换**为中文，仓库里不保留英文源
- 翻译时强制保留：代码块、行内代码、HTML 标签、`{{ }}` 模板、链接 URL、专有名词（mdBook / Rust / Markdown 等）
- reference-style 链接的 id 在正文和定义行必须保持一致（`[搜索]` ↔ `[搜索]: url`），否则链接失效
- 每次翻译产出一份 `translate-report.json`（成功/重试/失败），作为 workflow artifact 保留 7 天

## 报告翻译问题

在本仓库 [Issues](https://github.com/Drific/mdbook-docs-zh/issues) 里提，而不是去官方仓库提 Issue，附上：

- 页面 URL
- 对应的英文原句（或官方文档链接）
- 建议的中文译法（可选）

**注意**：直接改 `guide/src/*.md` 的译文可以立即生效，但**上游下次更新这个文件时会被重新翻译覆盖**。长期修复需要改翻译流程本身（改 prompt 或加术语表），那属于这个仓库的维护范围。

## 贡献

### 修正现有译文

见上文「报告翻译问题」。如果确定要直接改，PR 里说明是哪个文件的哪一段即可。

### 改进翻译流程

- `scripts/sync_translate.py` —— 翻译逻辑
- `scripts/check_refs.py` —— dangling ref 检查
- `.github/workflows/sync-and-translate.yml` —— 同步和翻译工作流
- `.github/workflows/build-guide.yml` —— 构建和部署工作流

**翻译流程的 prompt 在 `sync_translate.py` 的 `SYSTEM_PROMPT` 里**，有改进思路可以提 PR 或 issue 讨论。

### 跳过误报

dangling ref 检查是警告级别，不会阻断构建。如果某个文件出现误报（或确实无法修复的 dangling），在仓库根目录的 `.dr_ignore` 里加一行即可：

```toml
"relative/path/in/guide/src.md" = ["ref id"]
```

整文件跳过用 `["*"]`。

### 手动触发翻译

```
Actions → Sync and Translate Guide → Run workflow
```

`force_files` 留空 = 正常增量同步。填入英文逗号分隔的路径可强制重翻指定文件，如：

```
guide/src/format/configuration,renderers.md,guide/src/README.md
```

## 相关链接

- 构建工作流：[`build-guide.yml`](https://github.com/Drific/mdbook-docs-zh/blob/master/.github/workflows/build-guide.yml)
- 同步翻译工作流：[`sync-and-translate.yml`](https://github.com/Drific/mdbook-docs-zh/blob/master/.github/workflows/sync-and-translate.yml)
- 上游：[rust-lang/mdBook][mdBook]
- mdBook 官方文档：[rust-lang.github.io/mdBook](https://rust-lang.github.io/mdBook)

## 许可证

翻译内容源自 [mdBook](https://github.com/rust-lang/mdBook) 文档，遵循 [Mozilla Public License v2.0](https://www.mozilla.org/MPL/2.0/)。本仓库的翻译和 CI 脚本同样以 MPL-2.0 发布。

[mdBook]: https://github.com/rust-lang/mdBook