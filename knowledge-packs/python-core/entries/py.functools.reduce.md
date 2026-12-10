---
id: py.functools.reduce
title: "用 reduce 把序列归约成一个值"
description: "用一个二元函数，把序列从头到尾累积成一个结果。"
language: python
category_id: programming.functools
module: "functools"
origin: stdlib
import: "from functools import reduce"
qualname: "functools.reduce"
signature: "reduce(func, iterable, initial)"
args:
  - name: "func"
    required: true
    accepts: "接收两个参数的函数"
    nesting: "可以"
  - name: "iterable"
    required: true
    accepts: "要归约的序列"
    nesting: "可以"
  - name: "initial"
    required: false
    accepts: "初始值，建议总是给"
    nesting: "可以"
returns: "归约后的单个值"

object:
  id: list.element
  name: "列表元素"
  aliases: [列表, 数组, 列表元素, list, 元素]

action:
  id: traverse.walk
  name: "遍历"
  aliases: [遍历, 循环, 逐个, iterate]

targets: ["归约", "累积", "reduce", "折叠", "连乘"]
utterances:
  direct:
    - "用 reduce 求和"
    - "把列表归约成一个值"
  questions:
    - "Python 的 reduce 怎么用"
    - "怎么把序列累积成一个结果"
  colloquial:
    - "一路累积算下去"
    - "全都揉成一个值"
  goal_based:
    - "求累积乘积"
    - "拼接列表里的字符串"
  technical:
    - "functools.reduce"
    - "fold"
  short_queries:
    - "归约"
    - "reduce"
    - "累积"

related_ids:
  - py.list.sum_max
  - py.functools.lru_cache

status: tested
tested_versions: ["3.10", "3.11", "3.12", "3.13", "3.14"]
min_version: "3.10"
version_note: "3.10–3.14 实测；写法本身在 3.9 也成立（pairwise 需要 3.10+）"
sources:
  - "Python 官方文档"
  - "PEP 官方说明"
---

# 用 reduce 把序列归约成一个值

## 功能描述

用一个二元函数，把序列从头到尾累积成一个结果。

## 推荐代码

```python
from functools import reduce

nums = [1, 2, 3, 4]
print(reduce(lambda a, b: a + b, nums))              # 10
print(reduce(lambda a, b: a * b, nums))              # 24
print(reduce(lambda a, b: a + b, nums, 100))         # 110（带初始值）

words = ["a", "b", "c"]
print(reduce(lambda a, b: a + b, words, ""))         # abc

# 大多数情况有更直接的写法
print(sum(nums), max(nums), "".join(words))
```

## 语句解释

### reduce(func, iterable)

先取前两个元素调用 `func`，把结果和第三个元素再调用 `func`，依此类推，最后返回单个值。

### 第三个参数 initial

给了初始值就从它开始累积；空序列且没有初始值会抛 `TypeError`。

### lambda a, b: ...

`a` 是累积结果，`b` 是下一个元素——参数顺序容易写反。

## 原理解释

`reduce` 维护一个累加器 `acc`：初始化为第一项（或 initial），然后逐项 `acc = func(acc, item)`。
它把「二元运算」折叠到整个序列上，所以结果类型可以和元素类型不同（比如列表 → 字符串）。
这也意味着运算必须满足你期望的结合顺序，且不能中途短路（不像 `any`/`all`）。

## 注意事项

- 求和/求最大/拼接都有内置函数（`sum`/`max`/`join`），优先用它们，可读性更好。
- 空序列不给初始值会报错，加上 `initial` 更稳。
- `reduce` 不能提前退出，遇到“找到就停”的需求用循环。

## 使用场景

- 累积乘积
- 自定义归约规则
- 把多个列表合成一个
