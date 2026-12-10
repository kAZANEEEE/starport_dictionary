---
id: py.itertools.combinations
title: "从序列里取所有组合"
description: "枚举从序列中取 r 个元素的所有组合，不考虑顺序。"
language: python
category_id: programming.itertools
module: "itertools"
origin: stdlib
import: "from itertools import combinations"
qualname: "itertools.combinations"
signature: "combinations(items, r)"
args:
  - name: "items"
    required: true
    accepts: "原序列"
    nesting: "可以"
  - name: "r"
    required: true
    accepts: "每组几个"
    nesting: "可以"
returns: "迭代器：所有长度为 r 的组合（顺序无关、不重复）"

object:
  id: list.element
  name: "列表元素"
  aliases: [列表, 数组, 列表元素, list, 元素]

action:
  id: filter.select
  name: "筛选"
  aliases: [筛选, 过滤, 只保留, filter]

targets: ["组合", "穷举", "两两配对", "排列组合", "combination"]
utterances:
  direct:
    - "求所有组合"
    - "从列表里取 r 个的组合"
  questions:
    - "Python 怎么算组合数"
    - "怎么枚举所有组合"
  colloquial:
    - "两两配一遍"
    - "挑几个的所有搭配"
  goal_based:
    - "找出所有配对"
    - "穷举可能的分组"
  technical:
    - "itertools.combinations"
    - "C(n,r)"
  short_queries:
    - "组合"
    - "combinations"
    - "穷举"

related_ids:
  - py.itertools.product
  - py.list.filter

status: tested
tested_versions: ["3.10", "3.11", "3.12", "3.13", "3.14"]
min_version: "3.10"
version_note: "3.10–3.14 实测；写法本身在 3.9 也成立（pairwise 需要 3.10+）"
sources:
  - "Python 官方文档"
  - "PEP 官方说明"
---

# 从序列里取所有组合

## 功能描述

枚举从序列中取 r 个元素的所有组合，不考虑顺序。

## 推荐代码

```python
from itertools import combinations

items = ["a", "b", "c", "d"]
print(list(combinations(items, 2)))
# [('a','b'), ('a','c'), ('a','d'), ('b','c'), ('b','d'), ('c','d')]

print(len(list(combinations(items, 2))))     # 6 = C(4,2)

# 实际用途：找出所有两数之和等于目标值的组合
nums = [1, 2, 3, 4, 5]
pairs = [(a, b) for a, b in combinations(nums, 2) if a + b == 6]
print(pairs)                                  # [(1, 5), (2, 4)]
```

## 语句解释

### combinations(items, r)

返回迭代器，每次产出一个长度为 r 的元组；元素的相对顺序保持原序列顺序。

### list(...)

组合数量是组合数 C(n, r)，n 大时结果很快爆炸，别直接转 list。

### r 大于 n

返回空迭代器，不报错。

## 原理解释

`combinations` 按下标递增的方式取：先固定第一个，再从它后面取剩下 r-1 个。
所以它天然不产生重复排列（`('a','b')` 和 `('b','a')` 只出现一次），这是它和 `permutations` 的区别。
它是惰性的：只在 `next()` 时计算下一组，内存只存当前这组。

## 注意事项

- 要顺序也参与（排列）用 `permutations`。
- 要允许元素重复用 `combinations_with_replacement`。
- 结果数量是 C(n,r)，n=30、r=5 就已经 14 万组，先估算再决定是否遍历。

## 使用场景

- 穷举两两配对
- 寻找满足条件的组合
- 生成所有可能的分组
