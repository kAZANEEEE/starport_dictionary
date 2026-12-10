---
id: rust.hashmap.get
title: "从 HashMap 按 key 取值"
description: "按键查值；查不到不会 panic，而是返回 `None`。"
language: rust
category_id: programming.std
module: "std::collections::HashMap"
origin: stdlib
qualname: "HashMap::get / get_mut"
signature: "map.get(&key) → Option<&V>"
args:
  - name: "key"
    required: true
    accepts: "要查的键（传引用，如 `&key`）"
    nesting: "可以"
returns: "Option<&V>：有就是 Some(引用)，没有是 None"

object:
  id: dict.value
  name: "键值对集合"
  aliases: [映射, 字典, 键值对, map, hashmap, 字典值]

action:
  id: get.obtain
  name: "获取"
  aliases: [获取, 取出, 读取, 拿到, get]

targets: ["取值", "get", "查表", "hashmap", "按key查"]
utterances:
  direct:
    - "从 HashMap 里取值"
    - "按 key 查值"
  questions:
    - "Rust 怎么从 HashMap 取数据"
    - "HashMap 取不到怎么处理"
  colloquial:
    - "查一下这个名字对应多少"
    - "表里有没有这条"
  goal_based:
    - "查缓存命中没有"
    - "按 id 拿配置"
  technical:
    - "HashMap::get"
    - "Option<&V>"
    - "get_mut"
  short_queries:
    - "取值"
    - "get"
    - "查表"

related_ids:
  - rust.hashmap.insert
  - rust.option.unwrap_or

status: tested
tested_versions: ["1.100.1"]
min_version: "1.0"
version_note: "只在 stable 1.100.1 上实测；写法用的是 std 稳定 API"
sources:
  - "The Rust Programming Language（官方书）"
  - "std 文档"
---

# 从 HashMap 按 key 取值

## 功能描述

按键查值；查不到不会 panic，而是返回 `None`。

## 推荐代码

```rust
use std::collections::HashMap;

fn main() {
    let mut m: HashMap<&str, i32> = HashMap::new();
    m.insert("tom", 90);

    match m.get("tom") {
        Some(v) => println!("tom 的分数 = {}", v),
        None => println!("没有这个人"),
    }

    let unknown = m.get("bob").copied().unwrap_or(0);   // 查不到给 0
    println!("bob 的分数 = {}", unknown);

    if let Some(v) = m.get_mut("tom") {
        *v += 5;                                         // 取可变引用后改值
    }
    println!("{:?}", m);
}
```

## 语句解释

### m.get("tom")

参数是**键的引用**（`&str` 对 `&str` 键；`String` 键则传 `&string`），返回 `Option<&i32>`。

### .copied().unwrap_or(0)

`copied()` 把 `Option<&i32>` 变成 `Option<i32>`（`i32` 是 Copy）；`unwrap_or(0)` 是查不到时的兜底值。

### m.get_mut("tom")

返回 `Option<&mut i32>`，拿到 `&mut` 才能改值；`*v += 5` 解引用后加法。

## 原理解释

`get` 用同一个哈希函数定位桶，再用 `Eq` 比较键，命中就返回指向那个值的引用。
返回引用而不是拷贝，是为了避免无谓复制；代价是借用期间不能可变借整张表。
所以「先 `get` 再 `insert`」会撞借用检查——要么用完引用再插，要么直接用 `entry` API。

## 注意事项

- `get` 参数要传引用，写成 `m.get(key)` 会报类型不匹配（除非 key 本身就是引用）。
- 返回的是引用，不能越过 `m` 的生命周期保存它。
- 要“有就改、没有就插”用 `entry(key).or_insert(value)`，别用 get+insert 两次。

## 使用场景

- 查配置项
- 查缓存是否存在
- 读之前插入的值并可能修改
