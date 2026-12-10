---
id: py.dict.invert
title: "把字典的键和值对调"
description: "把字典的键和值互换，得到反向的查找表。"
language: python
category_id: programming.builtins
module: "builtins"
origin: builtin
qualname: "{v: k for k, v in d.items()}"
signature: "{v: k for k, v in d.items()}"
args:
  - name: "d"
    required: true
    accepts: "原字典"
    nesting: "可以"
returns: "dict：值变键、键变值"

object:
  id: dict.value
  name: "字典值"
  aliases: [字典, 映射, 键值对, dict]

action:
  id: convert.transform
  name: "转换"
  aliases: [转换, 变成, 转成, convert]

targets: ["键值对调", "反转字典", "反查", "invert", "值变键"]
utterances:
  direct:
    - "键值对调"
    - "字典反转"
  questions:
    - "Python 怎么把字典的键和值互换"
    - "怎么按值查键"
  colloquial:
    - "反着查"
    - "拿值找键"
  goal_based:
    - "用编号查名字"
    - "反向映射表"
  technical:
    - "invert dict"
    - "swap keys values"
  short_queries:
    - "对调"
    - "反转"
    - "invert"

related_ids:
  - py.dict.keys_values
  - py.dict.fromkeys

status: tested
tested_versions: ["3.10", "3.11", "3.12", "3.13", "3.14"]
min_version: "3.10"
version_note: "3.10–3.14 实测；写法本身在 3.9 也成立（pairwise 需要 3.10+）"
sources:
  - "Python 官方文档"
  - "PEP 官方说明"
---

# 把字典的键和值对调

## 功能描述

把字典的键和值互换，得到反向的查找表。

## 推荐代码

```python
d = {"a": 1, "b": 2, "c": 1}
inv = {v: k for k, v in d.items()}
print(inv)                 # {1: 'c', 2: 'b'} —— 值 1 有两个键，后者覆盖

# 值不唯一时保留全部
from collections import defaultdict
multi = defaultdict(list)
for k, v in d.items():
    multi[v].append(k)
print(dict(multi))         # {1: ['a', 'c'], 2: ['b']}
```

## 语句解释

### .items()

同时取出键和值，产出 `(k, v)` 元组，是遍历字典的标准方式。

### {v: k for ...}

字典推导式：把元组反过来当新键值。值重复时后面的覆盖前面的，且不报错。

### defaultdict(list)

值不唯一时，用「值 → 键列表」的映射，避免覆盖丢数据。

## 原理解释

字典推导式逐个消费 `items()`，用旧值当新键写进新字典。
因为字典键唯一，旧值重复时后写的覆盖先写的——这属于**静默数据丢失**。
所以对调前必须先确认值是否唯一：`len(set(d.values())) == len(d)`。

## 注意事项

- 值不可哈希（列表、字典）时无法当新键，会抛 `TypeError`。
- 值重复会丢数据，要用「值 → 列表」的写法。
- 要在不复制的情况下反查，用 `next(k for k, v in d.items() if v == target)`。

## 使用场景

- 按 id 反查名称
- 构建反向映射表
- 状态码 → 状态名 互换
