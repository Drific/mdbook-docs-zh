# 安装

有多种方式可以安装 mdBook CLI 工具。
请选择以下最适合您需求的方法之一。
如果您是为了自动部署而安装 mdBook，请查看 [持续集成] 章节，了解更多关于安装的示例。

[持续集成]: ../continuous-integration.md

## 预编译的二进制文件

可执行二进制文件可在[GitHub Releases页面][releases]上下载。
下载适用于您平台（Windows、macOS或Linux）的二进制文件并解压存档。
存档中包含一个`mdbook`可执行文件，您可以运行它来构建您的书籍。

[releases]: URL不变

为了方便运行，将二进制文件的路径添加到你的 `PATH` 中。

[发行版]: https://github.com/rust-lang/mdBook/releases

## 使用 Rust 从源代码构建

要从源代码构建 `mdbook` 可执行文件，您需要先安装 Rust 和 Cargo。
请按照 [Rust 安装页面] 上的说明进行操作。
mdBook 目前至少需要 Rust 1.91 版本。

安装 Rust 之后，可以使用以下命令来构建并安装 mdBook：

```sh
cargo install mdbook
```

这将自动从[crates.io]下载mdBook，构建它，并将其安装在Cargo的全局二进制目录（默认为`~/.cargo/bin/`）中。

你可以随时再次运行 `cargo install mdbook` 来更新到新版本。
该命令会检查是否有新版本，并在找到新版本时重新安装 mdBook。

要卸载，请运行命令 `cargo uninstall mdbook`。

[Rust安装页面]: https://www.rust-lang.org/tools/install
[crates.io]: https://crates.io/

### 安装最新主版本

发布到 crates.io 的版本会稍微滞后于托管在 GitHub 上的版本。
如果你需要最新版本，可以自己构建 mdBook 的 git 版本。
Cargo 让这变得 ***超级简单***！

```sh
cargo install --git https://github.com/rust-lang/mdBook.git mdbook
```

再次确保将 Cargo 的二进制文件目录添加到你的 `PATH` 中。

## 修改和贡献

如果您有兴趣对mdBook本身进行修改，请参阅[Contributing Guide]以获取更多信息。

[贡献指南]: https://github.com/rust-lang/mdBook/blob/main/CONTRIBUTING.md