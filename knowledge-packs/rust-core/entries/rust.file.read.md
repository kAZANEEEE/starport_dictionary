---
id: rust.file.read
title: "把文件内容读成字符串"
description: "一次性把整个文本文件读进 `String`；文件不存在或编码非法都返回 `Err`。"
language: rust
category_id: programming.std
module: "std::fs"
origin: stdlib
qualname: "fs::read_to_string"
signature: "fs::read_to_string(path)?"
args:
  - name: "path"
    required: true
    accepts: "文件路径（&str 或 Path）"
    nesting: "可以"
returns: "Result<String, io::Error>"

object:
  id: file.content
  name: "文件内容"
  aliases: [文件内容, 文件文本, file content, 文本内容]

action:
  id: get.obtain
  name: "获取"
  aliases: [获取, 取出, 读取, 拿到, get]

targets: ["读文件", "read_to_string", "读取文本", "fs::read", "file"]
utterances:
  direct:
    - "读取文件全部内容"
    - "把文件读成字符串"
  questions:
    - "Rust 怎么读文件"
    - "怎么把文本文件内容读到变量里"
  colloquial:
    - "把文件内容整进来"
    - "读一下这个 txt"
  goal_based:
    - "读配置"
    - "分析日志文件"
  technical:
    - "fs::read_to_string"
    - "std::fs read file"
  short_queries:
    - "读文件"
    - "read_to_string"
    - "file"

related_ids:
  - rust.file.write
  - rust.result.question

status: tested
tested_versions: ["1.100.1"]
min_version: "1.0"
version_note: "只在 stable 1.100.1 上实测；写法用的是 std 稳定 API"
sources:
  - "The Rust Programming Language（官方书）"
  - "std 文档"
---

# 把文件内容读成字符串

## 功能描述

一次性把整个文本文件读进 `String`；文件不存在或编码非法都返回 `Err`。

## 推荐代码

```rust
use std::fs;

fn main() -> Result<(), std::io::Error> {
    // 为了让例子能独立运行，先造一个文件；实际使用时这两行删掉，直接读你的目标文件
    fs::write("demo.txt", "第一行\n第二行\n第三行\n")?;

    let text = fs::read_to_string("demo.txt")?;
    println!("行数 = {}", text.lines().count());

    for (i, line) in text.lines().take(3).enumerate() {
        println!("{}: {}", i + 1, line);
    }
    Ok(())
}
```

## 语句解释

### fn main() -> Result<...>

把 `main` 的返回类型改成 `Result`，里面就能用 `?`；错误会打到 stderr 并以非零码退出。

### fs::read_to_string(path)

读字节 → 按 UTF-8 解码成 `String`。遇到非法 UTF-8 返回 `InvalidData` 错误，不会给你乱码。

### text.lines()

按 `\n` 切行并去掉行尾 `\r`，比 `split('\n')` 更稳（能处理 Windows 换行）。

## 原理解释

`read_to_string` 先打开文件、读元数据拿到长度、一次性分配缓冲，再整块读入。
读完按 UTF-8 校验；校验失败就丢弃缓冲返回 `Err`——所以你不会拿到“半个字符”。
大文件不要用这个：整个文件进内存。要逐行处理就 `BufReader::new(file).lines()`。

## 注意事项

- 路径是相对当前工作目录，不是源文件所在目录——和 Python 一样容易踩。
- 非 UTF-8 文件（如 GBK）要 `fs::read` 拿 `Vec<u8>` 再自己解码。
- 超大文件会吃满内存，改用流式读取。

## 使用场景

- 读配置/模板文件
- 处理日志
- 读测试夹具数据
