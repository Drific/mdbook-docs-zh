# 语法高亮

mdBook 使用 [Highlight.js](https://highlightjs.org) 和一个自定义主题
来进行语法高亮。

自动语言检测已被关闭，因此您可能需要像这样指定使用的编程语言：

~~~markdown
```rust
fn main() {
    // Some code
}
```
~~~

## 支持的语言

以下语言默认支持，但您可以通过提供自己的 `highlight.js` 文件来添加更多语言：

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
和主题的其余部分一样，用于语法高亮的文件也可以用您自己的文件覆盖。

- ***highlight.js*** 通常不需要覆盖此文件，除非您想使用较新版本。
- ***highlight.css*** 由 highlight.js 使用的主题。

如果您想使用另一个主题，请从其网站下载或自己创建，并将其重命名为 `highlight.css` 并放在您书的 `theme` 文件夹中。

现在，您的主题将替代默认主题。

## 改进默认主题

如果您认为默认主题对特定语言看起来不太合适，或可以改进，请随时 [提交新问题](https://github.com/rust-lang/mdBook/issues) 说明您的想法，团队会进行查看。

您也可以创建一个包含改进提议的拉取请求。

总体来说，主题应该是简洁明了的，不要太花哨。
