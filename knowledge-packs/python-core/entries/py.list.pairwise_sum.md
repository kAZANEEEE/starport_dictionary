---
id: py.list.pairwise_sum
title: "相邻元素两两求和"
description: "把序列里相邻的两个元素配成对，逐个求和。"
language: python
category_id: programming.itertools
module: "itertools"
origin: stdlib
import: "import itertools"
qualname: "itertools.pairwise"
signature: "[a + b for a, b in itertools.pairwise(nums)]"
args:
  - name: "nums"
    required: true
    accepts: "数值序列"
    nesting: "可以"
returns: "list：长度比原序列少 1 的相邻和"

object:
  id: list.element
  name: "列表元素"
  aliases: [列表, 数组, 列表元素, list, 元素]

action:
  id: traverse.walk
  name: "遍历"
  aliases: [遍历, 循环, 逐个, iterate]

targets: ["相邻", "两两", "相邻之和", "滑动", "pairwise"]
utterances:
  direct:
    - "相邻元素两两相加"
    - "求相邻两数之和"
  questions:
    - "Python 怎么算相邻元素的和"
    - "怎么把列表两两配对相加"
  colloquial:
    - "前一个加后一个"
    - "挨着的两个加起来"
  goal_based:
    - "算每日增量"
    - "求相邻差值"
  technical:
    - "pairwise"
    - "window sum"
  short_queries:
    - "相邻求和"
    - "pairwise"
    - "两两"

related_ids:
  - py.list.zip
  - py.itertools.chain

status: tested
tested_versions: ["3.10", "3.11", "3.12", "3.13", "3.14"]
min_version: "3.10"
version_note: "3.10–3.14 实测；写法本身在 3.9 也成立（pairwise 需要 3.10+）"
sources:
  - "Python 官方文档"
  - "PEP 官方说明"
---

# 相邻元素两两求和

## 功能描述

把序列里相邻的两个元素配成对，逐个求和。

## 推荐代码

```python
import itertools

nums = [1, 2, 3, 4]
print([a + b for a, b in itertools.pairwise(nums)])    # [3, 5, 7]

# 相邻差值（同样的配对方式）
print([b - a for a, b in itertools.pairwise(nums)])    # [1, 1, 1]

# 3.10 之前没有 pairwise，用 zip 模拟
print([a + b for a, b in zip(nums, nums[1:])])          # [3, 5, 7]
```

## 语句解释

### itertools.pairwise(nums)

3.10 新增：产出 `(nums[0], nums[1])`, `(nums[1], nums[2])`… 最后一个元素只作为后一项出现一次。

### for a, b in ...

直接解包每一对，不用下标。

### zip(nums, nums[1:])

老写法：两个序列错一位对齐。注意 `nums[1:]` 会复制一份列表。

## 原理解释

`pairwise` 内部保存上一个元素，每次 `next()` 取出下一个，产出 `(上一个, 当前)`。
因此它是惰性的、只需要常数额外内存，也不会复制原序列。
长度为 n 的序列产出 n-1 对——这解释了结果比原列表短一个。

## 注意事项

- 空列表或单元素序列得到空结果，不会报错。
- 要“首尾相接”的配对（环形）得自己处理末项。
- 需要同时拿到下标就用 `enumerate`，`pairwise` 不提供下标。

## 使用场景

- 计算日环比增量
- 求相邻差值
- 滑动窗口前的准备
