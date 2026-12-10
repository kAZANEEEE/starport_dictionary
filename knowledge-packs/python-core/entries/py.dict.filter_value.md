---
id: py.dict.filter_value
title: "按值筛选字典"
description: "按值的条件筛选字典，返回新字典。"
language: python
category_id: programming.builtins
module: "builtins"
origin: builtin
qualname: "{k: v for k, v in d.items() if cond}"
signature: "{k: v for k, v in d.items() if v > 10}"
args:
  - name: "d"
    required: true
    accepts: "原字典"
    nesting: "可以"
  - name: "条件"
    required: true
    accepts: "对值的判断表达式"
    nesting: "可以"
returns: "dict：只包含满足条件的键值对"

object:
  id: dict.value
  name: "字典值"
  aliases: [字典, 映射, 键值对, dict]

action:
  id: filter.select
  name: "筛选"
  aliases: [筛选, 过滤, 只保留, filter]

targets: ["按值筛选", "过滤字典", "高于阈值", "只保留", "filter dict"]
utterances:
  direct:
    - "按值筛选字典"
    - "只保留值大于某数的项"
  questions:
    - "Python 怎么过滤字典的项"
    - "怎么按值筛选 dict"
  colloquial:
    - "把分数低的那几条去掉"
    - "只留大的"
  goal_based:
    - "筛出高频词"
    - "只保留活跃用户"
  technical:
    - "dict comprehension filter"
    - "filter dict by value"
  short_queries:
    - "筛选字典"
    - "按值过滤"
    - "dict filter"

related_ids:
  - py.dict.get
  - py.list.filter

status: tested
tested_versions: ["3.10", "3.11", "3.12", "3.13", "3.14"]
min_version: "3.10"
version_note: "3.10–3.14 实测；写法本身在 3.9 也成立（pairwise 需要 3.10+）"
sources:
  - "Python 官方文档"
  - "PEP 官方说明"
---

# 按值筛选字典

## 功能描述

按值的条件筛选字典，返回新字典。

## 推荐代码

```python
d = {"a": 5, "b": 15, "c": 25}

big = {k: v for k, v in d.items() if v > 10}
print(big)                       # {'b': 15, 'c': 25}

# 按键筛（改成判断 k 即可）
short_keys = {k: v for k, v in d.items() if len(k) == 1}
print(short_keys)

# 想要原地删除
for k in [k for k, v in d.items() if v <= 10]:
    del d[k]
print(d)                          # {'b': 15, 'c': 25}
```

## 语句解释

### {k: v for k, v in d.items() if ...}

字典推导式：`if` 里可以对键或值做任意判断，条件为真的键值对进新字典。

### for k in [k for k, v in ...]

原地删除必须先把要删的键收集成列表，否则边遍历边改字典会抛 `RuntimeError: dictionary changed size during iteration`。

### del d[k]

按键删除；键不存在会 `KeyError`，不确定时用 `d.pop(k, None)`。

## 原理解释

推导式遍历 `items()` 的副本视图，把满足条件的键值对写进新字典——原字典不变。
字典在迭代期间**不允许改变大小**，所以原地删除要先复制出键列表。
这就是“筛选用推导式、删除要先取键”这两条规则的技术原因，不是风格偏好。

## 注意事项

- 推导式返回新对象，原字典不动；想原地改要显式赋值或删除。
- 条件里同时用键和值时注意变量顺序（`k, v` 与 `items()` 一致）。
- 筛完要保持原顺序：3.7+ 字典保留插入顺序，推导式也保留。

## 使用场景

- 筛出高于阈值的统计项
- 只保留活跃用户
- 过滤低频词汇
