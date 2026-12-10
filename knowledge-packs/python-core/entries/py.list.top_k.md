---
id: py.list.top_k
title: "取最大的前几个元素"
description: "从一个序列里取出最大的 k 个元素，按从大到小排列。"
language: python
category_id: programming.builtins
module: "builtins"
origin: builtin
import: "import heapq"
qualname: "heapq.nlargest / sorted"
signature: "heapq.nlargest(k, nums)"
args:
  - name: "k"
    required: true
    accepts: "要取几个"
    nesting: "可以"
  - name: "nums"
    required: true
    accepts: "可迭代的数值序列"
    nesting: "可以"
returns: "list：按从大到小排列的前 k 个元素"

object:
  id: list.element
  name: "列表元素"
  aliases: [列表, 数组, 列表元素, list, 元素]

action:
  id: sort.order
  name: "排序"
  aliases: [排序, 取前几名, 排一下, sort]

targets: ["前几名", "最大的几个", "top", "排行榜", "取前10"]
utterances:
  direct:
    - "取前三个最大的"
    - "找出最大的前 N 个"
  questions:
    - "Python 怎么取前几名"
    - "怎么找最大的 k 个元素"
  colloquial:
    - "把最大的几个挑出来"
    - "排完只要头几名"
  goal_based:
    - "取排行榜前 10"
    - "找涨幅最高的几只"
  technical:
    - "nlargest"
    - "top k"
    - "heapq"
  short_queries:
    - "前几名"
    - "topk"
    - "最大几个"

related_ids:
  - py.list.sort
  - py.list.max_index

status: tested
tested_versions: ["3.10", "3.11", "3.12", "3.13", "3.14"]
min_version: "3.10"
version_note: "3.10–3.14 实测；写法本身在 3.9 也成立（pairwise 需要 3.10+）"
sources:
  - "Python 官方文档"
  - "PEP 官方说明"
---

# 取最大的前几个元素

## 功能描述

从一个序列里取出最大的 k 个元素，按从大到小排列。

## 推荐代码

```python
import heapq

nums = [3, 1, 4, 1, 5, 9, 2, 6]
print(heapq.nlargest(3, nums))     # [9, 6, 5]
print(heapq.nsmallest(3, nums))    # [1, 1, 2]

# 按对象某个字段取前 k
people = [{"name": "tom", "score": 90}, {"name": "amy", "score": 95}]
top = heapq.nlargest(1, people, key=lambda p: p["score"])
print(top)                          # [{'name': 'amy', 'score': 95}]

# 对比：全排序再切片
print(sorted(nums, reverse=True)[:3])
```

## 语句解释

### heapq.nlargest(k, nums)

内部维护一个大小为 k 的小顶堆，只保留当前最大的 k 个，时间 O(n log k)。

### key=lambda p: p['score']

指定按哪个字段比较，和 `sorted` 的 key 用法一致。

### sorted(...)[:3]

全排序再切片：写法短，但时间 O(n log n)；k 很小时比 `nlargest` 慢。

## 原理解释

`nlargest` 遍历一遍序列，堆里只放 k 个元素：新元素比堆顶大就替换堆顶并重新调整。
所以它不需要把整个序列排好，k 远小于 n 时省时间也省内存。
k 接近 n 时，全排序反而更快——这是选择依据，不是习惯问题。

## 注意事项

- 结果是从大到小；要从小到大用 `nsmallest` 或自己反转。
- 元素必须是可比较的；遇到 `None` 混在数字里会抛 `TypeError`。
- 要取“第 k 大”的单个值（不需要列表）用 `nlargest(k, nums)[-1]` 或 `sorted(...)[k-1]`。

## 使用场景

- 排行榜取前 10
- 找最大的几个文件
- 按分数取前几名
