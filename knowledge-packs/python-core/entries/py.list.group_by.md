---
id: py.list.group_by
title: "按某个字段分组"
description: "把序列按某个键分成若干组，得到「键 → 元素列表」的字典。"
language: python
category_id: programming.itertools
module: "itertools"
origin: stdlib
import: "from itertools import groupby"
qualname: "groupby(sorted(items, key=...), key=...)"
signature: "{k: list(g) for k, g in groupby(sorted(items, key=f), key=f)}"
args:
  - name: "items"
    required: true
    accepts: "要分组的可迭代对象"
    nesting: "可以"
  - name: "key"
    required: true
    accepts: "分组依据（函数）"
    nesting: "可以"
returns: "dict：分组键 → 该组元素列表"

object:
  id: list.element
  name: "列表元素"
  aliases: [列表, 数组, 列表元素, list, 元素]

action:
  id: filter.select
  name: "筛选"
  aliases: [筛选, 过滤, 只保留, filter]

targets: ["分组", "按类别", "归类", "groupby", "每组"]
utterances:
  direct:
    - "按字段分组"
    - "把列表按某个值归类"
  questions:
    - "Python 怎么按字段分组"
    - "怎么把数据分组统计"
  colloquial:
    - "同类放一堆"
    - "按类别拆开"
  goal_based:
    - "按班级统计人数"
    - "按状态分类展示"
  technical:
    - "groupby dict"
    - "group by key"
  short_queries:
    - "分组"
    - "groupby"
    - "归类"

related_ids:
  - py.dict.iterate
  - py.collections.defaultdict

status: tested
tested_versions: ["3.10", "3.11", "3.12", "3.13", "3.14"]
min_version: "3.10"
version_note: "3.10–3.14 实测；写法本身在 3.9 也成立（pairwise 需要 3.10+）"
sources:
  - "Python 官方文档"
  - "PEP 官方说明"
---

# 按某个字段分组

## 功能描述

把序列按某个键分成若干组，得到「键 → 元素列表」的字典。

## 推荐代码

```python
from itertools import groupby

items = [("A", 1), ("B", 2), ("A", 3), ("B", 4)]

# 关键：groupby 只合并「相邻」的相同键，所以必须先按同一个 key 排序
items.sort(key=lambda x: x[0])
grouped = {k: [v for _, v in g] for k, g in groupby(items, key=lambda x: x[0])}
print(grouped)          # {'A': [1, 3], 'B': [2, 4]}

# 不想排序时用 defaultdict，更直观也更常用
from collections import defaultdict
d = defaultdict(list)
for k, v in [("A", 1), ("B", 2), ("A", 3)]:
    d[k].append(v)
print(dict(d))          # {'A': [1, 3], 'B': [2]}
```

## 语句解释

### groupby(items, key=f)

按 `key` 把**相邻**同键的元素合成一组，返回 `(键, 迭代器)`。它不排序，也不回头合并。

### 先 sort(key=f)

必须先用同一个 key 排序，否则同键元素不连续，会分成多组——这是 `groupby` 最容易踩的坑。

### defaultdict(list)

另一种写法：遍历时直接往 `d[键]` 追加，不需要预排序，也不需要排序成本。

## 原理解释

`groupby` 单趟扫描：当前元素的键和上一组相同就并进当前组，不同就开新组。
它不在内存里保存「键 → 组」的映射，组是以迭代器形式给出的，所以要立刻消费（列表推导里取值）。
因此它的正确性依赖“同键相邻”，而排序是保证相邻的手段——这就是先排序的原因。

## 注意事项

- 忘记排序会导致同一键出现多组结果，且不报错。
- 组迭代器在进入下一组后失效，必须当场取完（`list(g)`）。
- 数据量大、只关心汇总时用 `defaultdict`/`Counter` 更省。

## 使用场景

- 按状态归类订单
- 按班级统计人数
- 日志按级别分组输出
