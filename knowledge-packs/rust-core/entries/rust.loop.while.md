---
id: rust.loop.while
title: "条件成立时反复执行"
description: "每轮开始前判断条件，为真就执行循环体。"
language: rust
category_id: programming.std
module: "std::ops"
origin: builtin
qualname: "while 循环"
signature: "while cond { ... }"
args:
  - name: "cond"
    required: true
    accepts: "布尔表达式，每轮开始前求值"
    nesting: "可以"
returns: "()"

object:
  id: list.element
  name: "元素"
  aliases: [元素, 数组元素, 列表项, item, element]

action:
  id: traverse.walk
  name: "遍历"
  aliases: [遍历, 循环, 逐个处理, iterate, loop]

targets: ["while", "循环", "条件循环", "loop", "break"]
utterances:
  direct:
    - "while 循环写法"
    - "条件满足就一直循环"
  questions:
    - "Rust 的 while 怎么写"
    - "循环次数不知道怎么办"
  colloquial:
    - "一直转到条件不成立"
    - "靠条件停的循环"
  goal_based:
    - "等某个状态变化"
    - "读取直到文件结束"
  technical:
    - "while loop"
    - "loop break"
  short_queries:
    - "while"
    - "循环"
    - "条件循环"

related_ids:
  - rust.loop.for_range

status: tested
tested_versions: ["1.100.1"]
min_version: "1.0"
version_note: "只在 stable 1.100.1 上实测；写法用的是 std 稳定 API"
sources:
  - "The Rust Programming Language（官方书）"
  - "std 文档"
---

# 条件成立时反复执行

## 功能描述

每轮开始前判断条件，为真就执行循环体。

## 推荐代码

```rust
fn main() {
    let mut n = 10;
    let mut steps = 0;
    while n > 1 {                 // 次数未知，靠条件停
        n = if n % 2 == 0 { n / 2 } else { 3 * n + 1 };
        steps += 1;
    }
    println!("走了 {} 步回到 1", steps);

    let mut count = 0;
    loop {                        // 无限循环：靠 break 退出
        count += 1;
        if count == 3 { break; }
    }
    println!("count = {}", count);
}
```

## 语句解释

### while n > 1

条件在每轮**开始前**求值；为假则一次都不执行。条件表达式必须是 `bool`，Rust 不接受 `while n`（没有真值隐式转换）。

### n = if ... { ... } else { ... }

`if` 是表达式，可以直接赋值；两个分支必须返回同类型。

### loop { ... break; }

`loop` 是无限循环，只能用 `break` 退出；`break` 后面带值还能当返回值用。

## 原理解释

`while` 展开为：判断条件 → 执行体 → 回到判断。条件为假时跳到循环后。
因为条件每次重新求值，循环体里改的变量（这里是 `n`）会直接影响下一轮判断。
`loop` 没有条件，编译器知道它至少执行一次，也允许 `break value` 把值带出来。

## 注意事项

- 忘记改条件里的变量就是死循环；`loop` 更要小心。
- 条件是 `bool`，写 `while 1` 会编译失败（C 的习惯要改）。
- 要在中途跳出多层循环，用带标签的 `break 'outer`。

## 使用场景

- 等某个状态变化
- 次数不定地迭代
- 菜单循环直到用户退出
