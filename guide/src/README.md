# 介绍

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

**mdBook** 是一个命令行工具，用于使用 Markdown 格式创建书籍。它非常适合用于编写产品文档、API 文档、教程、课程资料等需要清晰、易于导航且可定制的文档。

- **轻量级的 Markdown 语法**：让你能够更专注于内容本身。
- **内置的代码高亮支持**：可为多种编程语言的代码块添加颜色高亮效果。
- **自定义输出格式**：支持通过配置文件来调整输出内容的格式。
- **扩展性**：支持添加自定义语法和修改内容结构。
- **多种输出格式**：能够将生成的内容渲染为多种不同的格式。
- **高效且安全**：使用 Rust 语言编写，兼具高性能与安全性。
- **自动化测试**：具备完善的自动化测试机制。

本指南展示了 mdBook 的实际使用效果。Rust 编程语言项目就使用了 mdBook；另一本名为 “[The Rust Programming Language][trpl]” 的书也是 mdBook 功能的绝佳示例。

[Markdown]: format/markdown.md
[search]: guide/reading.md#search
[syntax highlighting]: format/theme/syntax-highlighting.md
[theme]: format/theme/index.html
[preprocessors]: format/configuration/preprocessors.md
[backends]: format/configuration/renderers.md
[Rust]: https://www.rust-lang.org/
[trpl]: https://doc.rust-lang.org/book/
[Rust code samples]: cli/test.md

## 贡献方式

mdBook 是免费且开源的项目。你可以在 [GitHub](https://github.com/rust-lang/mdBook) 上找到其源代码，也可以在 [GitHub 问题跟踪器](https://github.com/rust-lang/mdBook/issues) 上提交问题或提出功能请求。mdBook 的开发依赖于社区的支持——如果你想要贡献自己的力量，请阅读 [贡献指南](https://github.com/rust-lang/mdBook/blob/main/CONTRIBUTING.md)，并考虑提交一个 [Pull Request](https://github.com/rust-lang/mdBook/pulls)。

## 许可协议

mdBook 的源代码及文档遵循 [Mozilla 公共许可证 v2.0](https://www.mozilla.org/MPL/2.0/) 的规定进行发布。