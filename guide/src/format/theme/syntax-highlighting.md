# 语法高亮

mdBook 使用 [Highlight.js](https://highlightjs.org) 和一个自定义主题进行语法高亮。

自动语言检测已关闭，因此您可能需要像下面这样指定使用的编程语言：

~~~markdown
```rust
fn main() {
    // 一些代码
}
```
~~~

## 支持的语言

这些语言默认受支持，但您可以通过提供自己的 `highlight.js` 文件添加更多语言：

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
与其他主题文件一样，用于语法高亮的文件可以被自定义。

- ***highlight.js*** 通常情况下您不需要覆盖这个文件，除非您想使用更新的版本。
- ***highlight.css*** Highlight.js 使用的语法高亮主题。

如果您想使用另一个主题，可以从他们的网站下载或自己创建一个，将其重命名为 `highlight.css` 并放在您书籍的 `theme` 文件夹中。

现在您的主题将取代默认主题。

## 改进默认主题

如果您认为默认主题对某些语言看起来不太合适，或者可以改进，请随时 [提交一个新的问题](https://github.com/rust-lang/mdBook/issues) 说明您的想法，团队会查看它。

您也可以创建一个包含提议改进的拉取请求。

总体来说，主题应该简洁而低调，不要使用太多的炫目颜色。
