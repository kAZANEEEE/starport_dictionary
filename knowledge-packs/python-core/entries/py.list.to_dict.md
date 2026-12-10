---
id: py.list.to_dict
title: "两个列表合成字典"
description: "把两个等长列表按位置配对成一个字典。"
language: python
category_id: programming.builtins
module: "builtins"
origin: builtin
qualname: "dict(zip(keys, values))"
signature: "dict(zip(keys, values))"
args:
  - name: "keys"
    required: true
    accepts: "键列表"
    nesting: "可以"
  - name: "values"
    required: true
    accepts: "值列表"
    nesting: "可以"
returns: "dict：键值一一对应；长度按短的算"

object:
  id: list.element
  name: "列表元素"
  aliases: [列表, 数组, 列表元素, list, 元素]

action:
  id: convert.transform
  name: "转换"
  aliases: [转换, 变成, 转成, convert]

targets: ["两个列表", "合成字典", "键值配对", "zip", "拼成表"]
utterances:
  direct:
    - "两个列表合成字典"
    - "键列表和值列表配对"
  questions:
    - "Python 怎么把两个列表合并成字典"
    - "怎么按顺序配对成 dict"
  colloquial:
    - "一个列表当键一个当值"
    - "拼成一张表"
  goal_based:
    - "把表头和一行数据组成记录"
    - "构建映射表"
  technical:
    - "dict zip"
    - "keys values pair"
  short_queries:
    - "合并字典"
    - "zip dict"
    - "配对"

related_ids:
  - py.list.zip
  - py.dict.fromkeys

status: tested
tested_versions: ["3.10", "3.11", "3.12", "3.13", "3.14"]
min_version: "3.10"
version_note: "3.10–3.14 实测；写法本身在 3.9 也成立（pairwise 需要 3.10+）"
sources:
  - "Python 官方文档"
  - "PEP 官方说明"
---

# 两个列表合成字典

## 功能描述

把两个等长列表按位置配对成一个字典。

## 推荐代码

```python
keys = ["a", "b", "c"]
values = [1, 2, 3]
d = dict(zip(keys, values))
print(d)                       # {'a': 1, 'b': 2, 'c': 3}

# 长度不一致时按短的截断
print(dict(zip(["a", "b"], [1, 2, 3])))   # {'a': 1, 'b': 2}

# 校验长度，避免静默丢数据
if len(keys) != len(values):
    print("长度不一致！")
```

## 语句解释

### zip(keys, values)

按位置配对成 `(键, 值)` 元组，长度按较短的截断，不报错。

### dict(...)

吃一个「可迭代的二元组」，把它变成字典。键重复时后面的覆盖前面。

### len 校验

因为 `zip` 会静默截断，真实数据要自己先比长度。

## 原理解释

`zip` 逐个取两个序列的下一个元素，凑成对；任一序列耗尽就停。
`dict` 构造器逐个消费这些二元组，写进哈希表；同一个键第二次出现时覆盖旧值。
所以“长度不一致”不会报错，只会丢数据——这是这类代码最常见的隐患。

## 注意事项

- 键必须可哈希（`list`/`dict` 不能当键）。
- 两个列表长度不同要显式检查，别指望报错提醒。
- 要“值默认相同”用 `dict.fromkeys(keys, 0)`，不要拿它配 zip。

## 使用场景

- 表头 + 一行数据 → 记录
- 构建 id → 名称 映射
- 把两列数据合成映射
