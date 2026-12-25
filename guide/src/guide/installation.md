# Installation

安装 mdBook CLI 工具有很多种方法。
选择下面最适合您需求的一种方法。
如果您是为自动部署安装 mdBook，请查看 [持续集成] 章节，了解更多安装示例。

[持续集成]: ../continuous-integration.md

## Pre-compiled binaries

可执行二进制文件可在 [GitHub Releases 页面][发布版本] 下载。
下载与您的平台（Windows、macOS 或 Linux）对应的二进制文件并解压归档文件。
归档文件包含一个 `mdbook` 可执行文件，您可以运行它来构建您的书籍。

为了方便运行，将二进制文件的路径添加到您的 `PATH` 中。

[发布版本]: https://github.com/rust-lang/mdBook/releases

## 使用 Rust 从源代码构建

要从源代码构建 `mdbook` 可执行文件，您首先需要安装 Rust 和 Cargo。
请按照 [Rust 安装页面] 上的说明进行操作。
mdBook 当前至少需要 Rust 1.91 版本。

一旦您安装了 Rust，可以使用以下命令来构建和安装 mdBook：

```sh
cargo install mdbook
```

这将自动从 [crates.io] 下载 mdBook，进行构建，并安装到 Cargo 的全局二进制目录中（默认为 `~/.cargo/bin/`）。

你可以随时运行 `cargo install mdbook` 来升级到新版本。
该命令会检查是否有更新的版本，如果发现有更新的版本，则会重新安装 mdBook。

卸载请运行命令 `cargo uninstall mdbook`。

[Rust 安装页面]: https://www.rust-lang.org/tools/install
[crates.io]: https://crates.io/

### 安装最新的主版本

发布到 crates.io 的版本会略微落后于 GitHub 上的版本。
如果你需要最新版本，可以自行构建 mdBook 的 git 版本。
Cargo 让这个过程 ***超级简单***！

```sh
cargo install --git https://github.com/rust-lang/mdBook.git mdbook
```

再次，请确保将 Cargo bin 目录添加到您的 `PATH` 中。

## Modifying and contributing

如果你对修改 mdBook 本身感兴趣，请查看 [贡献指南] 以获取更多信息。

[贡献指南]: https://github.com/rust-lang/mdBook/blob/main/CONTRIBUTING.md
