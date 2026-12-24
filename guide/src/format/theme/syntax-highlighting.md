# Syntax highlighting

mdBook 使用 [Highlight.js](https://highlightjs.org) 配合自定义主题进行语法高亮。

自动语言检测已关闭，因此您可能需要像这样指定您使用的编程语言：

~~~markdown
```rust
fn main() {
    // Some code
}
```
~~~

## Supported languages

这些语言默认受支持，但你可以通过提供自己的 `highlight.js` 文件来添加更多语言：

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
与主题的其余部分一样，用于语法高亮的文件也可以用你自己的文件覆盖。

- ***highlight.js*** 通常你不应该覆盖这个文件，除非
  你想要使用一个更新的版本。
- ***highlight.css*** 用于 highlight.js 的语法高亮主题。

如果你想为 `highlight.js` 使用另一个主题，请从他们的网站下载，或自己制作，将其重命名为 `highlight.css`，并放入你书籍的 `theme` 文件夹中。

现在你的主题将代替默认主题使用。

## Improve default theme

如果你觉得默认主题对于某种语言看起来不太合适，或者可以改进，随时可以提交一个新 issue 来说明你的想法，团队会查看并处理。

您也可以提交一个包含所提议改进的拉取请求。

整体主题应为明亮而朴素，不要使用太多花哨的颜色。