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

只输出译文：

<div class="mdbook-version">
版本：{{ mdbook-version }}
</div>

**mdBook** 是一个命令行工具，用于使用 Markdown 格式创建书籍。  
它非常适合用于编写产品文档、API 文档、教程、课程材料，或任何需要结构清晰、易于导航且可定制的文档内容。

* 轻量级的 Markdown 语法能让你更专注于内容本身  
* 内置的搜索功能  
* 支持多种语言的代码块高亮显示（包括颜色效果）  
* 通过主题文件可以自定义输出格式  
* 预处理器可以扩展语法功能并修改内容  
* 后端支持将输出渲染为多种格式  
* 采用 Rust 语言编写，具备高效性、安全性及简洁性  
* 对 Rust 代码示例进行自动化测试

本指南展示了 mdBook 的实际效果。Rust 编程语言项目就使用了 mdBook，而 [The Rust Programming Language][trpl] 这本书则是 mdBook 另一个出色的应用实例。

只保留 Markdown 中的文本内容，不转换任何格式或符号。

## 贡献

mdBook 是免费且开源的软件。您可以在 [GitHub](https://github.com/rust-lang/mdBook) 上找到其源代码，关于问题或功能请求的内容可以发布在 [GitHub issue tracker](https://github.com/rust-lang/mdBook/issues) 上。mdBook 的开发依赖于社区的力量来修复漏洞和添加新功能：如果您愿意贡献自己的力量，请阅读 [CONTRIBUTING](https://github.com/rust-lang/mdBook/blob/main/CONTRIBUTING.md) 中的指南，并考虑提交一个 [pull request](https://github.com/rust-lang/mdBook/pulls)（例如：pull request）。

## 许可证

mdBook 的源代码和文档是在 [Mozilla Public License v2.0](https://www.mozilla.org/MPL/2.0/) 许可协议下发布的。