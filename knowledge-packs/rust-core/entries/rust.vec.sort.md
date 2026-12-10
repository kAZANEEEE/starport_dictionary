---
id: rust.vec.sort
title: "给 Vec 排序"
description: "就地把 `Vec` 的元素按升序重排。"
language: rust
category_id: programming.std
module: "std::vec::Vec"
origin: builtin
qualname: "Vec::sort / sort_by"
signature: "vec.sort(); vec.sort_by(|a, b| a.cmp(b))"
args:
  - name: "vec"
    required: true
    accepts: "要排序的 Vec，必须可变"
    nesting: "可以"
returns: "()：就地排序，不返回新 Vec"

object:
  id: list.element
  name: "元素"
  aliases: [元素, 数组元素, 列表项, item, element]

action:
  id: sort.order
  name: "排序"
  aliases: [排序, 排列, 从小到大, sort]

targets: ["排序", "sort", "从小到大", "sort_by", "升降序"]
utterances:
  direct:
    - "给数组排序"
    - "把列表从小到大排"
  questions:
    - "怎么给 Vec 排序"
    - "Rust 数组怎么按大小排"
  colloquial:
    - "把这几个数排一下序"
    - "从小到大捋一遍"
  goal_based:
    - "按分数排名"
    - "输出前几名"
  technical:
    - "Vec::sort"
    - "sort_by cmp"
  short_queries:
    - "排序"
    - "sort"
    - "排一下"

related_ids:
  - rust.vec.push
  - rust.vec.filter_iter

status: tested
tested_versions: ["1.100.1"]
min_version: "1.0"
version_note: "只在 stable 1.100.1 上实测；写法用的是 std 稳定 API"
sources:
  - "The Rust Programming Language（官方书）"
  - "std 文档"
---

# 给 Vec 排序

## 功能描述

就地把 `Vec` 的元素按升序重排。

## 推荐代码

```rust
fn main() {
    let mut nums = vec![3, 1, 4, 1, 5];
    nums.sort();                                  // 升序
    println!("{:?}", nums);

    let mut words = vec!["pear", "apple", "fig"];
    words.sort();                                 // 字符串按字典序
    println!("{:?}", words);

    nums.sort_by(|a, b| b.cmp(a));                // 降序：反过来比
    println!("{:?}", nums);
}
```

## 语句解释

### nums.sort()

要求元素类型实现 `Ord`（全序）。整数、字符串都实现了；浮点数 `f64` **没有**实现 `Ord`，所以 `sort()` 不能直接用在 `Vec<f64>` 上。

### sort_by(|a, b| b.cmp(a))

自定义比较：闭包返回 `Ordering`（`Less`/`Equal`/`Greater`）。把 `b.cmp(a)` 反过来写就是降序。

### 就地排序

`sort` 改的是原 Vec，不返回新集合；想要副本就 `let mut copy = nums.clone();` 再排。

## 原理解释

`sort()` 是稳定排序（相等元素保持原相对顺序），内部用的是归并排序的变体，需要额外 O(n) 内存。
`sort_unstable()` 用快排变体、不保证稳定，但省内存也快一些；元素没有“相等要保序”的需求时用它。
比较由 `Ord::cmp` 决定，所以排序的语义完全取决于元素类型的 `cmp` 实现，不取决于 `sort` 本身。

## 注意事项

- `Vec<f64>` 排序要用 `sort_by(|a, b| a.partial_cmp(b).unwrap())`，并自己保证没有 `NaN`。
- `sort` 需要 `&mut self`，变量必须 `mut`。
- 排序会移动元素，排序前拿到的引用会失效（借用检查会拦住你）。

## 使用场景

- 输出排行榜
- 把无序结果整理成可读顺序
- 按字段排序后再取前 N
