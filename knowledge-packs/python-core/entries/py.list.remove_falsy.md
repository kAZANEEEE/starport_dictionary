---
id: py.list.remove_falsy
title: "去掉列表里的空值"
description: "删掉列表里所有“假值”（`None`、`0`、`''`、`[]`、`False`）只留真值。"
language: python
category_id: programming.builtins
module: "builtins"
origin: builtin
qualname: "filter(None, items)"
signature: "[x for x in items if x]"
args:
  - name: "items"
    required: true
    accepts: "原列表"
    nesting: "可以"
returns: "list：只保留“真值”元素的新列表"

object:
  id: list.element
  name: "列表元素"
  aliases: [列表, 数组, 列表元素, list, 元素]

action:
  id: filter.select
  name: "筛选"
  aliases: [筛选, 过滤, 只保留, filter]

targets: ["去空值", "空字符串", "None", "过滤空", "falsy"]
utterances:
  direct:
    - "去掉列表里的空值"
    - "剔除 None 和空字符串"
  questions:
    - "Python 怎么去掉 None 和空字符串"
    - "怎么过滤掉空元素"
  colloquial:
    - "把空的扔掉"
    - "去掉没用的空档"
  goal_based:
    - "清洗爬到的数据"
    - "去掉解析失败的行"
  technical:
    - "filter(None)"
    - "falsy removal"
  short_queries:
    - "去空值"
    - "过滤空"
    - "falsy"

related_ids:
  - py.list.filter
  - py.list.dedupe

status: tested
tested_versions: ["3.10", "3.11", "3.12", "3.13", "3.14"]
min_version: "3.10"
version_note: "3.10–3.14 实测；写法本身在 3.9 也成立（pairwise 需要 3.10+）"
sources:
  - "Python 官方文档"
  - "PEP 官方说明"
---

# 去掉列表里的空值

## 功能描述

删掉列表里所有“假值”（`None`、`0`、`''`、`[]`、`False`）只留真值。

## 推荐代码

```python
raw = [1, 0, "a", "", None, [], "b", False]
clean = [x for x in raw if x]
print(clean)                  # [1, 'a', 'b']

# 只想去掉 None / 空串，但保留 0 和 False
keep_zero = [x for x in raw if x is not None and x != ""]
print(keep_zero)              # [1, 0, 'a', 'b', False]

# filter(None, ...) 等价于按真值过滤
print(list(filter(None, raw)))
```

## 语句解释

### if x

按**真值**判断：`None`、`0`、`''`、`[]`、`{}`、`False` 都是假值，全被剔除。

### x is not None and x != ''

精确控制：只排掉这两种，保留 `0`/`False`。业务要保留 0 时必须这么写。

### filter(None, raw)

`filter` 第一个参数给 `None` 表示“按真值过滤”，效果同列表推导里的 `if x`。

## 原理解释

Python 的布尔判断会调用 `bool(x)`：数字 0、空容器、`None` 都返回 `False`。
所以 `if x` 实际上在问“这个值是否非空/非零”，不是“是否为 None”。
这个区别决定数据清洗的结果——把 `0` 当缺失值删掉，是统计失真的常见原因。

## 注意事项

- 它会把合法的 `0` 和 `False` 一起删掉，做数值统计时是 bug。
- 嵌套列表里的空串不受影响，需要递归处理。
- `filter` 返回迭代器，要列表得 `list(...)`。

## 使用场景

- 清洗爬虫抓到的空字段
- 去掉解析失败的空行
- 过滤空字符串
