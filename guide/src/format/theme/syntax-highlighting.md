# 语法高亮

mdBook 使用 [Highlight.js](https://highlightjs.org) 和一个自定义主题
进行语法高亮。

自动语言检测已关闭，因此你可能希望像这样指定你使用的编程语言：

~~~markdown
```rust
fn main() {
    // Some code
}
```
~~~

## 支持的语言

这些语言默认是受支持的，但你可以通过提供自己的 `highlight.js` 文件来添加更多语言支持：

- apache
- armasm
- bash
- c
- coffeescript
- cpp
- csharp
- css
- d
- diff
- go
- handlebars
- haskell
- http
- ini
- java
- javascript
- json
- julia
- kotlin
- less
- lua
- makefile
- markdown
- nginx
- nim
- nix
- objectivec
- perl
- php
- plaintext
- properties
- python
- r
- ruby
- rust
- scala
- scss
- shell
- sql
- swift
- typescript
- x86asm
- xml
- yaml

## 自定义主题
像主题的其他部分一样，用于语法高亮的文件也可以用您自己的文件覆盖。

- ***highlight.js*** 通常你不需要覆盖此文件，除非你想使用更 recent 的版本。
- ***highlight.css*** 用于 highlight.js 的语法高亮主题。

如果您想为 `highlight.js` 使用其他主题，可以从它们的网站下载，或者自己制作一个，将其重命名为 `highlight.css` 并放入您的书的 `theme` 文件夹中。

现在你的主题将代替默认主题被使用。

## 改进默认主题

如果您认为默认主题对于特定语言看起来不太合适，
或者可以改进，请随时[提交一个新的问题](https://github.com/rust-lang/mdBook/issues)解释您的想法，团队会查看它。

你也可以通过创建一个拉取请求来提出改进。

总体上主题应该是简洁而稳重，不要使用太多花哨的颜色。