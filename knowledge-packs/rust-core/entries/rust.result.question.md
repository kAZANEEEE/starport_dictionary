---
id: rust.result.question
title: "用 ? 传播错误"
description: "`?` 把 `Result` 里的值取出来；如果是 `Err`，让当前函数提前返回这个错误。"
language: rust
category_id: programming.std
module: "std::result::Result"
origin: builtin
qualname: "Result::? 运算符"
signature: "let text = fs::read_to_string(p)?;"
args:
  - name: "Result 表达式"
    required: true
    accepts: "返回 Result 的调用"
    nesting: "可以"
returns: "成功时取内部值；失败时提前 return Err"

object:
  id: result.value
  name: "结果值"
  aliases: [结果值, 可能失败的值, Result, Ok, Err]

action:
  id: get.obtain
  name: "获取"
  aliases: [获取, 取出, 读取, 拿到, get]

targets: ["问号", "错误传播", "Result", "错误处理", "propagate"]
utterances:
  direct:
    - "用问号传播错误"
    - "把错误往上抛"
  questions:
    - "Rust 的 ? 运算符怎么用"
    - "函数怎么返回 Result"
  colloquial:
    - "出错了就往上交"
    - "别在每个调用后面写 match"
  goal_based:
    - "读文件失败要报给调用方"
    - "把多层错误统一处理"
  technical:
    - "? operator"
    - "Result propagation"
    - "main returns Result"
  short_queries:
    - "问号"
    - "?"
    - "错误传播"

related_ids:
  - rust.file.read
  - rust.option.unwrap_or

status: tested
tested_versions: ["1.100.1"]
min_version: "1.0"
version_note: "只在 stable 1.100.1 上实测；写法用的是 std 稳定 API"
sources:
  - "The Rust Programming Language（官方书）"
  - "std 文档"
---

# 用 ? 传播错误

## 功能描述

`?` 把 `Result` 里的值取出来；如果是 `Err`，让当前函数提前返回这个错误。

## 推荐代码

```rust
use std::fs;

fn read_len(path: &str) -> Result<usize, std::io::Error> {
    let text = fs::read_to_string(path)?;      // 失败就 return Err
    Ok(text.len())
}

fn main() {
    match read_len("Cargo.toml") {
        Ok(n) => println!("读到了 {} 字节", n),
        Err(e) => println!("读文件失败：{}", e),
    }
}
```

## 语句解释

### -> Result<usize, io::Error>

`?` 只能用在返回 `Result` 的函数里。返回类型写明了成功值类型和错误类型，`?` 才能把错误直接 `return` 出去。

### fs::read_to_string(path)?

成功：表达式变成里面的 `String`；失败：等价于 `return Err(e)`，不再往下执行。

### Ok(text.len())

函数最后要把成功值包回 `Ok`，因为返回值是 `Result` 而不是 `usize`。

## 原理解释

`?` 展开后是：`match expr { Ok(v) => v, Err(e) => return Err(From::from(e)) }`。
`From::from(e)` 这一步允许错误类型转换：底层是 `io::Error`、函数返回自定义错误时，会尝试用 `From` 实现自动转换。
所以 `?` 不只是“取值”，它还兼职错误类型转换——这也是为什么返回类型必须写清楚。

## 注意事项

- `main` 也可以返回 `Result<(), Box<dyn Error>>`，这样 `main` 里也能用 `?`。
- `Option` 也能用 `?`（在返回 Option 的函数里），但 `Result` 与 `Option` 不能混用。
- `?` 之后的分支处理不了“部分成功”，需要精细处理就用 `match`。

## 使用场景

- 文件/网络操作串起来
- 把错误统一交给上层打印
- CLI 工具里出错就退出
