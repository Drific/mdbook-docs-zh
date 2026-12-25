#### `--watcher`

有不同的后端用于确定文件何时发生变化。

* `poll` （默认）--- 通过每秒扫描文件系统来检查文件修改。
* `native` --- 使用操作系统提供的原生功能来接收文件变化的通知。这可能具有较少的常规定时开销，但可能不如基于 `poll` 的监视器可靠。更多信息请参见这些问题：[#383](https://github.com/rust-lang/mdBook/issues/383) [#1441](https://github.com/rust-lang/mdBook/issues/1441) [#1707](https://github.com/rust-lang/mdBook/issues/1707) [#2035](https://github.com/rust-lang/mdBook/issues/2035) [#2102](https://github.com/rust-lang/mdBook/issues/2102)