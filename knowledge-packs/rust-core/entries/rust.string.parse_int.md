---
id: rust.string.parse_int
title: "字符串转整数"
description: "把文本解析成整数或浮点数；失败不会 panic，而是返回 `Err`。"
language: rust
category_id: programming.std
module: "std::str"
origin: builtin
qualname: "str::parse"
signature: "let n: i32 = text.parse()?;"
args:
  - name: "text"
    required: true
    accepts: "要转换的字符串/切片"
    nesting: "可以"
returns: "Result<T, ParseIntError>：成功是 Ok(T)，失败是 Err"

object:
  id: string.text
  name: "字符串文本"
  aliases: [字符串, 文本, string, str, 文字]

action:
  id: convert.transform
  name: "转换"
  aliases: [转换, 变成, 转成, convert, parse]

targets: ["字符串转数字", "parse", "转整数", "类型转换", "解析数字"]
utterances:
  direct:
    - "字符串转整数"
    - "把文本变成数字"
  questions:
    - "Rust 怎么把 String 转成 i32"
    - "怎么把输入解析成数字"
  colloquial:
    - "把这一串字符当数字用"
    - "读进来的数转成能算的"
  goal_based:
    - "读配置里的端口号"
    - "处理用户输入的数字"
  technical:
    - "str::parse"
    - "parse::<i32>"
    - "ParseIntError"
  short_queries:
    - "转数字"
    - "parse"
    - "类型转换"

related_ids:
  - rust.result.question
  - rust.string.split

status: tested
tested_versions: ["1.100.1"]
min_version: "1.0"
version_note: "只在 stable 1.100.1 上实测；写法用的是 std 稳定 API"
sources:
  - "The Rust Programming Language（官方书）"
  - "std 文档"
---

# 字符串转整数

## 功能描述

把文本解析成整数或浮点数；失败不会 panic，而是返回 `Err`。

## 推荐代码

```rust
fn main() {
    let good = "42";
    let n: i32 = good.parse().unwrap();
    println!("{} + 1 = {}", n, n + 1);

    let bad = "4x2";
    match bad.parse::<i32>() {
        Ok(v) => println!("解析成功：{}", v),
        Err(e) => println!("解析失败：{}", e),
    }

    let f: f64 = "3.5".parse().unwrap_or(0.0);
    println!("浮点：{}", f);
}
```

## 语句解释

### .parse()

泛型方法：目标类型必须能从上下文推出来（左边标注 `i32`，或写 `parse::<i32>()`）。没写清就报 “type annotations needed”。

### .unwrap()

成功就取值、失败就 panic。适合“确定不会失败”的场景，不适合处理用户输入。

### match ... Ok/Err

显式处理两种结果：`Ok(v)` 拿值、`Err(e)` 拿错误信息。这是处理外部输入的推荐写法。

## 原理解释

`parse` 逐字符检查是否符合目标数字的字面语法（可选正负号、数字、范围检查）。
遇到第一个非法字符就提前返回 `Err(ParseIntError)`，不会解析一半给你半个数。
所以“失败是返回值”而不是异常：调用方必须显式处理，编译器不会让你忽略它（`Result` 标了 `#[must_use]`）。

## 注意事项

- 溢出会返回 `Err`（例如把 `"99999999999"` 解析成 `i32`），不会静默截断。
- `"3.5".parse::<i32>()` 会失败——小数要用 `f64`。
- 带空格的字符串先 `trim()`，否则解析失败。

## 使用场景

- 读取用户输入并计算
- 解析配置文件里的数字
- 把 CSV 字段转成数值
