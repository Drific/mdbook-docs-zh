# 在持续集成中运行 `mdBook`

有许多服务，如 [GitHub Actions] 或 [GitLab CI/CD]，可以用来自动测试和部署您的书籍。

以下提供了一些关于如何配置服务以运行 mdBook 的一般性指南。具体的解决方案可以在 [自动部署] 维基页面找到。

[GitHub Actions]: https://docs.github.com/en/actions
[GitLab CI/CD]: https://docs.gitlab.com/ee/ci/
[自动部署]: https://github.com/rust-lang/mdBook/wiki/Automated-Deployment

## 安装 mdBook

安装 mdBook 有几种不同的策略。具体方法取决于您的需求和偏好。

### 预编译二进制文件

使用在 [GitHub 发布页面][releases] 上找到的预编译二进制文件可能是最简单的方法。一个简单的办法是使用流行的 `curl` 命令行工具下载可执行文件：

```sh
mkdir bin
curl -sSL https://github.com/rust-lang/mdBook/releases/download/v{{ mdbook-version }}/mdbook-v{{ mdbook-version }}-x86_64-unknown-linux-gnu.tar.gz | tar -xz --directory=bin
bin/mdbook build
```

这种方法的一些考虑因素：

* 这种方法相对快速，并且不一定需要处理缓存。
* 这种方法不需要安装 Rust。
* 指定特定 URL 意味着您需要手动更新脚本来获取新版本。如果您希望锁定特定版本，这可能是一个好处。然而，一些用户更喜欢在新版本发布时自动获取。
* 您依赖于 GitHub CDN 可用。

[releases]: https://github.com/rust-lang/mdBook/releases

### 从源代码构建

从源代码构建需要安装 Rust。一些服务已经预装了 Rust，但如果您的服务没有，您需要添加一个安装步骤。

安装 Rust 之后，可以使用 `cargo install` 命令构建和安装 mdBook。我们建议使用 SemVer 版本指定符，以确保获取最新的 **非破坏性** 版本的 mdBook。例如：

```sh
cargo install mdbook --no-default-features --features search --vers "^{{ mdbook-version }}" --locked
```

这包括几个推荐的选项：

* `--no-default-features` --- 禁用如 `mdbook serve` 使用的 HTTP 服务器之类的默认功能，这些功能在 CI 中可能不需要。这将显著加快构建时间。
* `--features search` --- 禁用默认功能后，您需要手动启用所需的特性，如内置的 [搜索] 功能。
* `--vers "^{{ mdbook-version }}"` --- 这将安装 `{{ mdbook-semver }}` 版本系列的最新版本。然而，后续的不兼容版本如 `{{ mdbook-semver-break }}` 将不会安装，因为它们可能会破坏您的构建。Cargo 将自动升级 mdBook，如果您已经安装了一个较旧的版本。如果您希望锁定特定版本的 mdBook，可以将 `^` 替换为 `=`。
* `--locked` --- 这将使用 mdBook 发布时使用的依赖项。如果没有 `--locked`，它将使用所有依赖项的最新版本，这可能包括自上次发布以来的一些修复，但也可能（很少）导致构建问题。

您可能需要调查缓存选项，因为构建 mdBook 可能会比较慢。

[搜索]: guide/reading.md#search

## 运行测试

您可能希望每次推送更改或创建拉取请求时都运行 `mdbook test` 测试。这可以用来验证书籍中的 Rust 代码示例。

这需要安装 Rust。一些服务已经预装了 Rust，但如果您的服务没有，则需要添加一个安装步骤。

除了确保安装了适当版本的 Rust 之外，其余只需要运行 `mdbook test` 命令即可。

您可能还希望考虑运行其他类型的测试，如 [mdbook-linkcheck2]，这将检查断开的链接。或者，如果您有自定义的样式检查、拼写检查或其他测试，可以在 CI 中运行它们。

[`mdbook test`]: cli/test.md
[mdbook-linkcheck2]: https://github.com/marxin/mdbook-linkcheck2#continuous-integration

## 部署

您可能希望自动部署您的书籍。一些人希望每次推送更改时都部署，而另一些人则只在特定版本发布时部署。

您还需要了解如何将更改推送到您的网络服务的细节。例如，[GitHub Pages] 只需要在特定的 git 分支上提交输出即可。其他服务可能需要使用如 SSH 这样的工具连接到远程服务器。

基本步骤是运行 `mdbook build` 生成输出，然后将文件（位于 `book` 目录中）传输到正确的位置。

您可能还需要考虑是否需要清除 Web 服务上的缓存。

请参阅 [自动部署] 维基页面以获取各种不同服务的示例。

[GitHub Pages]: https://docs.github.com/en/pages

### 404 处理

mdBook 自动生成一个 404 页面用于断开链接。默认输出是一个名为 `404.html` 的文件，位于书籍的根目录。一些服务如 [GitHub Pages] 会自动使用该页面处理断开链接。对于其他服务，您可能希望配置 Web 服务器使用该页面，以提供导航，帮助读者返回书籍。

如果您的书籍不在域名的根目录下，您应该设置 [`output.html.site-url`] 选项，以确保 404 页面正常工作。它需要知道书籍部署的位置，以便正确加载静态文件（如 CSS）。例如，本指南部署在 <https://rust-lang.github.io/mdBook/>，`site-url` 选项设置如下：

```toml
# book.toml
[output.html]
site-url = "/mdBook/"
```

您可以通过创建一个名为 `src/404.md` 的文件来自定义 404 页面的外观。如果您想使用不同的文件名，可以设置 [`output.html.input-404`] 选项。

[`output.html.site-url`]: format/configuration/renderers.md#html-renderer-options
[`output.html.input-404`]: format/configuration/renderers.md#html-renderer-options
