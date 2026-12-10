---
id: rust.vec.iter_sum
title: "遍历 Vec 求和"
description: "把 `Vec` 里的元素逐个交给累加器，得到总和。"
language: rust
category_id: programming.std
module: "std::iter"
origin: builtin
qualname: "Iterator::sum"
signature: "let total: i32 = nums.iter().sum();"
args:
  - name: "nums"
    required: true
    accepts: "任何实现了 Iterator<Item=数值> 的东西，如 vec.iter()"
    nesting: "可以"
returns: "与元素同类型的数值：累加结果"

object:
  id: list.element
  name: "元素"
  aliases: [元素, 数组元素, 列表项, item, element]

action:
  id: traverse.walk
  name: "遍历"
  aliases: [遍历, 循环, 逐个处理, iterate, loop]

targets: ["求和", "sum", "累加", "总和", "遍历求和"]
utterances:
  direct:
    - "求数组里所有数的和"
    - "遍历列表累加"
  questions:
    - "怎么求 Vec 的元素总和"
    - "Rust 怎么遍历数组求和"
  colloquial:
    - "把这一串数加起来"
    - "算个总和"
  goal_based:
    - "统计总耗时"
    - "算总金额"
  technical:
    - "iter().sum()"
    - "rust sum iterator"
  short_queries:
    - "求和"
    - "sum"
    - "累加"

related_ids:
  - rust.vec.push
  - rust.vec.sort

status: tested
tested_versions: ["1.100.1"]
min_version: "1.0"
version_note: "只在 stable 1.100.1 上实测；写法用的是 std 稳定 API"
sources:
  - "The Rust Programming Language（官方书）"
  - "std 文档"
---

# 遍历 Vec 求和

## 功能描述

把 `Vec` 里的元素逐个交给累加器，得到总和。

## 推荐代码

```rust
fn main() {
    let nums = vec![3, 1, 4, 1, 5];
    let total: i32 = nums.iter().sum();
    println!("总和 = {}", total);

    let total_f = nums.iter().sum::<i32>() as f64 / nums.len() as f64;
    println!("平均值 = {:.2}", total_f);
}
```

## 语句解释

### nums.iter()

产生一个**借用**的迭代器：每个元素以 `&i32` 出现，不把所有权交出去，所以 `nums` 用完还能用。

### sum()

消费型适配器：把迭代器取空，把每项加进内部累加器，返回一个值。因为要消费，调用之后这个迭代器就不能再用了。

### let total: i32

必须写清类型。`sum()` 的返回类型取决于累加器类型，编译器无法从 `println!` 反推，所以要么标注变量类型，要么用 `sum::<i32>()` 指定。

## 原理解释

迭代器是**惰性**的：`nums.iter()` 这一步不做任何计算，只描述“怎么取下一个”。
`sum()` 触发消费：内部循环调用 `next()` 直到返回 `None`，每次把值加进 `acc`。
所以时间和内存都是 O(n)、常数额外内存——没有中间数组，也没有一次性把所有元素读出来。

## 注意事项

- 整数相加可能溢出：`i32` 溢出在 debug 下 panic、release 下回绕。数值大就换 `i64`/`u64`。
- `sum()` 消费迭代器；还要用同一个迭代器就先 `clone()` 或重新 `iter()`。
- 浮点求和顺序会影响末位精度，需要稳定结果时不要指望 `sum()` 的累加顺序。

## 使用场景

- 统计一列数字的总和
- 算平均值（除以 len）
- 累加循环里的中间结果
