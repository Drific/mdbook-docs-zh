# 在持续集成中运行`mdbook`

有多种服务，如[GitHub Actions]或[GitLab CI/CD]，可以用来自动测试和部署您的书。

以下提供了一些关于如何配置您的服务以运行mdBook的一般性指导。具体的操作方案可以在[Automated Deployment] wiki页面上找到。

[GitHub Actions]: https://docs.github.com/en/actions
[GitLab CI/CD]: https://docs.gitlab.com/ee/ci/
[自动化部署]: https://github.com/rust-lang/mdBook/wiki/Automated-Deployment

## 安装mdBook

有几种不同的策略可以用来安装mdBook。
具体的方法取决于你的需求和偏好。

### 预编译的二进制文件

也许最简单的方法是使用在[GitHub Releases页面][releases]上找到的预编译二进制文件。
一个简单的方法是使用流行的`curl` CLI工具下载可执行文件:

```sh
mkdir bin
curl -sSL https://github.com/rust-lang/mdBook/releases/download/v{{ mdbook-version }}/mdbook-v{{ mdbook-version }}-x86_64-unknown-linux-gnu.tar.gz | tar -xz --directory=bin
bin/mdbook build
```

对此方法的一些考虑：

* 这相对较快，不一定需要处理缓存问题。
* 这不需要安装 Rust。
* 指定特定的 URL 意味着你需要手动更新脚本以获取新版本。
  如果你希望锁定到特定版本，这可能是一个优点。
  但是，一些用户更喜欢在新版本发布时自动获取更新的版本。
* 你依赖于 GitHub CDN 的可用性。

[发布版本]: https://github.com/rust-lang/mdBook/releases

### 从源代码构建

从源代码构建需要安装 Rust。
有些服务已经预装了 Rust，但如果你的服务没有预装，你需要添加一个安装步骤。

安装 Rust 后，可以使用 `cargo install` 来构建并安装 mdBook。
我们建议使用 SemVer 版本指定符以获取 mdBook 的最新 **非破坏性** 版本。
例如：

```sh
cargo install mdbook --no-default-features --features search --vers "^{{ mdbook-version }}" --locked
```

这包括几个推荐的选项：

* `--no-default-features` --- 禁用 `mdbook serve` 使用的 HTTP 服务器等功能，这些功能在 CI 中通常不需要。
  这将显著加快构建时间。
* `--features search` --- 禁用默认功能意味着你需要手动启用你所需要的特性，例如内置的 [搜索] 功能。
* `--vers "^{{ mdbook-version }}"` --- 这将安装最新版本的 `{{ mdbook-semver }}` 版本系列。
  然而，像 `{{ mdbook-semver-break }}` 这样的不兼容版本不会被安装，因为它们可能会破坏你的构建。
  如果你已经安装了旧版本的 mdBook，Cargo 会自动升级它。
  如果你希望使用特定版本的 mdBook，请将 `^` 替换为 `=`。
* `--locked` --- 这将使用 mdBook 发布时使用的依赖项。
  不使用 `--locked` 时，它将使用最新版本的所有依赖项，这可能包括自上一个发布以来的一些修复，但也可能（很少见）导致构建问题。

你可能希望调查缓存选项，因为构建 mdBook 可能会比较慢。

[搜索]: guide/reading.md#搜索

## 运行测试

您可能希望在每次推送更改或创建拉取请求时运行[`mdbook test`]来运行测试。
这可以用来验证书中的 Rust 代码示例。

这需要安装 Rust。
某些服务已经预装了 Rust，但如果您的服务没有预装，您需要添加一个安装步骤。

除了确保安装了适当的 Rust 版本之外，只需从书籍目录中运行 `mdbook test` 即可。

您也可能希望运行其他类型的测试，例如 [mdbook-linkcheck2]，它将检查断开的链接。
或者如果您有自己的样式检查、拼写检查器或其他测试，最好在 CI 中运行它们。

[`mdbook 测试`]: cli/test.md
[mdbook-linkcheck2]: https://github.com/marxin/mdbook-linkcheck2#持续集成

## 部署

您可以自动部署您的书籍。
有些人希望在每次推送更改时都进行部署，而另一些人则希望仅在特定版本标记时进行部署。

您还需要了解如何将更改推送到您的网络服务的详细信息。
例如，[GitHub Pages]只需要将输出提交到特定的git分支。
其他服务可能需要使用SSH等工具连接到远程服务器。

基本步骤是运行 `mdbook build` 以生成输出，然后将文件（位于 `book` 目录中）传输到正确的位置。

您可能还需要考虑是否需要清除网页服务中的任何缓存。

参见[Automated Deployment] wiki页面以查看各种不同服务的示例。

[GitHub Pages]: https://docs.github.com/en/pages

### 404处理

mdBook 自动生成一个 404 页面用于处理断链。
默认输出是一个名为 `404.html` 的文件，位于书籍的根目录下。
一些服务如 [GitHub Pages] 会自动使用该页面来处理断链。
对于其他服务，您可能需要考虑配置 Web 服务器使用该页面，因为这将为读者提供导航回到书籍的路径。

如果你的书不是部署在域的根目录下，那么你应该设置[`output.html.site-url`]配置项，以便404页面能够正确工作。
它需要知道书的部署位置，以便正确加载静态文件（如CSS）。
例如，本指南部署在<https://rust-lang.github.io/mdBook/>，`site-url`配置项应该这样设置：

```toml
# book.toml
[output.html]
site-url = "/mdBook/"
```

您可以通过创建一个名为 `src/404.md` 的文件来自定义 404 页面的外观。
如果您想使用不同的文件名，可以将 [`output.html.input-404`] 设置为不同的文件名。

[`output.html.site-url`]: format/configuration/renderers.md#html-render器选项
[`output.html.input-404`]: format/configuration/renderers.md#html-render器选项