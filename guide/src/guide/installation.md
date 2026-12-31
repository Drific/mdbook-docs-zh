# 安装

安装 mdBook CLI 工具的方式有多种。
选择下方最适合你的方式。
如果你正在为自动部署安装 mdBook，请查看 [持续集成] 章节以获取更多安装示例。

[持续集成]: ../continuous-integration.md

## 预编译二进制文件

可执行的二进制文件可在 [GitHub 发布版本页面][发布版本] 下载。
下载适合你平台（Windows、macOS 或 Linux）的二进制文件并解压归档文件。
归档文件包含一个 `mdbook` 可执行文件，你可以运行它来构建你的书籍。

为了方便运行，请将二进制文件的路径添加到 `PATH`。

[发布版本]: https://github.com/rust-lang/mdBook/releases

## 使用 Rust 从源码构建

要从源码构建 `mdbook` 可执行文件，你首先需要安装 Rust 和 Cargo。
请按照 [Rust 安装页面] 上的说明操作。
mdBook 目前需要至少 Rust 1.91 版本。

安装 Rust 后，可以使用以下命令构建并安装 mdBook：

```sh
cargo install mdbook
```

这会自动从 [crates.io] 下载 mdBook、构建它，并将其安装到 Cargo 的全局二进制目录（默认 `~/.cargo/bin/`）。

想更新到新版本时，随时可以再次运行 `cargo install mdbook`。
该命令会检查是否有新版本，并在发现新版本时重新安装 mdBook。

要卸载，运行命令 `cargo uninstall mdbook`。

[Rust 安装页面]: https://www.rust-lang.org/tools/install
[crates.io]: https://crates.io/

### 安装最新的 main 版本

发布到 crates.io 的版本会略微落后于托管在 GitHub 上的版本。
如果你需要最新版本，可以自行构建 mdBook 的 git 版本。
Cargo 让这变得 ***超级简单***！

```sh
cargo install --git https://github.com/rust-lang/mdBook.git mdbook
```

同样，请确保将 Cargo 的 bin 目录添加到你的 `PATH`。

## 修改与贡献

如果你有兴趣修改 mdBook 本身，请查看 [贡献指南] 获取更多信息。

[贡献指南]: https://github.com/rust-lang/mdBook/blob/main/CONTRIBUTING.md
