## 引言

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

**mdBook** is a command line tool to create books with Markdown.
It is ideal for creating product or API documentation, tutorials, course materials or anything that requires a clean,
easily navigable and customizable presentation.

* 轻量级的 Markdown 语法，让你能够更专注于文本内容本身。  
* 内置搜索功能。  
* 对多种语言的代码块提供颜色高亮显示效果。  
* 通过主题文件可以自定义输出内容的格式。  
* 预处理器能够支持自定义语法格式及对内容进行修改。  
* 后端支持将输出结果转换为多种格式。  
* 采用 Rust 语言编写，具备高效性、安全性和简洁性。  
* 对 Rust 代码示例进行了自动化测试。

本指南展示了 mdBook 的实际应用效果。  
Rust 编程语言项目就使用了 mdBook；而 [The Rust Programming Language][trpl] 这本书则是 mdBook 的另一个优秀应用实例。

[Markdown]: format/markdown.md
[search]: guide/reading.md#search
[syntax highlighting]: format/theme/syntax-highlighting.md
[theme]: format/theme/index.html
[preprocessors]: format/configuration/preprocessors.md
[backends]: format/configuration/renderers.md
[Rust]: https://www.rust-lang.org/
[trpl]: https://doc.rust-lang.org/book/
[Rust code samples]: cli/test.md

## Contributing

mdBook 是一款免费且开源的项目。你可以在其官方网站 [GitHub](https://github.com/rust-lang/mdBook) 上找到源代码；如果有任何问题或功能需求，也可以在 [GitHub issue tracker](https://github.com/rust-lang/mdBook/issues) 上提出。mdBook 的开发依赖于社区的共同努力——无论是修复漏洞还是添加新功能。如果你愿意为该项目做出贡献，请先阅读相关文档（[CONTRIBUTING](https://github.com/rust-lang/mdBook/blob/main/CONTRIBUTING.md)），并考虑提交一个 issue（[pull request](https://github.com/rust-lang/mdBook/pulls)）。

## 许可证

mdBook 的源代码及其相关文档是根据 [Mozilla Public License v2.0](https://www.mozilla.org/MPL/2.0/) 协议发布的。