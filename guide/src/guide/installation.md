# 安装

有多种方式可以安装 mdBook 命令行工具。
请选择最适合您需求的方法。
如果您是为自动部署安装 mdBook，请查看 [持续集成] 章节，了解更多安装示例。

[持续集成]: ../continuous-integration.md

## 预编译二进制文件

可执行二进制文件可以在 [GitHub Releases 页面][releases] 下载。
下载适用于您平台（Windows、macOS 或 Linux）的二进制文件并解压。
解压后的文件夹包含一个 `mdbook` 可执行文件，您可以通过该文件构建书籍。

为了便于运行，请将二进制文件路径添加到您的 `PATH` 环境变量中。

[releases]: https://github.com/rust-lang/mdBook/releases

## 使用 Rust 从源代码构建

要从源代码构建 `mdbook` 可执行文件，您需要先安装 Rust 和 Cargo。
请按照 [Rust 安装页面] 上的说明进行操作。
目前，mdBook 至少需要 Rust 版本 1.91。

安装 Rust 后，可以使用以下命令构建和安装 mdBook：

```sh
cargo install mdbook
```

此命令会自动从 [crates.io] 下载 mdBook，构建并安装到 Cargo 的全局二进制目录（默认为 `~/.cargo/bin/`）。

您可以通过再次运行 `cargo install mdbook` 更新到新版本。
该命令会检查是否有新版本，并在找到新版本时重新安装 mdBook。

要卸载，可以运行命令 `cargo uninstall mdbook`。

[Rust 安装页面]: https://www.rust-lang.org/tools/install
[crates.io]: https://crates.io/

### 安装最新主版本

发布到 crates.io 的版本可能会比 GitHub 上的版本稍微落后一点。
如果您需要最新版本，可以自行构建 mdBook 的 git 版本。
Cargo 使这 ***非常简单***！

```sh
cargo install --git https://github.com/rust-lang/mdBook.git mdbook
```

请确保将 Cargo 二进制目录添加到您的 `PATH` 环境变量中。

## 修改和贡献

如果您有兴趣对 mdBook 进行修改和贡献，请查看 [贡献指南] 了解更多详情。

[贡献指南]: https://github.com/rust-lang/mdBook/blob/main/CONTRIBUTING.md
