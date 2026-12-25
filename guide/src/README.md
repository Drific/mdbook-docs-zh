# 引言

<style>
    .mdbook-version {
        position: absolute;
        right: 20px;
        top: 60px;
        background-color: var(--theme-popup-bg);
        border-radius: 8px;
        padding: 2px 5px 2px 5px;
        border: 1px solid var(--theme-popup-border);
        font-size: 0.9em;
    }
</style>

<div class="mdbook-version">
版本: {{ mdbook-version }}
</div>

**mdBook** 是一个命令行工具，用于使用 Markdown 创建书籍。
它非常适合创建产品或 API 文档、教程、课程材料或任何需要干净、易于导航和可自定义呈现的内容。

* 轻量级的 [Markdown] 语法帮助您更专注于内容
* 集成的 [搜索] 功能
* 代码块的 [语法高亮] 支持多种不同的语言
* [主题] 文件允许自定义输出格式
* [预处理器] 可以提供自定义语法和修改内容的扩展
* [后端] 可以将输出渲染为多种格式
* 使用 [Rust] 编写，以实现速度、安全性和简洁性
* 自动测试 [Rust 代码示例]

本指南是mdBook生成的一个示例。
mdBook被Rust编程语言项目使用，而[Rust编程语言][trpl]一书则是mdBook的另一个优秀示例。

[Markdown]: format/markdown.md
[搜索]: guide/reading.md#search
[语法高亮]: format/theme/syntax-highlighting.md
[主题]: format/theme/index.html
[预处理器]: format/configuration/preprocessors.md
[后端]: format/configuration/renderers.md
[Rust]: https://www.rust-lang.org/
[trpl]: https://doc.rust-lang.org/book/
[Rust代码示例]: cli/test.md

## 贡献

mdBook 是免费和开源的。您可以在 [GitHub](https://github.com/rust-lang/mdBook) 上找到源代码，并将问题和功能请求发布到
[GitHub 问题跟踪器](https://github.com/rust-lang/mdBook/issues) 上。mdBook 依赖社区来修复 bug 和
添加功能：如果您希望贡献代码，请阅读
[CONTRIBUTING](https://github.com/rust-lang/mdBook/blob/main/CONTRIBUTING.md) 指南，并考虑提交
一个 [pull request](https://github.com/rust-lang/mdBook/pulls)。

## 许可协议

mdBook 源代码和文档采用 [Mozilla Public License v2.0](https://www.mozilla.org/MPL/2.0/) 发布。