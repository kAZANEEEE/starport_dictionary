---
id: rust.vec.push
title: "往 Vec 末尾追加元素"
description: "把一个值放到 `Vec`（可变长数组）的末尾，长度加一。"
language: rust
category_id: programming.std
module: "std::vec::Vec"
origin: builtin
qualname: "Vec::push"
signature: "vec.push(value)"
args:
  - name: "value"
    required: true
    accepts: "要放进去的值，类型必须和 Vec 里的元素类型一致"
    nesting: "可以，变量或字面量都行"
returns: "()（没有返回值）：元素被放进容器本身，不返回新集合"

object:
  id: list.element
  name: "元素"
  aliases: [元素, 数组元素, 列表项, item, element]

action:
  id: modify.change
  name: "修改"
  aliases: [修改, 追加, 写入, 改成, modify, append]

targets: ["追加", "push", "末尾添加", "vec", "加元素"]
utterances:
  direct:
    - "往 Vec 里追加元素"
    - "往数组末尾加一个值"
  questions:
    - "怎么往 Vec 里添加元素"
    - "Rust 怎么往列表里加东西"
  colloquial:
    - "往那一串数后面再塞一个"
    - "这个数组还能不能再加一个"
  goal_based:
    - "动态收集一批结果"
    - "循环里不断往容器里放数据"
  technical:
    - "Vec::push"
    - "vec push rust"
  short_queries:
    - "push"
    - "追加"
    - "vec"

related_ids:
  - rust.vec.iter_sum
  - rust.vec.sort

status: tested
tested_versions: ["1.100.1"]
min_version: "1.0"
version_note: "只在 stable 1.100.1 上实测；写法用的是 std 稳定 API"
sources:
  - "The Rust Programming Language（官方书）"
  - "std 文档"
---

# 往 Vec 末尾追加元素

## 功能描述

把一个值放到 `Vec`（可变长数组）的末尾，长度加一。

## 推荐代码

```rust
fn main() {
    let mut nums: Vec<i32> = vec![1, 2, 3];
    nums.push(4);                    // 追加到末尾
    nums.push(5);
    println!("{:?} 长度={}", nums, nums.len());
}
```

## 语句解释

### let mut nums

要修改 Vec 的长度，变量本身必须是**可变**的（`mut`）。不加 `mut` 编译器直接报 `cannot borrow ... as mutable`，因为 `push` 需要独占的可变借用。

### Vec<i32>

类型写全了是 `Vec<i32>`：外层是动态数组，尖括号里是元素类型。`vec![1,2,3]` 也能用，元素类型由字面量推成 `i32`。

### push(value)

方法接收 `&mut self` 和值本身，把值移动到堆上的缓冲区末尾。返回值是 `()`——它改的是容器，不是造一个新容器。

## 原理解释

`Vec` 内部是「指针 + 长度 + 容量」三件套，`push` 只改长度和内存里的那个位置。
  - 容量够：直接在末尾写值、长度 +1，不发生内存分配。
  - 容量不够：向分配器申请一块更大的内存，把旧数据整体搬过去，容量翻倍，再写入。
因为可能要搬内存，`push` 会在元素被移动时让旧位置失效——这就是它要求可变借用、而不许同时存在不可变借用的原因。

## 注意事项

- `push` 只能加一个；一次加多个用 `extend(iter)`。
- `push` 之后 `len()` 变、`capacity()` 不一定变（容量是翻倍增长的）。
- 持有元素引用时不能 `push`：会触发借用冲突，编译器会告诉你先结束借用。

## 使用场景

- 循环里收集筛出来的结果
- 逐步构造一个动态列表
- 把读到的多行文本存起来
