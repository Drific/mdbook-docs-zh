# 语法高亮

mdBook 使用带有自定义主题的 [Highlight.js](https://highlightjs.org) 进行语法高亮。

自动语言检测已关闭，因此你大概需要按如下方式指定所使用的编程语言：

~~~markdown
```rust
fn main() {
    // Some code
}
```
~~~

## 支持的语言

默认支持以下语言，但你可以通过提供自己的 `highlight.js` 文件来添加更多语言：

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
与主题的其他部分一样，用于语法高亮的文件可以被你自己的文件覆盖。

- ***highlight.js*** 通常你不需要覆盖此文件，除非你想使用更新的版本。
- ***highlight.css*** highlight.js 用于语法高亮的主题。

如果你想为 `highlight.js` 使用另一个主题，请从其网站下载，或自己制作，将其重命名为 `highlight.css`，并将其放在你的书的 `theme` 文件夹中。

现在你的主题将被使用，而不是默认主题。

## 改进默认主题

如果你认为默认主题对于特定语言看起来不太合适，或者可以改进，请随时[提交新的
问题](https://github.com/rust-lang/mdBook/issues) 说明你的想法，团队会查看。

你也可以创建一个包含所提议改进的拉取请求。

总体而言，主题应该浅色且素雅，没有太多花哨的颜色。
