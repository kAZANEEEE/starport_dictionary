---
id: rust.string.concat
title: "拼接字符串"
description: "往一个 `String` 末尾追加内容，或用 `format!` 生成新字符串。"
language: rust
category_id: programming.std
module: "std::string::String"
origin: builtin
qualname: "String::push_str / format!"
signature: "s.push_str(&other); format!(\"{}{}\", a, b)"
args:
  - name: "other"
    required: true
    accepts: "要接上去的字符串切片 &str"
    nesting: "可以"
returns: "`push_str` 返回 ()；`format!` 返回新的 String"

object:
  id: string.text
  name: "字符串文本"
  aliases: [字符串, 文本, string, str, 文字]

action:
  id: modify.change
  name: "修改"
  aliases: [修改, 追加, 写入, 改成, modify, append]

targets: ["拼接", "push_str", "format", "连接字符串", "concat"]
utterances:
  direct:
    - "拼接两个字符串"
    - "把字符串连起来"
  questions:
    - "Rust 怎么拼接字符串"
    - "String 怎么追加内容"
  colloquial:
    - "把两段字接一块"
    - "拼成一句话"
  goal_based:
    - "生成完整路径"
    - "拼出提示信息"
  technical:
    - "push_str"
    - "format! concat"
    - "String + &str"
  short_queries:
    - "拼接"
    - "concat"
    - "连起来"

related_ids:
  - rust.string.parse_int
  - rust.string.split

status: tested
tested_versions: ["1.100.1"]
min_version: "1.0"
version_note: "只在 stable 1.100.1 上实测；写法用的是 std 稳定 API"
sources:
  - "The Rust Programming Language（官方书）"
  - "std 文档"
---

# 拼接字符串

## 功能描述

往一个 `String` 末尾追加内容，或用 `format!` 生成新字符串。

## 推荐代码

```rust
fn main() {
    let mut s = String::from("hello");
    s.push_str(" world");          // 追加 &str，改动原字符串
    s.push('!');                    // 追加单个字符
    println!("{}", s);

    let name = "rust";
    let msg = format!("我喜欢 {}", name);   // 生成新的 String，不消耗 name
    println!("{} / {}", msg, name);
}
```

## 语句解释

### String::from("hello")

创建一个拥有所有权的字符串（堆上）。`"hello"` 本身是 `&str`（借用），两者不是同一个类型。

### push_str(&str)

把另一段文本复制进已有缓冲区末尾；要求变量 `mut`，因为要改长度。

### format!(...)

按格式生成**新的** `String`，不修改任何入参。它不要求 `mut`，也不会消耗传入的变量。

## 原理解释

`String` 内部是「指向堆的指针 + 长度 + 容量」，`push_str` 往这块缓冲区后面写字节。
容量不够时 `push_str` 会扩容（通常翻倍）并把旧内容搬过去，所以连续追加大量文本的效率取决于预分配。
`format!` 走的是 `fmt::Write`，每次都新建缓冲区，把各参数格式化进去，最后返回 `String`——安全、但会多一次分配。

## 注意事项

- `+` 运算符会**移动**左边的 String（`s + &t` 之后 `s` 不能再用），需要保留左边就用 `format!` 或 `push_str`。
- `push_str` 只吃 `&str`；传 `String` 要写 `&owned`。
- 频繁拼接先 `String::with_capacity(n)` 预分配，减少扩容搬移。

## 使用场景

- 生成日志行
- 拼文件路径
- 把片段组装成一段提示文案
