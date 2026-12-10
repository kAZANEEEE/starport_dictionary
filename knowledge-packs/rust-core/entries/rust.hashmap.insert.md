---
id: rust.hashmap.insert
title: "往 HashMap 里存键值"
description: "把一个键和它对应的值放进哈希表；键已存在则覆盖。"
language: rust
category_id: programming.std
module: "std::collections::HashMap"
origin: stdlib
qualname: "HashMap::insert"
signature: "map.insert(key, value)"
args:
  - name: "key"
    required: true
    accepts: "键，类型必须实现 Eq + Hash"
    nesting: "可以"
  - name: "value"
    required: true
    accepts: "值"
    nesting: "可以"
returns: "Option<V>：如果原来有这个键，返回旧值；没有则返回 None"

object:
  id: dict.value
  name: "键值对集合"
  aliases: [映射, 字典, 键值对, map, hashmap, 字典值]

action:
  id: modify.change
  name: "修改"
  aliases: [修改, 追加, 写入, 改成, modify, append]

targets: ["插入", "insert", "hashmap", "存键值", "字典"]
utterances:
  direct:
    - "往 HashMap 里插入键值对"
    - "存一个键值"
  questions:
    - "Rust 怎么往 HashMap 里放数据"
    - "HashMap 怎么插入"
  colloquial:
    - "把这条记到表里"
    - "按名字存个值"
  goal_based:
    - "建立名字到分数的映射"
    - "缓存查询结果"
  technical:
    - "HashMap::insert"
    - "hashmap insert rust"
  short_queries:
    - "hashmap"
    - "插入"
    - "insert"

related_ids:
  - rust.hashmap.get
  - rust.hashmap.count_words

status: tested
tested_versions: ["1.100.1"]
min_version: "1.0"
version_note: "只在 stable 1.100.1 上实测；写法用的是 std 稳定 API"
sources:
  - "The Rust Programming Language（官方书）"
  - "std 文档"
---

# 往 HashMap 里存键值

## 功能描述

把一个键和它对应的值放进哈希表；键已存在则覆盖。

## 推荐代码

```rust
use std::collections::HashMap;

fn main() {
    let mut scores: HashMap<String, i32> = HashMap::new();
    scores.insert(String::from("tom"), 90);
    scores.insert(String::from("amy"), 85);

    let old = scores.insert(String::from("tom"), 95);   // 覆盖，返回旧值
    println!("旧值 = {:?}，现在 = {:?}", old, scores);
}
```

## 语句解释

### HashMap::new()

建一个空表。元素类型由第一次 `insert` 推出来，也可以写 `HashMap<String, i32>` 显式标注。

### insert(key, value)

键值都被**移动**进表里：之后原来的 `String` 变量不能再用（除非传引用或 clone）。

### let old = ...

返回值是 `Option<V>`：键原本存在就是 `Some(旧值)`，不存在就是 `None`。想做“存在就报错”可以用它判断。

## 原理解释

`insert` 先用键的 `Hash` 算出桶位置，再用 `Eq` 判断桶里有没有相同键。
有：把值替换掉，旧值作为 `Some` 返回；没有：把键值放进这个桶，返回 `None`。
因为要按哈希值定位桶，键必须是 `Eq + Hash`；`f64` 不满足 `Eq`，所以不能当键。

## 注意事项

- 键被移动进去，之后想再用原变量要 `clone()` 或一开始就插入引用（`HashMap<&str, _>`）。
- 插入顺序不保留；要顺序输出得 `BTreeMap` 或手动排序。
- 默认哈希器抗碰撞但不快，对性能敏感可换 `ahash` 之类（第三方 crate）。

## 使用场景

- 统计每个名字出现的次数
- 建立 id 到对象的映射
- 缓存计算结果
