# completions 命令

`completions` 命令用于为一些常见的 shell 生成自动补全。  
这意味着当你在 shell 中输入 `mdbook` 时，可以按下 shell 的自动补全键（通常是 Tab 键），然后它可能会显示有效的选项，或补全已输入的部分内容。

首先需要为你的 shell 安装这些自动补全：

```bash
# bash
mdbook completions bash > ~/.local/share/bash-completion/completions/mdbook
# oh-my-zsh
mdbook completions zsh > ~/.oh-my-zsh/completions/_mdbook
autoload -U compinit && compinit
```

该命令会为指定的 shell 打印一个自动补全脚本。  
运行 `mdbook completions --help` 可以查看支持的 shell 列表。

自动补全脚本应放置的位置取决于你使用的 shell 以及你的操作系统。  
请查阅 shell 的文档，以获取有关脚本放置位置的更多信息。
