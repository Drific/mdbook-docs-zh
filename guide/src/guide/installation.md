# 安装

安装 mdBook 命令行工具有多种方法。选择适合您的需求的任意一种方法。
如果您是为自动部署安装 mdBook，请查看 [持续集成] 章节以获取更多安装示例。

[持续集成]: ../continuous-integration.md

## 预编译的二进制文件

在 [GitHub Releases 页面][releases] 上可以下载可执行二进制文件。
下载适用于您平台（Windows、macOS 或 Linux）的二进制文件并解压存档。
存档中包含一个 `mdbook` 可执行文件，您可以运行它来构建书籍。

为了方便运行，将二进制文件的路径添加到您的 `PATH` 中。

[releases]: https://github.com/rust-lang/mdBook/releases

## 使用 Rust 从源代码构建

要从源代码构建 `mdbook` 可执行文件，您需要先安装 Rust 和 Cargo。
请遵循 [Rust 安装页面] 上的说明。
mdBook 当前至少需要 Rust 版本 1.91。

安装 Rust 后，可以使用以下命令来构建和安装 mdBook：

```sh
cargo install mdbook
```

这将从 [crates.io] 自动下载 mdBook，构建并安装到 Cargo 的全局二进制目录中（默认为 `~/.cargo/bin/`）。

您可以在需要更新到新版本时再次运行 `cargo install mdbook`。
此命令将检查是否有新版本，如果发现新版本，则重新安装 mdBook。

要卸载，请运行命令 `cargo uninstall mdbook`。

[Rust 安装页面]: https://www.rust-lang.org/tools/install
[crates.io]: https://crates.io/

### 安装最新主版本

发布到 crates.io 的版本会稍微滞后于 GitHub 上托管的版本。
如果您需要最新版本，可以自行构建 mdBook 的 Git 版本。
Cargo 使这 ***非常简单***！

```sh
cargo install --git https://github.com/rust-lang/mdBook.git mdbook
```

同样，确保将 Cargo 二进制目录添加到您的 `PATH` 中。

## 修改和贡献

如果您有兴趣对 mdBook 本身进行修改，请查看 [贡献指南] 以获取更多信息。

[贡献指南]: https://github.com/rust-lang/mdBook/blob/main/CONTRIBUTING.md
