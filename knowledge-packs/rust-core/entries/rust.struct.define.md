---
id: rust.struct.define
title: "定义结构体并创建实例"
description: "把几个相关字段定义成一个具名类型，再用它创建实例。"
language: rust
category_id: programming.std
module: "std"
origin: builtin
qualname: "struct / impl"
signature: "struct Point { x: i32, y: i32 }"
args: []
returns: "结构体类型；实例用 `Point { x, y }` 创建"

object:
  id: type.annotation
  name: "类型定义"
  aliases: [类型, 结构体, 自定义类型, struct, type]

action:
  id: create.new
  name: "创建"
  aliases: [创建, 新建, 定义, create, new]

targets: ["结构体", "struct", "impl", "字段", "自定义类型"]
utterances:
  direct:
    - "定义结构体"
    - "创建自己的数据类型"
  questions:
    - "Rust 的 struct 怎么定义"
    - "怎么把几个字段打包成一个类型"
  colloquial:
    - "把几个字段凑成一个整体"
    - "搞一个自定义类型"
  goal_based:
    - "表示一条记录"
    - "把配置项打包"
  technical:
    - "struct definition"
    - "impl struct"
    - "derive Debug"
  short_queries:
    - "结构体"
    - "struct"
    - "字段"

related_ids:
  - rust.struct.impl

status: tested
tested_versions: ["1.100.1"]
min_version: "1.0"
version_note: "只在 stable 1.100.1 上实测；写法用的是 std 稳定 API"
sources:
  - "The Rust Programming Language（官方书）"
  - "std 文档"
---

# 定义结构体并创建实例

## 功能描述

把几个相关字段定义成一个具名类型，再用它创建实例。

## 推荐代码

```rust
#[derive(Debug)]
struct Point {
    x: i32,
    y: i32,
}

impl Point {
    fn new(x: i32, y: i32) -> Self {
        Point { x, y }
    }
    fn len_sq(&self) -> i32 {
        self.x * self.x + self.y * self.y
    }
}

fn main() {
    let p = Point::new(3, 4);
    println!("{:?} 到原点距离平方 = {}", p, p.len_sq());
}
```

## 语句解释

### struct Point { x: i32, y: i32 }

定义类型：字段名 + 类型，没有值。它只是一个“形状”，不占内存，直到创建实例。

### impl Point { fn new(...) -> Self }

`impl` 块里放方法。`new` 是关联函数（没有 `self`），用 `Point::new(...)` 调。

### fn len_sq(&self)

第一个参数是 `&self` 的方法可以 `p.len_sq()` 调用；`&self` 表示借用实例、不拿走所有权。

### #[derive(Debug)]

让编译器自动生成 `Debug` 实现，才能用 `{:?}` 打印整个结构体。

## 原理解释

结构体的内存布局就是字段依次排开（可能有对齐填充），字段名只在编译期存在，运行时没有名字。
`Point { x, y }` 创建实例时，每个字段都必须给值；少字段编译失败，多用 `..Default::default()` 补。
`impl` 里的方法本质是第一个参数为 `self`/`&self`/`&mut self` 的函数，Rust 用 `self` 的写法把“谁在调用”编码进类型。

## 注意事项

- 字段默认私有；跨模块访问要标 `pub`。
- 没有 `#[derive(Debug)]` 时 `{:?}` 会编译失败——这是新手最常见的报错。
- `&mut self` 才能改字段；只读用 `&self`，需要消耗实例才用 `self`。

## 使用场景

- 表示一条业务记录
- 把多个配置项打包
- 作为集合元素承载结构化数据
