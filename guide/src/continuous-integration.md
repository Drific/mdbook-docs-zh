# 在持续集成中运行 `mdBook`

有许多服务，如 [GitHub Actions] 或 [GitLab CI/CD]，可以用来自动测试和部署您的书。

以下提供了一些关于如何配置您的服务以运行 mdBook 的一般性指南。具体的做法可以在 [自动部署] wiki 页面中找到。

[GitHub Actions]: https://docs.github.com/en/actions
[GitLab CI/CD]: https://docs.gitlab.com/ee/ci/
[自动部署]: https://github.com/rust-lang/mdBook/wiki/Automated-Deployment

## 安装 mdBook

安装 mdBook 有许多不同的策略，具体的方法取决于您的需求和偏好。

### 使用预编译的二进制文件

可能最简单的方法是使用在 [GitHub Releases 页][releases] 上提供的预编译二进制文件。简单的方法是使用流行的 `curl` 命令行工具下载可执行文件：

```sh
mkdir bin
curl -sSL https://github.com/rust-lang/mdBook/releases/download/v{{ mdbook-version }}/mdbook-v{{ mdbook-version }}-x86_64-unknown-linux-gnu.tar.gz | tar -xz --directory=bin
bin/mdbook build
```

此方法的一些注意事项：

* 这种方法相对较快，不需要处理缓存。
* 这不需要安装 Rust。
* 指定特定的 URL 表示您需要手动更新脚本来获取新版本。
  这可能是一个好处，如果您想锁定到特定版本。
  但是，一些用户更喜欢在新版本发布时自动获取更新。
* 您依赖于 GitHub CDN 可用。

[releases]: https://github.com/rust-lang/mdBook/releases

### 从源代码构建

从源代码构建将需要安装 Rust。一些服务预装了 Rust，但如果您的服务没有，您需要添加一个安装它的步骤。

安装 Rust 后，可以使用 `cargo install` 构建和安装 mdBook。我们建议使用 SemVer 版本说明符，以确保您获得最新的 **非破坏性** 版本的 mdBook。例如：

```sh
cargo install mdbook --no-default-features --features search --vers "^{{ mdbook-version }}" --locked
```

这包括几个推荐选项：

* `--no-default-features` —— 禁用如用于 `mdbook serve` 的 HTTP 服务器等您可能不需要的特性。
  这将大大加快构建时间。
* `--features search` —— 禁用默认特性意味着您需要手动启用您需要的特性，例如内置的 [搜索] 功能。
* `--vers "^{{ mdbook-version }}"` —— 这将安装 `{{ mdbook-semver }}` 版本系列的最新版本。
  然而，如 `{{ mdbook-semver-break }}` 这样的不兼容版本不会被安装，因为它们可能会破坏您的构建。
  Cargo 将在您已经安装了旧版本的情况下自动升级 mdBook。
  如果您希望坚持特定版本的 mdBook，请将 `^` 替换为 `=`。
* `--locked` —— 这将使用 mdBook 发布时使用的依赖项。
  不使用 `--locked`，则会使用所有依赖项的最新版本，这可能会包括自上一次发布以来的一些修复，但也可能（很少）导致构建问题。

您可能希望研究缓存选项，因为构建 mdBook 可能相当慢。

[搜索]: guide/reading.md#search

## 运行测试

您可能希望每次推送更改或创建拉取请求时使用 [`mdbook test`] 运行测试。
这可以用来验证书中的 Rust 代码示例。

这需要安装 Rust。一些服务预装了 Rust，但如果您的服务没有，您需要添加一个安装它的步骤。

除了确保安装了适当版本的 Rust 之外，只需要运行 `mdbook test` 即可。

您也可能希望考虑运行其他类型的测试，例如 [mdbook-linkcheck2]，它会检查断链。
或者，如果您有自己的风格检查、拼写检查或其他测试，您可能希望在 CI 中运行它们。

[`mdbook test`]: cli/test.md
[mdbook-linkcheck2]: https://github.com/marxin/mdbook-linkcheck2#continuous-integration

## 部署

您可能希望自动部署您的书。
有些人可能希望每次推送更改时都部署，而其他人可能只希望在标记特定版本时才部署。

您还需要了解如何将更改推送到您的 Web 服务的具体细节。
例如，[GitHub Pages] 只需要将输出提交到特定的 git 分支。
其他服务可能需要使用如 SSH 连接到远程服务器。

基本步骤是运行 `mdbook build` 以生成输出，然后将文件（位于 `book` 目录）传输到正确的位置。

然后，您可能希望考虑是否需要清除您的 Web 服务的缓存。

请参阅 [自动部署] wiki 页面以获取各种不同服务的具体示例。

[GitHub Pages]: https://docs.github.com/en/pages

### 404 处理

mdBook 自动为断链生成一个 404 页面。
默认输出是书的根目录中的名为 `404.html` 的文件。
某些服务如 [GitHub Pages] 会自动使用此页面进行断链。
对于其他服务，您可能希望考虑配置 Web 服务器使用此页面，因为它会为读者提供导航回到书中的功能。

如果您的书没有部署在域的根目录中，那么您应该设置 [`output.html.site-url`] 设置，以确保 404 页面正常工作。
它需要知道书的部署位置，以便正确加载静态文件（如 CSS）。
例如，本指南部署在 <https://rust-lang.github.io/mdBook/>，并且 `site-url` 设置配置如下：

```toml
# book.toml
[output.html]
site-url = "/mdBook/"
```

您可以自定义 404 页面的外观，通过在书的目录中创建一个名为 `src/404.md` 的文件来实现。
如果您想使用不同的文件名，可以设置 [`output.html.input-404`] 到不同的文件名。

[`output.html.site-url`]: format/configuration/renderers.md#html-renderer-options
[`output.html.input-404`]: format/configuration/renderers.md#html-renderer-options
