# Introduction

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
Version: {{ mdbook-version }}
</div>

**mdBook** 是一个命令行工具，用于使用 Markdown 创建书籍。  
它非常适合用于创建产品或 API 文档、教程、课程材料或任何需要干净、易于导航且可定制的呈现内容。

* 轻量级 [Markdown] 语法帮助你更专注于内容  
* 集成 [搜索] 支持  
* 为多种不同语言的代码块提供 [语法高亮] 颜色高亮  
* [主题] 文件允许自定义输出格式  
* [预处理器] 可以提供自定义语法扩展和内容修改  
* [后端] 可以将输出渲染为多种格式  
* 用 [Rust] 编写，以实现速度、安全性和简洁性  
* [Rust 代码示例] 的自动化测试

本指南是 mdBook 生成内容的一个示例。
mdBook 被 Rust 编程语言项目使用，[《Rust 编程语言》][trpl] 书是另一个 mdBook 运行的精彩示例。

[Markdown]: format/markdown.md
[搜索]: guide/reading.md#search
[语法高亮]: format/theme/syntax-highlighting.md
[主题]: format/theme/index.html
[预处理器]: format/configuration/preprocessors.md
[后端]: format/configuration/renderers.md
[Rust]: https://www.rust-lang.org/
[trpl]: https://doc.rust-lang.org/book/
[Rust 代码示例]: cli/test.md

## Contributing

mdBook 是免费且开源的。你可以从
[GitHub](https://github.com/rust-lang/mdBook) 找到源代码，问题和功能请求可以在
[GitHub issue tracker](https://github.com/rust-lang/mdBook/issues) 上提交。mdBook 依赖社区来修复错误和
添加功能：如果你想贡献，请阅读
[CONTRIBUTING](https://github.com/rust-lang/mdBook/blob/main/CONTRIBUTING.md) 指南并考虑提交
一个 [pull request](https://github.com/rust-lang/mdBook/pulls)。

## License

mdBook 的源代码和文档采用
[Mozilla 公共许可证 v2.0](https://www.mozilla.org/MPL/2.0/) 发布。