---
id: rust.cli.args
title: "读取命令行参数"
description: "取出运行程序时在命令行后面跟的参数。"
language: rust
category_id: programming.std
module: "std::env"
origin: stdlib
qualname: "env::args"
signature: "for a in env::args().skip(1) { ... }"
args: []
returns: "迭代器：每个元素是 String（含程序名在第一个）"

object:
  id: cli.args
  name: "命令行参数"
  aliases: [命令行参数, 参数, argv, args]

action:
  id: get.obtain
  name: "获取"
  aliases: [获取, 取出, 读取, 拿到, get]

targets: ["命令行参数", "args", "argv", "接收参数", "env::args"]
utterances:
  direct:
    - "读取命令行参数"
    - "拿到程序启动时传的参数"
  questions:
    - "Rust 怎么读命令行参数"
    - "怎么接收 argv"
  colloquial:
    - "把后面跟的那些字取出来"
    - "运行时传进来的参数怎么拿"
  goal_based:
    - "写一个接受文件路径的 CLI"
    - "按参数切换模式"
  technical:
    - "std::env::args"
    - "argv rust"
  short_queries:
    - "命令行"
    - "args"
    - "argv"

related_ids:
  - rust.file.read

status: tested
tested_versions: ["1.100.1"]
min_version: "1.0"
version_note: "只在 stable 1.100.1 上实测；写法用的是 std 稳定 API"
sources:
  - "The Rust Programming Language（官方书）"
  - "std 文档"
---

# 读取命令行参数

## 功能描述

取出运行程序时在命令行后面跟的参数。

## 推荐代码

```rust
use std::env;

fn main() {
    let args: Vec<String> = env::args().skip(1).collect();   // skip(1) 跳过程序名
    if args.is_empty() {
        println!("用法：程序 <文件名>");
        return;
    }
    println!("收到 {} 个参数：{:?}", args.len(), args);
    println!("第一个参数 = {}", args[0]);
}
```

## 语句解释

### env::args()

返回迭代器，元素是 `String`。第一个元素是**程序自己的路径**，所以取真正参数要 `skip(1)`。

### skip(1).collect()

跳过程序名后收进 `Vec<String>`，方便按下标取或判断个数。

### args[0]

取第一个真实参数；越界会 panic，所以前面先用 `is_empty()` 挡住。

## 原理解释

`env::args()` 读的是进程启动时操作系统给的那份参数表（argv）。
参数在系统层是字节串；`args()` 会按平台约定转成 `String`，遇到非法 Unicode 会 panic（要安全就用 `args_os`）。
所以参数个数、顺序完全由调用方决定，程序必须自己校验数量和格式。

## 注意事项

- 不从 `skip(1)` 开始会把程序路径当成第一个参数。
- 参数是字符串；要当数字用记得 `parse()` 并处理失败。
- 需要 `--flag value` 这种解析，用 `clap`（第三方）比手写省事。

## 使用场景

- 写命令行小工具
- 接受输入文件路径
- 按参数切换运行模式
