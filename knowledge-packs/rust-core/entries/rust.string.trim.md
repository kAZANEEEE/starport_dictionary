---
id: rust.string.trim
title: "去掉首尾空白"
description: "去掉字符串开头和结尾的空白字符（空格、制表符、换行）。"
language: rust
category_id: programming.std
module: "std::str"
origin: builtin
qualname: "str::trim"
signature: "text.trim()"
args:
  - name: "text"
    required: true
    accepts: "要去空白的字符串/切片"
    nesting: "可以"
returns: "&str：原字符串的切片，不含首尾空白"

object:
  id: string.text
  name: "字符串文本"
  aliases: [字符串, 文本, string, str, 文字]

action:
  id: modify.change
  name: "修改"
  aliases: [修改, 追加, 写入, 改成, modify, append]

targets: ["去空白", "trim", "去空格", "首尾空白", "清理输入"]
utterances:
  direct:
    - "去掉字符串首尾空格"
    - "清理两端空白"
  questions:
    - "Rust 怎么去掉前后空格"
    - "怎么清理输入的空白"
  colloquial:
    - "把输入两边的空档抹掉"
    - "去掉换行和空格"
  goal_based:
    - "处理用户粘贴进来的文本"
    - "比较前先规范化"
  technical:
    - "str::trim"
    - "trim_start trim_end"
  short_queries:
    - "trim"
    - "去空白"
    - "空格"

related_ids:
  - rust.string.split
  - rust.string.parse_int

status: tested
tested_versions: ["1.100.1"]
min_version: "1.0"
version_note: "只在 stable 1.100.1 上实测；写法用的是 std 稳定 API"
sources:
  - "The Rust Programming Language（官方书）"
  - "std 文档"
---

# 去掉首尾空白

## 功能描述

去掉字符串开头和结尾的空白字符（空格、制表符、换行）。

## 推荐代码

```rust
fn main() {
    let raw = "  hello rust  \n";
    let clean = raw.trim();
    println!("[{}] 长度 {} → {}", raw, raw.len(), clean.len());

    let n: i32 = "  42 ".trim().parse().unwrap();
    println!("解析结果：{}", n);
}
```

## 语句解释

### raw.trim()

返回 `&str` 切片，指向原字符串中间那段；不复制、不修改原字符串。

### len() 对比

`trim()` 后的长度会变小，因为切片起点和终点都往里收了；原字符串本身没变。

### .trim().parse()

先切掉空白再解析，避免 `" 42"` 这种输入解析失败。链式调用里 `trim` 返回切片，继续调 `parse` 即可。

## 原理解释

`trim` 从两端逐个检查字符是否为“空白”（由 `char::is_whitespace` 判定），遇到第一个非空白就停。
它不分配新内存：返回的是原内存上的一个子区间（指针 + 长度）。
因为返回切片，所以原字符串必须活得比结果久；把结果存起来同时释放原字符串会编译失败。

## 注意事项

- 只去两端；中间的空白保留，要去所有空白用 `split_whitespace().collect::<String>()`。
- 想要拥有所有权的 String 用 `trim().to_string()`。
- `trim_start()` / `trim_end()` 只处理一端。

## 使用场景

- 处理用户输入
- 读取配置行前清理
- 比较两段文本前规范化
