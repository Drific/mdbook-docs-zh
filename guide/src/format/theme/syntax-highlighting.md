# 语法高亮

mdBook 使用 [Highlight.js](https://highlightjs.org) 和一个自定义主题
进行语法高亮。

自动语言检测已被关闭，因此您可能需要像这样指定您使用的编程语言：

~~~markdown
```rust
fn main() {
    // 一些代码
}
```
~~~

## 支持的语言

默认支持以下语言，但您可以通过提供自己的 `highlight.js` 文件来添加更多语言：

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
与其他主题文件一样，您可以用自己的文件覆盖语法高亮文件。

- ***highlight.js*** 通常您不需要替换此文件，除非您想使用更新的版本。
- ***highlight.css*** 由 highlight.js 使用的语法高亮主题。

如果您想使用另一个主题，请从其网站下载或自己创建，并将其重命名为 `highlight.css`，然后放在您的书籍的 `theme` 文件夹中。

现在，您的主题将取代默认主题。

## 改进默认主题

如果您认为默认主题对于特定语言看起来不太合适，或者可以改进，请随时[提交新问题](https://github.com/rust-lang/mdBook/issues)说明您的想法，团队会查看它。

您也可以创建一个包含改进的拉取请求。

总体而言，主题应简洁，不过于花哨。
