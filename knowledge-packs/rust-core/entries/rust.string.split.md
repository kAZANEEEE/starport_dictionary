---
id: rust.string.split
title: "按分隔符切分字符串"
description: "用分隔符把一段文本拆成若干片段。"
language: rust
category_id: programming.std
module: "std::str"
origin: builtin
qualname: "str::split"
signature: "text.split(sep).collect::<Vec<_>>()"
args:
  - name: "sep"
    required: true
    accepts: "分隔符：字符、字符串或闭包"
    nesting: "可以"
returns: "迭代器 Split：要 collect 或 for 才能取到片段"

object:
  id: string.text
  name: "字符串文本"
  aliases: [字符串, 文本, string, str, 文字]

action:
  id: convert.transform
  name: "转换"
  aliases: [转换, 变成, 转成, convert, parse]

targets: ["切分", "split", "按逗号", "拆分", "分割"]
utterances:
  direct:
    - "按逗号切分字符串"
    - "把字符串拆成多段"
  questions:
    - "Rust 怎么 split 字符串"
    - "怎么按分隔符拆开"
  colloquial:
    - "把这一行按逗号掰开"
    - "拆成好几块"
  goal_based:
    - "解析 CSV 行"
    - "读配置里的列表"
  technical:
    - "str::split"
    - "split collect Vec"
  short_queries:
    - "切分"
    - "split"
    - "拆分"

related_ids:
  - rust.string.trim
  - rust.string.parse_int

status: tested
tested_versions: ["1.100.1"]
min_version: "1.0"
version_note: "只在 stable 1.100.1 上实测；写法用的是 std 稳定 API"
sources:
  - "The Rust Programming Language（官方书）"
  - "std 文档"
---

# 按分隔符切分字符串

## 功能描述

用分隔符把一段文本拆成若干片段。

## 推荐代码

```rust
fn main() {
    let line = "a,b,c";
    let parts: Vec<&str> = line.split(',').collect();
    println!("{:?} 共 {} 段", parts, parts.len());

    for p in "x y z".split(' ') {
        print!("[{}]", p);
    }
    println!();

    let nums: Vec<i32> = "1,2,3".split(',').map(|s| s.parse().unwrap()).collect();
    println!("{:?}", nums);
}
```

## 语句解释

### .split(',')

参数是**模式**（pattern）：`char`、`&str` 或闭包都行。返回惰性迭代器，片段是原字符串的**切片**（借用，不复制）。

### collect::<Vec<&str>>()

把片段收进 Vec。因为片段借用原字符串，所以原字符串必须活得比 Vec 久。

### .map(|s| s.parse().unwrap())

把每段转成整数：`parse()` 返回 `Result`，`unwrap()` 表示“这里失败就 panic”。生产代码应换成 `?` 或 `match`。

## 原理解释

`split` 不创建新字符串，只记录“从哪到哪是一段”，每段是原文本的 `&str` 切片。
切分按模式匹配逐个找分隔符位置，找到就产出一段；因此内存开销只有 Vec 的指针和长度。
空片段规则要注意：`"a,,b".split(',')` 会产出 `""`；要跳过空段用 `split(',').filter(|s| !s.is_empty())`。

## 注意事项

- 切片借用原字符串：原字符串被释放或修改时，Vec 里的片段不能再用（借用检查会拦）。
- 需要拥有所有权就 `.map(|s| s.to_string()).collect::<Vec<String>>()`。
- `split_whitespace()` 会自动处理连续空格，比 `split(' ')` 稳。

## 使用场景

- 解析一行配置
- 处理 CSV/日志字段
- 把用户输入按空格拆成参数
