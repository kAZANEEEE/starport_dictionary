---
id: rust.vec.filter_iter
title: "过滤出满足条件的元素"
description: "保留闭包返回 `true` 的元素，其余丢掉。"
language: rust
category_id: programming.std
module: "std::iter"
origin: builtin
qualname: "Iterator::filter"
signature: "nums.iter().filter(|x| **x > 2).collect::<Vec<_>>()"
args:
  - name: "闭包"
    required: true
    accepts: "接收元素引用、返回 bool"
    nesting: "可以"
returns: "迭代器：还要 `collect()` 才能变成新集合"

object:
  id: list.element
  name: "元素"
  aliases: [元素, 数组元素, 列表项, item, element]

action:
  id: filter.select
  name: "筛选"
  aliases: [筛选, 过滤, 只保留, filter]

targets: ["过滤", "filter", "筛选", "只保留", "retain"]
utterances:
  direct:
    - "筛选出大于某个数的元素"
    - "过滤列表"
  questions:
    - "怎么过滤 Vec 里的元素"
    - "Rust 怎么只保留符合条件的"
  colloquial:
    - "把不要的挑出去"
    - "只留下大的"
  goal_based:
    - "只处理有效数据"
    - "筛出异常项"
  technical:
    - "iter().filter()"
    - "filter closure rust"
  short_queries:
    - "过滤"
    - "筛选"
    - "filter"

related_ids:
  - rust.vec.map_iter
  - rust.vec.sort

status: tested
tested_versions: ["1.100.1"]
min_version: "1.0"
version_note: "只在 stable 1.100.1 上实测；写法用的是 std 稳定 API"
sources:
  - "The Rust Programming Language（官方书）"
  - "std 文档"
---

# 过滤出满足条件的元素

## 功能描述

保留闭包返回 `true` 的元素，其余丢掉。

## 推荐代码

```rust
fn main() {
    let nums = vec![3, 1, 4, 1, 5, 9];
    let big: Vec<i32> = nums.iter().filter(|x| **x > 3).copied().collect();
    println!("大于 3 的：{:?}", big);

    let words = vec!["ok", "error", "warn", "info"];
    let errs: Vec<&str> = words.iter().filter(|w| w.starts_with("err")).cloned().collect();
    println!("错误级别：{:?}", errs);
}
```

## 语句解释

### |x| **x > 3

闭包参数 `x` 的类型是 `&&i32`（迭代器给的是 `&i32`，`filter` 又借一层），所以要解两次引用才能比较。这是 `filter` 最容易卡的地方。

### copied()

把 `&i32` 转成 `i32`，让结果能收进 `Vec<i32>`。字符串那种不是 Copy 的类型用 `cloned()`。

### collect()

终结操作：把迭代器里的元素收进某个集合。目标类型必须能推断出来（这里靠左边的 `Vec<i32>`）。

## 原理解释

`filter` 是**惰性**适配器：它只包了一层，真正取元素时才逐个判断。
每个元素先交给闭包，`true` 就 `next()` 返回它、`false` 就继续取下一个——所以不会为被过滤掉的元素分配内存。
因此 `filter` 单独用没有任何效果，必须跟 `collect` / `for` / `count` 这类消费操作配对。

## 注意事项

- `filter` 里拿到的可能是双重引用，`**x` 解两次才能比大小；报错信息里能看到 `&&`。
- 忘记 `collect()` 时编译器提示“unused must_use”——迭代器没被消费。
- 过滤只读不移动元素，要拿走所有权用 `into_iter()`。

## 使用场景

- 从结果里挑出满足条件的项
- 跳过脏数据
- 只统计错误级别日志
