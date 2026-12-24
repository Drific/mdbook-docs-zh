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
它非常适合用于创建产品或 API 文档、教程、课程材料或任何需要干净、易于导航和可定制的展示内容。

* 轻量级 [Markdown] 语法可以帮助您更专注于内容
* 集成 [搜索] 支持
* 为多种不同语言的代码块提供 [语法高亮] 颜色
* [主题] 文件允许自定义输出的格式
* [预处理器] 可以提供自定义语法和修改内容的扩展
* [后端] 可以将输出渲染为多种格式
* 用 [Rust] 编写，以实现速度、安全性和简洁性
* [Rust 代码示例] 的自动化测试

这本指南是 mdBook 生成的一个示例。
mdBook 被 Rust 编程语言项目使用，[The Rust Programming Language][trpl] 一书是另一个 mdBook 运行的精彩示例。

[Markdown]: format/markdown.md
[search]: guide/reading.md#search
[syntax highlighting]: format/theme/syntax-highlighting.md
[theme]: format/theme/index.html
[preprocessors]: format/configuration/preprocessors.md
[backends]: format/configuration/renderers.md
[Rust]: https://www.rust-lang.org/
[trpl]: https://doc.rust-lang.org/book/
[Rust code samples]: cli/test.md

# 贡献

mdBook 是免费且开源的。您可以找到源代码在
[GitHub](https://github.com/rust-lang/mdBook)，问题和功能请求可以在
[GitHub issue tracker](https://github.com/rust-lang/mdBook/issues) 上发布。mdBook 依赖社区来修复错误和
添加功能：如果您想贡献代码，请阅读
[CONTRIBUTING](https://github.com/rust-lang/mdBook/blob/main/CONTRIBUTING.md) 指南并考虑提交
一个 [pull request](https://github.com/rust-lang/mdBook/pulls)。

## 许可证

mdBook 源代码和文档在
[Mozilla 公共许可证 v2.0](https://www.mozilla.org/MPL/2.0/) 下发布。