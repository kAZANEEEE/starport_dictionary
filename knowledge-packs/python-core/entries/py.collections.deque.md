---
id: py.collections.deque
title: "用 deque 做队列或栈"
description: "双端队列：两端插入/删除都是常数时间，适合队列、栈和「只留最近 N 条」的场景。"
language: python
category_id: programming.collections
module: "collections"
origin: stdlib
import: "from collections import deque"
qualname: "collections.deque"
signature: "deque(); d.append(x); d.popleft()"
args:
  - name: "maxlen"
    required: false
    accepts: "最大长度，超过时自动挤掉另一端"
    nesting: "可以"
returns: "deque：两端都能 O(1) 增删的序列"

object:
  id: list.element
  name: "列表元素"
  aliases: [列表, 数组, 列表元素, list, 元素]

action:
  id: modify.change
  name: "修改"
  aliases: [修改, 过滤掉, 去掉, 改成, modify]

targets: ["队列", "双端队列", "先进先出", "栈", "deque"]
utterances:
  direct:
    - "用 deque 做队列"
    - "需要一个两端都能快速增删的列表"
  questions:
    - "Python 队列怎么实现"
    - "deque 和 list 区别"
  colloquial:
    - "先进先出的那一串"
    - "从两头进出的容器"
  goal_based:
    - "任务队列"
    - "保留最近 N 条记录"
  technical:
    - "collections.deque"
    - "popleft"
    - "maxlen"
  short_queries:
    - "队列"
    - "deque"
    - "双端队列"

related_ids:
  - py.list.insert
  - py.list.remove

status: tested
tested_versions: ["3.10", "3.11", "3.12", "3.13", "3.14"]
min_version: "3.10"
version_note: "3.10–3.14 实测；写法本身在 3.9 也成立（pairwise 需要 3.10+）"
sources:
  - "Python 官方文档"
  - "PEP 官方说明"
---

# 用 deque 做队列或栈

## 功能描述

双端队列：两端插入/删除都是常数时间，适合队列、栈和「只留最近 N 条」的场景。

## 推荐代码

```python
from collections import deque

q = deque()
q.append("a")          # 右端入队
q.append("b")
print(q.popleft())     # a（左端出队，FIFO）
print(q)

# 当栈用
stack = deque()
stack.append(1)
stack.append(2)
print(stack.pop())     # 2（右端出，LIFO）

# 只保留最近 3 条
recent = deque(maxlen=3)
for i in range(5):
    recent.append(i)
print(recent)          # deque([2, 3, 4], maxlen=3)
```

## 语句解释

### deque()

建一个空的双端队列。和 `list` 的区别：两端操作是 O(1)。

### append / appendleft

右端/左端插入，都是 O(1)。`list.insert(0, x)` 是 O(n)，这是关键差异。

### popleft / pop

左端出队 / 右端出栈。队列用 `append` + `popleft`，栈用 `append` + `pop`。

### deque(maxlen=3)

定长：满了以后从另一端自动挤掉最旧的，不用手动删——做“最近 N 条”最省事。

## 原理解释

`deque` 内部是分块的双向链表（块内是数组），所以两端插入删除不需要搬运整个序列。
`list` 是连续数组，在头部插入要把后面所有元素后移一位，所以是 O(n)。
`maxlen` 满了时 `append` 会自动 `popleft`，这是它内建的行为，不需要额外判断。

## 注意事项

- 按索引随机访问 `deque[i]` 是 O(n)，需要频繁按下标取值还是用 `list`。
- `deque` 支持 `len`/迭代/`maxlen`，但不支持切片。
- 多线程生产者-消费者用 `queue.Queue`，它有锁；`deque` 本身不是线程安全的。

## 使用场景

- 广度优先搜索的队列
- 保留最近 N 条日志
- 撤销栈
