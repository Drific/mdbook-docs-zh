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

规则：
- {{ mdbook-version }}、<div class="mdbook-version">、</div> 这样的占位符表示受保护的内容。请保持它们完全不变。
- 专有名词保持不变：mdBook、Rust、Markdown、GitHub、MathJax、SUMMARY.md、index.hbs、init、trpl。
- 仅输出翻译后的 Markdown。不要解释，不要注释，不要前言。

<div class="mdbook-version">
版本：{{ mdbook-version }}
</div>

**mdBook** 是一个命令行工具，用于使用 Markdown 创建书籍。  
它非常适合用于创建产品或 API 文档、教程、课程材料或任何需要清晰、易于导航和可定制的呈现内容。

* 轻量级 [Markdown] 语法可帮助您更专注于内容  
* 集成 [搜索] 支持  
* 为多种不同语言的代码块提供 [语法高亮] 高亮  
* [主题] 文件允许自定义输出格式  
* [预处理器] 可提供自定义语法扩展并修改内容  
* [后端] 可将输出渲染为多种格式  
* 用 [Rust] 编写，以实现速度、安全性和简洁性  
* [Rust代码示例] 的自动化测试

本指南是 mdBook 生成内容的一个示例。
mdBook 被 Rust 编程语言项目使用，[The Rust Programming Language][trpl] 一书是 mdBook 运行的另一个优秀示例。

[Markdown]: format/markdown.md
[搜索]: guide/reading.md#search
[语法高亮]: format/theme/syntax-highlighting.md
[主题]: format/theme/index.html
[预处理器]: format/configuration/preprocessors.md
[后端]: format/configuration/renderers.md
[Rust]: https://www.rust-lang.org/
[trpl]: https://doc.rust-lang.org/book/
[Rust代码示例]: cli/test.md

## 参与贡献

mdBook 是免费且开源的。你可以从
[GitHub](https://github.com/rust-lang/mdBook) 找到源代码，问题和功能请求可以发布在
[GitHub issue tracker](https://github.com/rust-lang/mdBook/issues) 上。mdBook 依赖社区来修复错误和
添加新功能：如果你希望贡献，请阅读
[CONTRIBUTING](https://github.com/rust-lang/mdBook/blob/main/CONTRIBUTING.md) 指南并考虑提交
一个 [pull request](https://github.com/rust-lang/mdBook/pulls)。

## 许可证

mdBook 源代码和文档根据
[Mozilla 公共许可协议 v2.0](https://www.mozilla.org/MPL/2.0/) 发布。