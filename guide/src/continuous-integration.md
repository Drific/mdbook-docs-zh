# 在持续集成中运行 `mdbook`

有许多服务可用于自动测试和部署你的书籍，例如 [GitHub Actions] 或 [GitLab CI/CD]。

下文提供了关于如何配置你的服务以运行 mdBook 的一些通用指南。
具体方法可在 [自动部署] wiki 页面中找到。

[GitHub Actions]: https://docs.github.com/en/actions
[GitLab CI/CD]: https://docs.gitlab.com/ee/ci/
[自动部署]: https://github.com/rust-lang/mdBook/wiki/Automated-Deployment

## 安装 mdBook

有几种不同的安装 mdBook 策略。
具体方法取决于你的需求和偏好。

### 预编译二进制文件

也许最简单的方法是使用 [GitHub 发布页面][发布] 上的预编译二进制文件。
一种简单的方法是使用常用的 `curl` 命令行工具下载可执行文件：

```sh
mkdir bin
curl -sSL https://github.com/rust-lang/mdBook/releases/download/v{{ mdbook-version }}/mdbook-v{{ mdbook-version }}-x86_64-unknown-linux-gnu.tar.gz | tar -xz --directory=bin
bin/mdbook build
```

这种方式的几点考虑：

* 这种方式相对较快，并且不一定需要处理缓存。
* 这种方式不需要安装 Rust。
* 指定特定 URL 意味着你必须手动更新脚本才能获取新版本。
  如果你想锁定到特定版本，这可能是一种优势。
  然而，有些用户更希望在发布新版本时自动获取新版本。
* 你依赖于 GitHub CDN 可用。

[发布]: https://github.com/rust-lang/mdBook/releases

### 从源代码构建

从源代码构建需要安装 Rust。
一些服务已经预装了 Rust，但如果你的服务没有预装，你将需要添加一个安装步骤。

安装 Rust 后，可以使用 `cargo install` 来构建并安装 mdBook。
我们建议使用 SemVer 版本说明符，这样你就能获得最新的 **非破坏性** 版本 mdBook。
例如：

```sh
cargo install mdbook --no-default-features --features search --vers "^{{ mdbook-version }}" --locked
```

这包含了几项推荐选项：

* `--no-default-features` --- 禁用诸如 `mdbook serve` 使用的 HTTP 服务器等功能，这些功能在 CI 上很可能不需要。
  这会显著加快构建速度。
* `--features search` --- 禁用默认功能意味着你应该随后手动启用你需要的功能，例如内置的 [搜索] 功能。
* `--vers "^{{ mdbook-version }}"` --- 这将安装 `{{ mdbook-semver }}` 版本系列中的最新版本。
  但是，像 `{{ mdbook-semver-break }}` 这样的语义版本不兼容版本不会被安装，因为它们可能会破坏你的构建。
  如果你已经安装了旧版本，Cargo 会自动升级 mdBook。
  如果你想坚持使用特定版本的 mdBook，请将 `^` 替换为 `=`。
* `--locked` --- 这将使用 mdBook 发布时所使用的依赖项。
  如果不使用 `--locked`，它将使用所有依赖项的最新版本，这些版本可能包含自上次发布以来的一些修复，但（很少）也可能导致构建问题。

你可能需要调查缓存选项，因为构建 mdBook 可能有点慢。

[搜索]: guide/reading.md#search

## 运行测试

你可能希望每次推送更改或创建拉取请求时都使用 [`mdbook test`] 运行测试。
这可用于验证书中 Rust 代码示例。

这需要安装 Rust。
一些服务已经预装了 Rust，但如果你的服务没有预装，你将需要添加一个安装步骤。

除了确保安装了适当的 Rust 版本外，基本上只需在书籍目录中运行 `mdbook test`。

你可能还会考虑运行其他类型的测试，例如 [mdbook-linkcheck2]，它会检查失效链接。
或者，如果你有自己风格检查、拼写检查器或任何其他测试，最好在 CI 中运行它们。

[`mdbook test`]: cli/test.md
[mdbook-linkcheck2]: https://github.com/marxin/mdbook-linkcheck2#continuous-integration

## 部署

你可能希望自动部署你的书籍。
有些人可能希望每次推送更改时都这样做，而其他人可能希望仅在标记特定发布版本时部署。

你还需要了解如何将更改推送到你的 Web 服务的具体方式。
例如，[GitHub Pages] 只需要将输出提交到特定的 git 分支。
其他服务可能需要使用 SSH 之类的技术连接到远程服务器。

基本步骤是，你需要运行 `mdbook build` 来生成输出，然后将文件（位于 `book` 目录中）传输到正确位置。

然后你可能需要考虑是否需要在 Web 服务上失效任何缓存。

有关各种服务的示例，请参阅 [自动部署] wiki 页面。

[GitHub Pages]: https://docs.github.com/en/pages

### 404 处理

mdBook 会自动生成一个 404 页面，用于处理失效链接。
默认输出是一个位于书籍根目录、名为 `404.html` 的文件。
一些服务（例如 [GitHub Pages]）会自动将此页面用于失效链接。
对于其他服务，你可能希望考虑配置 Web 服务器使用此页面，因为它会为读者提供导航，使其能够返回书籍。

如果你的书籍没有部署在域名根目录，则应设置 [`output.html.site-url`] 设置，以便 404 页面正常工作。
它需要知道书籍部署在哪里，才能正确加载静态文件（如 CSS）。
例如，本指南部署在 <https://rust-lang.github.io/mdBook/>，并且 `site-url` 设置配置如下：

```toml
# book.toml
[output.html]
site-url = "/mdBook/"
```

你可以通过在书中创建名为 `src/404.md` 的文件来自定义 404 页面的外观。
如果你想使用不同的文件名，可以将 [`output.html.input-404`] 设置为不同的文件名。

[`output.html.site-url`]: format/configuration/renderers.md#html-renderer-options
[`output.html.input-404`]: format/configuration/renderers.md#html-renderer-options
