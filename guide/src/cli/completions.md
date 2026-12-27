# completions命令

completions命令用于为一些常见的shell生成自动补全。
这意味着当你在shell中输入`mdbook`时，可以按下shell的自动补全键（通常是Tab键），它会显示有效的选项，或者完成部分输入。

首先需要为你的shell安装自动补全：

```bash
# bash
mdbook completions bash > ~/.local/share/bash-completion/completions/mdbook
# oh-my-zsh
mdbook completions zsh > ~/.oh-my-zsh/completions/_mdbook
autoload -U compinit && compinit
```

该命令会为给定的shell打印一个补全脚本。
运行`mdbook completions --help`以获取支持的shell列表。

将补全脚本放置的位置取决于你使用的shell和操作系统。
查阅你的shell文档以获取更多信息。
