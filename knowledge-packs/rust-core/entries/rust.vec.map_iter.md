---
id: rust.vec.map_iter
title: "把每个元素转换成另一种值"
description: "对每个元素施加同一个函数，得到新集合，不改原集合。"
language: rust
category_id: programming.std
module: "std::iter"
origin: builtin
qualname: "Iterator::map"
signature: "nums.iter().map(|x| x * 2).collect::<Vec<_>>()"
args:
  - name: "闭包"
    required: true
    accepts: "接收元素，返回新值"
    nesting: "可以"
returns: "迭代器：需要 `collect()` 或其他消费操作"

object:
  id: list.element
  name: "元素"
  aliases: [元素, 数组元素, 列表项, item, element]

action:
  id: convert.transform
  name: "转换"
  aliases: [转换, 变成, 转成, convert, parse]

targets: ["映射", "map", "转换", "collect", "每个元素"]
utterances:
  direct:
    - "把每个元素乘以2"
    - "对每个元素做转换"
  questions:
    - "怎么对 Vec 每个元素做处理"
    - "Rust 怎么做映射"
  colloquial:
    - "每个都翻一倍"
    - "统一改一下"
  goal_based:
    - "批量格式化输出"
    - "统一单位换算"
  technical:
    - "iter().map()"
    - "map collect rust"
  short_queries:
    - "映射"
    - "map"
    - "转换"

related_ids:
  - rust.vec.filter_iter

status: tested
tested_versions: ["1.100.1"]
min_version: "1.0"
version_note: "只在 stable 1.100.1 上实测；写法用的是 std 稳定 API"
sources:
  - "The Rust Programming Language（官方书）"
  - "std 文档"
---

# 把每个元素转换成另一种值

## 功能描述

对每个元素施加同一个函数，得到新集合，不改原集合。

## 推荐代码

```rust
fn main() {
    let nums = vec![1, 2, 3];
    let doubled: Vec<i32> = nums.iter().map(|x| x * 2).collect();
    println!("{:?} → {:?}", nums, doubled);

    let names = vec!["tom", "amy"];
    let shouts: Vec<String> = names.iter().map(|n| format!("{}!", n.to_uppercase())).collect();
    println!("{:?}", shouts);
}
```

## 语句解释

### |x| x * 2

闭包参数 `x` 是 `&i32`；`* 2` 对引用做算术，Rust 会自动解引用，所以不用写 `**x`。

### map(...)

一对一：一个元素出一个结果，元素个数不变。返回的仍是惰性迭代器，不立刻计算。

### collect()

把结果收集成集合；目标类型由变量类型标注决定（`Vec<i32>` / `Vec<String>`）。

## 原理解释

`map` 只是**记录**“每个元素要经过这个函数”，不执行。
`collect()` 才驱动循环：逐个 `next()` → 调用闭包 → 把结果 `push` 进新集合。
原集合没有被移动（`iter()` 是借用），所以内存里同时存在新旧两份——大数据要注意这点。

## 注意事项

- `map` 里想返回多个元素时要配 `flat_map`，否则会得到 `Vec<Vec<T>>`。
- `collect()` 的目标类型必须写得出来，否则编译报 “type annotations needed”。
- 要就地改元素用 `iter_mut()` + `for_each`，不是 `map`（`map` 返回新值）。

## 使用场景

- 批量为字符串加前缀
- 单位换算
- 把结构体转成展示用的字符串
