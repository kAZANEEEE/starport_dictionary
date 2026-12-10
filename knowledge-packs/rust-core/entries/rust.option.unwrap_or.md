---
id: rust.option.unwrap_or
title: "Option 取值并给兜底"
description: "把 `Option<T>` 取成 `T`：有值用它，没值用你给的默认值。"
language: rust
category_id: programming.std
module: "std::option::Option"
origin: builtin
qualname: "Option::unwrap_or / unwrap_or_else"
signature: "opt.unwrap_or(default)"
args:
  - name: "default"
    required: true
    accepts: "为空时要用的替代值"
    nesting: "可以"
returns: "T：有值就是里面的值，没值就是 default"

object:
  id: option.value
  name: "可选值"
  aliases: [可选值, 可能为空的值, Option, Some, None]

action:
  id: get.obtain
  name: "获取"
  aliases: [获取, 取出, 读取, 拿到, get]

targets: ["兜底", "默认值", "unwrap_or", "Option", "可能为空"]
utterances:
  direct:
    - "Option 为空时给默认值"
    - "取值带兜底"
  questions:
    - "Rust 怎么给 Option 默认值"
    - "Option 取不到怎么办"
  colloquial:
    - "查不到就用个默认的"
    - "没有就凑一个"
  goal_based:
    - "配置缺省值"
    - "读缓存未命中时的默认返回"
  technical:
    - "unwrap_or"
    - "unwrap_or_else"
    - "Option default"
  short_queries:
    - "兜底"
    - "默认值"
    - "unwrap_or"

related_ids:
  - rust.hashmap.get
  - rust.result.question

status: tested
tested_versions: ["1.100.1"]
min_version: "1.0"
version_note: "只在 stable 1.100.1 上实测；写法用的是 std 稳定 API"
sources:
  - "The Rust Programming Language（官方书）"
  - "std 文档"
---

# Option 取值并给兜底

## 功能描述

把 `Option<T>` 取成 `T`：有值用它，没值用你给的默认值。

## 推荐代码

```rust
fn main() {
    let some: Option<i32> = Some(5);
    let none: Option<i32> = None;

    println!("{}", some.unwrap_or(0));            // 5
    println!("{}", none.unwrap_or(0));            // 0

    let name: Option<String> = None;
    let shown = name.unwrap_or_else(|| String::from("匿名"));
    println!("{}", shown);
}
```

## 语句解释

### unwrap_or(0)

`Some(v)` → 返回 `v`；`None` → 返回参数。参数类型必须和 `T` 一致（不是引用）。

### unwrap_or_else(|| ...)

参数是**闭包**，只在 `None` 时才调用。默认值计算代价高、或有副作用时用它，避免白算。

### unwrap() 的区别

`unwrap()` 在 `None` 时直接 panic；`unwrap_or*` 永远不 panic。处理外部输入时不要用 `unwrap`。

## 原理解释

`Option<T>` 在内存里带一个标签位：`Some` 表示后面存了 `T`，`None` 表示没有。
`unwrap_or` 先看标签：`Some` 分支直接取出内部值，`None` 分支返回传入的默认值。
因为两个分支都返回 `T`，所以不存在“可能没值”的返回类型——这就是它比裸 `None` 安全的地方：编译器强迫你在取值时处理两种可能。

## 注意事项

- `unwrap_or` 的默认值总会被求值（即使有值），有开销就用 `unwrap_or_else`。
- `String` 这类非 Copy 类型，`unwrap_or` 会把默认 String 移动进去；要复用默认值用 `unwrap_or_default()`。
- 需要“有值就处理、没值就跳过”用 `if let Some(v) = opt`。

## 使用场景

- 读配置缺省
- 查缓存未命中返回默认
- 解析可选的命令行参数
