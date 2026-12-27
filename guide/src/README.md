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
它非常适合用于创建产品或 API 文档、教程、课程材料或任何需要清晰、易于导航和自定义呈现的内容。

* 轻量级 [Markdown] 语法帮助您更多地关注内容
* 集成 [搜索] 支持
* 多种编程语言的 [代码块高亮] 颜色
* [主题] 文件允许自定义输出格式
* [预处理器] 可以为自定义语法和内容修改提供扩展
* [后端] 可以将输出渲染为多种格式
* 使用 [Rust] 编写，速度快、安全、简单
* 自动测试 [Rust 代码示例]

本指南是 mdBook 所创建内容的一个示例。
mdBook 用于 Rust 编程语言项目，而 [The Rust Programming Language][trpl] 书籍是另一个很好的 mdBook 实例。

[Markdown]: format/markdown.md
[搜索]: guide/reading.md#search
[代码块高亮]: format/theme/syntax-highlighting.md
[主题]: format/theme/index.html
[预处理器]: format/configuration/preprocessors.md
[后端]: format/configuration/renderers.md
[Rust]: https://www.rust-lang.org/
[trpl]: https://doc.rust-lang.org/book/
[Rust 代码示例]: cli/test.md

## 贡献

mdBook 是免费且开源的。您可以从 [GitHub](https://github.com/rust-lang/mdBook) 查找源代码，并在 [GitHub 问题跟踪器](https://github.com/rust-lang/mdBook/issues) 上提交问题和功能请求。mdBook 依靠社区来修复 bug 和添加功能：如果您希望做出贡献，请阅读 [CONTRIBUTING](https://github.com/rust-lang/mdBook/blob/main/CONTRIBUTING.md) 指南并考虑提交一个 [拉取请求](https://github.com/rust-lang/mdBook/pulls)。

## 许可证

mdBook 源代码和文档根据 [Mozilla Public License v2.0](https://www.mozilla.org/MPL/2.0/) 发布。
