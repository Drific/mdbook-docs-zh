# completions 命令

completions 命令用于为一些常见的 shell 生成自动补全。
这意味着当你在 shell 中输入 `mdbook` 时，可以按下你的 shell 的自动补全键（通常是 Tab 键），它会显示有效的选项，或完成部分输入。

首先需要为你的 shell 安装自动补全：

```bash
# bash
mdbook completions bash > ~/.local/share/bash-completion/completions/mdbook
# oh-my-zsh
mdbook completions zsh > ~/.oh-my-zsh/completions/_mdbook
autoload -U compinit && compinit
```

该命令会为给定的 shell 打印一个补全脚本。
运行 `mdbook completions --help` 可以查看支持的 shell 列表。

将补全脚本放置在哪里取决于你使用的 shell 和操作系统。
请参阅你的 shell 的文档以获取更多信息。
