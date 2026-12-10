---
id: rust.file.write
title: "把字符串写入文件"
description: "把一段文本整体写入文件；文件不存在会创建，已存在会被**整个覆盖**。"
language: rust
category_id: programming.std
module: "std::fs"
origin: stdlib
qualname: "fs::write"
signature: "fs::write(path, contents)?"
args:
  - name: "path"
    required: true
    accepts: "目标路径"
    nesting: "可以"
  - name: "contents"
    required: true
    accepts: "要写的内容（&str 或 String）"
    nesting: "可以"
returns: "Result<(), io::Error>"

object:
  id: file.content
  name: "文件内容"
  aliases: [文件内容, 文件文本, file content, 文本内容]

action:
  id: modify.change
  name: "修改"
  aliases: [修改, 追加, 写入, 改成, modify, append]

targets: ["写文件", "fs::write", "保存文件", "写文本", "file"]
utterances:
  direct:
    - "把字符串写入文件"
    - "保存内容到文件"
  questions:
    - "Rust 怎么写文件"
    - "怎么把文本存成文件"
  colloquial:
    - "把这段字存到文件里"
    - "写进去保存"
  goal_based:
    - "导出结果到 txt"
    - "生成报告文件"
  technical:
    - "fs::write"
    - "std::fs write file"
  short_queries:
    - "写文件"
    - "fs::write"
    - "保存"

related_ids:
  - rust.file.read
  - rust.result.question

status: tested
tested_versions: ["1.100.1"]
min_version: "1.0"
version_note: "只在 stable 1.100.1 上实测；写法用的是 std 稳定 API"
sources:
  - "The Rust Programming Language（官方书）"
  - "std 文档"
---

# 把字符串写入文件

## 功能描述

把一段文本整体写入文件；文件不存在会创建，已存在会被**整个覆盖**。

## 推荐代码

```rust
use std::fs;

fn main() -> Result<(), std::io::Error> {
    fs::write("out.txt", "第一行\n第二行\n")?;
    let back = fs::read_to_string("out.txt")?;
    println!("回读：\n{}", back);
    Ok(())
}
```

## 语句解释

### fs::write(path, contents)

内部等价于 `File::create` + `write_all`：创建或截断文件，然后整块写入。

### contents 类型

接受 `AsRef<[u8]>`，`&str`、`String`、`&[u8]` 都行；不需要手动转成字节。

### ?

写入可能失败（没权限、目录不存在），用 `?` 把错误交给调用方。

## 原理解释

`fs::write` 先按路径打开：不存在就新建，存在就**截断为 0 字节**。
然后把内容一次性写进缓冲区并 flush 到磁盘。
所以它不能“追加”——要追加得用 `OpenOptions::new().append(true).open(path)` 再写。

## 注意事项

- 默认覆盖整个文件，不是追加；需要追加用 `OpenOptions` + `append(true)`。
- 父目录不存在时直接报错，不会自动建目录（先 `fs::create_dir_all`）。
- 写入不是原子的：写一半崩溃会留下残缺文件；关键数据先写临时文件再 `rename`。

## 使用场景

- 导出计算结果
- 生成报告
- 把测试数据落盘
