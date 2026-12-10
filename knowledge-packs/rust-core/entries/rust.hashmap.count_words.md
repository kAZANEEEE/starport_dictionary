---
id: rust.hashmap.count_words
title: "统计每个词出现的次数"
description: "遍历文本里的词，用 HashMap 累计每个词出现的次数。"
language: rust
category_id: programming.std
module: "std::collections::HashMap"
origin: stdlib
qualname: "entry().or_insert()"
signature: "*map.entry(word).or_insert(0) += 1"
args:
  - name: "word"
    required: true
    accepts: "要计数的词（字符串/切片）"
    nesting: "可以"
returns: "&mut V：指向该词对应的计数值"

object:
  id: dict.value
  name: "键值对集合"
  aliases: [映射, 字典, 键值对, map, hashmap, 字典值]

action:
  id: traverse.walk
  name: "遍历"
  aliases: [遍历, 循环, 逐个处理, iterate, loop]

targets: ["词频", "计数", "entry", "or_insert", "统计次数"]
utterances:
  direct:
    - "统计单词出现次数"
    - "做词频统计"
  questions:
    - "Rust 怎么做词频统计"
    - "怎么统计每个元素出现几次"
  colloquial:
    - "数一数每个词出现几回"
    - "算个出现频率"
  goal_based:
    - "分析日志里各错误码次数"
    - "统计用户操作分布"
  technical:
    - "entry or_insert"
    - "word count hashmap"
  short_queries:
    - "词频"
    - "计数"
    - "count"

related_ids:
  - rust.hashmap.insert
  - rust.hashmap.get

status: tested
tested_versions: ["1.100.1"]
min_version: "1.0"
version_note: "只在 stable 1.100.1 上实测；写法用的是 std 稳定 API"
sources:
  - "The Rust Programming Language（官方书）"
  - "std 文档"
---

# 统计每个词出现的次数

## 功能描述

遍历文本里的词，用 HashMap 累计每个词出现的次数。

## 推荐代码

```rust
use std::collections::HashMap;

fn main() {
    let text = "a b a c b a";
    let mut counts: HashMap<&str, u32> = HashMap::new();

    for word in text.split_whitespace() {
        *counts.entry(word).or_insert(0) += 1;
    }

    let mut pairs: Vec<_> = counts.iter().collect();
    pairs.sort_by(|a, b| b.1.cmp(a.1));          // 按次数从多到少
    println!("{:?}", pairs);
}
```

## 语句解释

### counts.entry(word)

`entry` 先查这个键在不在，返回一个 `Entry` 枚举：`Occupied`（已存在）或 `Vacant`（不存在）。它把“查”和“插”合成一次哈希查找。

### .or_insert(0)

`Vacant` 时插入默认值 0 并返回它的 `&mut`；`Occupied` 时直接返回已有值的 `&mut`。两种情况都给你可变引用。

### *... += 1

解引用那个 `&mut u32` 再自增。不写 `*` 会报“cannot assign to `*counts.entry(...)`”之类的类型错误。

## 原理解释

朴素写法 `if let Some(v) = map.get_mut(k) { *v += 1 } else { map.insert(k, 1) }` 要查两次表、还要处理借用。
`entry` 只算一次哈希、只做一次键比较，然后返回一个“这个位置”的句柄。
所以 `entry().or_insert()` 既避免了二次查找，也避开了 get 与 insert 之间的借用冲突——这是它存在的唯一理由。

## 注意事项

- 计数用 `u32`/`u64` 而非 `i32`，语义更清楚。
- 键是 `&str` 时借用原文本：原文本要先活够；需要独立所有权用 `map.entry(word.to_string())`。
- 要按次数排序得先转 `Vec` 再 `sort_by`，HashMap 本身无序。

## 使用场景

- 日志级别统计
- 词频分析
- 统计各状态码出现次数
