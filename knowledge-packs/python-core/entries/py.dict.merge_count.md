---
id: py.dict.merge_count
title: "合并两个计数字典"
description: "把两个「元素 → 次数」的字典按元素相加，得到合并后的计数。"
language: python
category_id: programming.collections
module: "collections"
origin: stdlib
import: "from collections import Counter"
qualname: "Counter + Counter"
signature: "Counter(a) + Counter(b)"
args:
  - name: "a"
    required: true
    accepts: "第一个计数字典"
    nesting: "可以"
  - name: "b"
    required: true
    accepts: "第二个计数字典"
    nesting: "可以"
returns: "Counter：同名键的次数相加"

object:
  id: dict.value
  name: "字典值"
  aliases: [字典, 映射, 键值对, dict]

action:
  id: modify.change
  name: "修改"
  aliases: [修改, 过滤掉, 去掉, 改成, modify]

targets: ["合并计数", "次数相加", "累加统计", "counter", "合并字典"]
utterances:
  direct:
    - "合并两个计数字典"
    - "把两份统计加起来"
  questions:
    - "Python 怎么合并两个 Counter"
    - "两个计数字典怎么相加"
  colloquial:
    - "两份计数合一起"
    - "把次数累加"
  goal_based:
    - "合并两个批次的统计"
    - "按天累加访问量"
  technical:
    - "Counter add"
    - "counter merge"
  short_queries:
    - "合并计数"
    - "累加"
    - "counter"

related_ids:
  - py.collections.counter
  - py.dict.merge

status: tested
tested_versions: ["3.10", "3.11", "3.12", "3.13", "3.14"]
min_version: "3.10"
version_note: "3.10–3.14 实测；写法本身在 3.9 也成立（pairwise 需要 3.10+）"
sources:
  - "Python 官方文档"
  - "PEP 官方说明"
---

# 合并两个计数字典

## 功能描述

把两个「元素 → 次数」的字典按元素相加，得到合并后的计数。

## 推荐代码

```python
from collections import Counter

a = Counter({"x": 2, "y": 1})
b = Counter({"x": 3, "z": 4})

print(a + b)          # Counter({'x': 5, 'z': 4, 'y': 1})  次数相加
print(a - b)          # Counter({'y': 1})                 相减，非正数被丢弃
print(a | b)          # Counter({'x': 3, 'z': 4, 'y': 1})  取每项较大值
print(a & b)          # Counter({'x': 2})                 取每项较小值

# 普通字典要自己累加
d1, d2 = {"x": 2}, {"x": 3}
merged = {k: d1.get(k, 0) + d2.get(k, 0) for k in set(d1) | set(d2)}
print(merged)         # {'x': 5}
```

## 语句解释

### a + b

`Counter` 重载了 `+`：同名键的次数相加，只有一边有的键原样保留。

### a - b

相减时结果只保留正数，0 和负数的键会被丢掉——做“差额”要留意。

### a | b / a & b

并/交语义是按值取 max/min，不是集合意义上的并交。

## 原理解释

`Counter` 是 `dict` 子类，`+` 的实现是：遍历两个字典的键，对每个键把次数相加，然后只保留计数 > 0 的项。
因此“合并”的语义是**累加次数**，不是覆盖；重复键不会被丢掉。
普通 `dict` 的 `update` 是覆盖语义，两者不同：`d1.update(d2)` 会让 d2 的值盖掉 d1 的。

## 注意事项

- 普通字典合并要用 `|`（3.9+）或 `{**a, **b}`，那是**覆盖**不是累加。
- `a - b` 会丢掉非正数，需要负数差值就手动算。
- `Counter` 可以 `most_common()` 直接出排行，省一次排序。

## 使用场景

- 合并两批统计数据
- 按天累加访问量
- 对比两个版本的差异
