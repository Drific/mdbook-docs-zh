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

<div class="mdbook-version">
版本: {{ mdbook-version }}
</div>

**mdBook** 是一个命令行工具，用于使用 Markdown 创建书籍。  
它非常适合用于创建产品或 API 文档、教程、课程材料或任何需要整洁、易于导航和可定制展示的内容。

* 轻量级的 [Markdown] 语法可帮助您更专注于内容  
* 集成 [搜索] 支持  
* 为许多不同语言的代码块提供 [语法高亮] 颜色  
* [主题] 文件允许自定义输出格式  
* [预处理器] 可以提供自定义语法扩展和修改内容  
* [后端] 可以将输出渲染为多种格式  
* 用 [Rust] 编写，以实现速度、安全性和简洁性  
* [Rust 代码示例] 的自动化测试

本指南是 mdBook 生成内容的一个示例。
Rust 编程语言项目使用 mdBook，[The Rust Programming Language][trpl] 书是另一个 mdBook 应用的典范。

[Markdown]: format/markdown.md
[search]: guide/reading.md#search
[syntax highlighting]: format/theme/syntax-highlighting.md
[theme]: format/theme/index.html
[preprocessors]: format/configuration/preprocessors.md
[backends]: format/configuration/renderers.md
[Rust]: https://www.rust-lang.org/
[trpl]: https://doc.rust-lang.org/book/
[Rust code samples]: cli/test.md

## 参与贡献

mdBook 是免费且开源的。您可以在
[GitHub](https://github.com/rust-lang/mdBook) 上找到源代码，问题和功能请求可以发布在
[GitHub issue tracker](https://github.com/rust-lang/mdBook/issues) 上。mdBook 依赖于社区来修复错误和
添加功能：如果您想贡献，请阅读
[CONTRIBUTING](https://github.com/rust-lang/mdBook/blob/main/CONTRIBUTING.md) 指南，并考虑提交
一个 [pull request](https://github.com/rust-lang/mdBook/pulls)。

## 许可证

mdBook 源代码和文档根据
[Mozilla 公共许可协议 v2.0](https://www.mozilla.org/MPL/2.0/) 开源。