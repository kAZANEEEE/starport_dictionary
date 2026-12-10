---
id: rust.loop.for_range
title: "用 for 循环遍历范围"
description: "按区间逐个取值执行循环体，区间是左闭右开。"
language: rust
category_id: programming.std
module: "std::ops::Range"
origin: builtin
qualname: "for i in 0..n"
signature: "for i in 0..n { ... }"
args:
  - name: "0..n"
    required: true
    accepts: "左闭右开的范围；含右端用 0..=n"
    nesting: "可以"
returns: "()：循环本身无返回值，值要靠外部变量收集"

object:
  id: list.element
  name: "元素"
  aliases: [元素, 数组元素, 列表项, item, element]

action:
  id: traverse.walk
  name: "遍历"
  aliases: [遍历, 循环, 逐个处理, iterate, loop]

targets: ["for", "范围", "循环", "range", "step_by"]
utterances:
  direct:
    - "for 循环循环 n 次"
    - "按范围遍历"
  questions:
    - "Rust 的 for 循环怎么写"
    - "0 到 n 怎么循环"
  colloquial:
    - "从 0 数到 n"
    - "跑 n 遍"
  goal_based:
    - "重试若干次"
    - "打印 1 到 100"
  technical:
    - "for i in 0..n"
    - "Range"
    - "inclusive range"
  short_queries:
    - "for"
    - "循环"
    - "range"

related_ids:
  - rust.loop.while
  - rust.vec.iter_sum

status: tested
tested_versions: ["1.100.1"]
min_version: "1.0"
version_note: "只在 stable 1.100.1 上实测；写法用的是 std 稳定 API"
sources:
  - "The Rust Programming Language（官方书）"
  - "std 文档"
---

# 用 for 循环遍历范围

## 功能描述

按区间逐个取值执行循环体，区间是左闭右开。

## 推荐代码

```rust
fn main() {
    for i in 0..5 {                 // 0,1,2,3,4（不含 5）
        print!("{} ", i);
    }
    println!();

    for i in 1..=5 {                // 1..5 含 5
        print!("{} ", i);
    }
    println!();

    for i in (0..10).step_by(2) {   // 步长 2
        print!("{} ", i);
    }
    println!();
}
```

## 语句解释

### 0..5

`Range`：左闭右开，产出 0、1、2、3、4。想含右端写 `0..=5`（`RangeInclusive`）。

### (0..10).step_by(2)

把范围变成迭代器再改步长，产出 0、2、4、6、8。

### for i in ...

Rust 的 `for` 底层就是迭代器：每次 `next()` 取一个，取到 `None` 结束。所以任何迭代器都能放进 `for`。

## 原理解释

`for x in expr` 会调用 `expr.into_iter()` 拿到迭代器，然后循环 `next()`。
所以它不依赖下标变量，也就**不会出现越界**——写法比 C 的 `for (i=0;i<n;i++)` 安全。
`0..n` 不分配内存，只记两个边界值，每次 `next()` 自增并判断是否到达上界。

## 注意事项

- `0..n` 不含 n，`0..=n` 含 n——差一个的 bug 多半在这一位。
- 要在循环里改外部变量，变量要 `let mut`。
- 需要下标和值同时用 `for (i, v) in vec.iter().enumerate()`。

## 使用场景

- 固定次数重试
- 打印序列
- 按下标处理数组
