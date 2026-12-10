---
id: py.string.char_count
title: "统计每个字符出现的次数"
description: "用一个按键计数的容器，统计字符串里每个字符出现的次数。"
language: python
category_id: programming.collections
module: "collections"
origin: stdlib
import: "from collections import Counter"
qualname: "Counter(text)"
signature: "Counter(text)"
args:
  - name: "text"
    required: true
    accepts: "要统计的字符串"
    nesting: "可以"
returns: "Counter：字符 → 次数 的映射（也是 dict 的子类）"

object:
  id: string.text
  name: "字符串文本"
  aliases: [字符串, 文本, string, str]

action:
  id: traverse.walk
  name: "遍历"
  aliases: [遍历, 循环, 逐个, iterate]

targets: ["字符统计", "字符频率", "出现几次", "哪个字符最多", "frequency"]
utterances:
  direct:
    - "统计每个字符出现次数"
    - "字符频率统计"
  questions:
    - "怎么统计字符串里每个字符有几个"
    - "Python 怎么数字符"
  colloquial:
    - "数一数每个字出现几回"
    - "看看哪个字符最多"
  goal_based:
    - "统计密码字符分布"
    - "分析文本构成"
  technical:
    - "Counter"
    - "char frequency"
  short_queries:
    - "字符统计"
    - "频率"
    - "counter"

related_ids:
  - py.string.count_words
  - py.collections.counter

status: tested
tested_versions: ["3.10", "3.11", "3.12", "3.13", "3.14"]
min_version: "3.10"
version_note: "3.10–3.14 实测；写法本身在 3.9 也成立（pairwise 需要 3.10+）"
sources:
  - "Python 官方文档"
  - "PEP 官方说明"
---

# 统计每个字符出现的次数

## 功能描述

用一个按键计数的容器，统计字符串里每个字符出现的次数。

## 推荐代码

```python
from collections import Counter

text = "hello"
counts = Counter(text)
print(counts)                      # Counter({'l': 2, 'h': 1, 'e': 1, 'o': 1})
print(counts.most_common(2))       # [('l', 2), ('h', 1)]

# 只统计字母，忽略空格和标点
line = "a b, a!"
letters = Counter(ch for ch in line if ch.isalpha())
print(letters)                     # Counter({'a': 2, 'b': 1})
```

## 语句解释

### Counter(text)

传一个可迭代对象（这里是字符串），它逐个元素计数，元素做键、次数做值。

### .most_common(n)

按次数从多到少取前 n 个，返回 `[(元素, 次数)]` 列表。不传 n 就返回全部。

### Counter(生成器)

可以用带条件的生成器表达式只统计想统计的字符，避免先清洗出一个新字符串。

## 原理解释

`Counter` 内部就是一个 `dict`，每次遇到元素就 `get(元素, 0) + 1`。
所以计数结果是无序的（Python 3.7+ 保留插入顺序），要排序得调 `most_common` 或自己 `sorted`。
它对“不可哈希”的元素会报错（比如列表），因为要当字典的键。

## 注意事项

- 统计**单词**用 `Counter(text.split())`，两者不要混。
- `Counter` 相减会丢掉非正数的键，做差值分析时要留意。
- 大小写敏感：`'A'` 和 `'a'` 是两个键，需要的话先 `.lower()`。

## 使用场景

- 分析文本字符分布
- 统计词频
- 检查输入里是否某种字符过多
