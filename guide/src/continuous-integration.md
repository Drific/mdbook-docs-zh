# 在持续集成中运行 `mdbook`

有许多服务，如 [GitHub 动作] 或 [GitLab CI/CD]，可用于自动测试和部署您的书。

以下内容提供了一些关于如何配置您的服务以运行 mdBook 的一般性指导。
具体的配置方法可以参见 [自动化部署] 的维基页面。

[GitHub 动作]: https://docs.github.com/en/actions
[GitLab CI/CD]: https://docs.gitlab.com/ee/ci/
[自动化部署]: https://github.com/rust-lang/mdBook/wiki/Automated-Deployment

## Installing mdBook

安装 mdBook 有几种不同的策略。
具体的方法取决于您的需求和偏好。

### Pre-compiled binaries

也许最简单的方法是使用在 [GitHub Releases 页面][发布版本] 上找到的预编译二进制文件。  
一种简单的方法是使用流行的 `curl` CLI 工具来下载可执行文件：

```sh
mkdir bin
curl -sSL https://github.com/rust-lang/mdBook/releases/download/v{{ mdbook-version }}/mdbook-v{{ mdbook-version }}-x86_64-unknown-linux-gnu.tar.gz | tar -xz --directory=bin
bin/mdbook build
```

一些关于这种方法的考虑：

* 这相对较快，并且不一定需要处理缓存。
* 这不需要安装 Rust。
* 指定一个特定的 URL 意味着你需要手动更新你的脚本以获取新版本。
  如果你希望锁定到特定版本，这可能是一个优点。
  然而，一些用户更倾向于在发布时自动获取较新版本。
* 你依赖于 GitHub CDN 是否可用。

[发布版本]: https://github.com/rust-lang/mdBook/releases

### Building from source

从源代码构建将需要安装 Rust。
一些服务已经预装了 Rust，但如果您的服务没有预装，则需要添加一个安装步骤。

在安装完 Rust 后，`cargo install` 可以用来构建和安装 mdBook。  
我们推荐使用 SemVer 版本标识符，以确保您获取到最新版的 **非破坏性** mdBook 版本。  
例如：

```sh
cargo install mdbook --no-default-features --features search --vers "^{{ mdbook-version }}" --locked
```

这包括几个推荐的选项：

* `--no-default-features` --- 禁用诸如 `mdbook serve` 所使用的 HTTP 服务器等特性，这些特性在 CI 环境中可能并不需要。
  这将显著加快构建时间。
* `--features search` --- 禁用默认特性意味着你需要手动启用你需要的特性，例如内置的 [搜索] 功能。
* `--vers "^{{ mdbook-version }}"` --- 这将安装最新版本的 `{{ mdbook-semver }}` 系列版本。
  然而，像 `{{ mdbook-semver-break }}` 之后的 semver 不兼容版本将不会被安装，因为它们可能会破坏你的构建。
  如果你已经安装了旧版本的 mdBook，Cargo 会自动升级 mdBook。
  如果你希望使用特定版本的 mdBook，请将 `^` 替换为 `=`。
* `--locked` --- 这将使用 mdBook 发布时所使用的依赖项。
  如果没有 `--locked`，它将使用所有依赖项的最新版本，这可能包含自上次发布以来的一些修复，但也可能（很少见）导致构建问题。

你可能希望调查一下缓存选项，因为构建 mdBook 可能会有些慢。

[搜索]: guide/reading.md#search

## Running tests

你可能希望每次推送更改或创建拉取请求时都使用 [mdbook test] 运行测试。
这可以用来验证书中 Rust 代码示例。

这将需要安装 Rust。
一些服务已经预装了 Rust，但如果您的服务没有预装，则需要添加一个安装步骤。

除了确保安装了适当的 Rust 版本之外，除此之外，只需在书籍目录中运行 `mdbook test` 即可。

你可能还想考虑运行其他类型的测试，比如 [mdbook-linkcheck2]，它会检查损坏的链接。  
或者如果你有自己的风格检查、拼写检查器或其他测试，可能在 CI 中运行它们会更好。

[mdbook test]: cli/test.md
[mdbook-linkcheck2]: https://github.com/marxin/mdbook-linkcheck2#continuous-integration

## Deploying

你可能希望自动部署你的书。
有些人可能希望每次有更改被推送到仓库时就进行部署，而另一些人可能只希望在特定版本被打标签时才进行部署。

你还需要了解如何将更改推送到你的网络服务的具体方法。
例如，[GitHub 页面] 只需要将输出提交到特定的 git 分支。
其他服务可能需要使用类似 SSH 的工具连接到远程服务器。

基本思路是需要运行 `mdbook build` 来生成输出，然后将文件（位于 `book` 目录中）转移到正确的位置。

然后你可能需要考虑是否需要在你的 web 服务上使任何缓存失效。

查看 [自动化部署] 的维基页面，了解各种不同服务的示例。

[GitHub 页面]: https://docs.github.com/en/pages

### 404 handling

mdBook 会自动生成一个 404 页面用于处理损坏的链接。
默认输出是一个名为 `404.html` 的文件，位于书籍的根目录下。
一些服务如 [GitHub 页面] 会自动使用此页面来处理损坏的链接。
对于其他服务，您可能需要考虑配置 Web 服务器使用此页面，因为它可以为读者提供导航，使其返回书籍。

如果你的书没有部署在域名的根目录下，那么你应该设置 [output.html.site-url] 这个选项，以便 404 页面能正常工作。
它需要知道书的部署位置，以便正确加载静态文件（如 CSS）。
例如，本指南部署在 <https://rust-lang.github.io/mdBook/>，而 `site-url` 这个设置配置如下： /no_think

```toml
# book.toml
[output.html]
site-url = "/mdBook/"
```

你可以通过在你的书目录中创建一个名为 `src/404.md` 的文件来自定义 404 页面的外观。如果你想使用不同的文件名，可以将 [output.html.input-404] 设置为不同的文件名。

[output.html.site-url]: format/configuration/renderers.md#html-renderer-options
[output.html.input-404]: format/configuration/renderers.md#html-renderer-options
