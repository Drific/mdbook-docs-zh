> [!IMPORTANT]
> 这是[mdBook] 文档的非官方中文翻译版站点，个人维护，与[官方][mdBook]无关。CI 自动同步 [上游][mdBook] `guide/` 目录的更新，增量翻译（AI）后重新构建站点。

[mdBook]: https://github.com/rust-lang/mdBook

# 简介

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
版本：{{ mdbook-version }}
</div>

**mdBook** 是一个用于使用 Markdown 创建书籍的命令行工具。
它非常适合制作产品或 API 文档、教程、课程材料，或任何需要简洁、易于导航且可自定义的呈现形式的内容。

* 轻量级的 [Markdown] 语法可帮助你更专注于内容
* 集成 [搜索] 支持
* 为多种语言的代码块提供彩色 [语法高亮]
* [主题] 文件允许自定义输出格式
* [预处理器] 可提供用于自定义语法和修改内容的扩展
* [后端] 可将输出渲染为多种格式
* 使用 [Rust] 编写，兼具速度、安全性和简洁性
* 对 [Rust 代码示例] 进行自动化测试

本指南就是 mdBook 生成效果的一个示例。
mdBook 由 Rust 编程语言项目使用，而 [《Rust 程序设计语言》][trpl] 这本书也是 mdBook 实际应用的又一个优秀示例。

[Markdown]: format/markdown.md
[搜索]: guide/reading.md#search
[语法高亮]: format/theme/syntax-highlighting.md
[主题]: format/theme/index.html
[预处理器]: format/configuration/preprocessors.md
[后端]: format/configuration/renderers.md
[Rust]: https://www.rust-lang.org/
[trpl]: https://doc.rust-lang.org/book/
[Rust 代码示例]: cli/test.md

## 贡献

mdBook 免费且开源。你可以在
[GitHub](https://github.com/rust-lang/mdBook) 上找到源代码，并且可以在
[GitHub 问题追踪器](https://github.com/rust-lang/mdBook/issues) 上发布问题和功能请求。mdBook 依靠社区来修复错误和
添加功能：如果你希望贡献代码，请阅读
[贡献指南](https://github.com/rust-lang/mdBook/blob/main/CONTRIBUTING.md) 并考虑提交
[拉取请求](https://github.com/rust-lang/mdBook/pulls)。

## 许可证

mdBook 源代码和文档采用
[Mozilla 公共许可证 v2.0](https://www.mozilla.org/MPL/2.0/) 发布。
