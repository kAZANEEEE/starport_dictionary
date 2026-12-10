---
id: py.exceptions.retry
title: "失败后重试若干次"
description: "把一次可能失败的操作包在循环里，失败就等一会再试，超过次数就放弃。"
language: python
category_id: programming.builtins
module: "builtins"
origin: builtin
import: "import time"
qualname: "for + try/except"
signature: "for i in range(n): try: ... except: sleep; continue"
args:
  - name: "n"
    required: true
    accepts: "最大尝试次数"
    nesting: "可以"
  - name: "delay"
    required: false
    accepts: "每次重试前等待秒数"
    nesting: "可以"
returns: "成功时返回结果；全部失败则抛出最后一次异常"

object:
  id: error.condition
  name: "异常/错误"
  aliases: [异常, 报错, 错误, exception]

action:
  id: run.execute
  name: "执行"
  aliases: [执行, 运行, 调用, run]

targets: ["重试", "失败再试", "retry", "重试次数", "网络重试"]
utterances:
  direct:
    - "失败重试三次"
    - "抛异常就再试一次"
  questions:
    - "Python 怎么实现重试"
    - "怎么让失败的操作重试"
  colloquial:
    - "不行就再试两回"
    - "错了等会儿再来"
  goal_based:
    - "网络请求失败要重试"
    - "读文件偶发失败要重试"
  technical:
    - "retry loop"
    - "try except retry"
  short_queries:
    - "重试"
    - "retry"
    - "再试一次"

related_ids:
  - py.exceptions.try
  - py.http.timeout_retry

status: tested
tested_versions: ["3.10", "3.11", "3.12", "3.13", "3.14"]
min_version: "3.10"
version_note: "3.10–3.14 实测；写法本身在 3.9 也成立（pairwise 需要 3.10+）"
sources:
  - "Python 官方文档"
  - "PEP 官方说明"
---

# 失败后重试若干次

## 功能描述

把一次可能失败的操作包在循环里，失败就等一会再试，超过次数就放弃。

## 推荐代码

```python
import time

def flaky():
    """模拟：第 3 次调用才成功。"""
    flaky.calls += 1
    if flaky.calls < 3:
        raise ValueError(f"第 {flaky.calls} 次失败")
    return "ok"

flaky.calls = 0

def retry(func, times=3, delay=0.01):
    last = None
    for attempt in range(1, times + 1):
        try:
            return func()
        except ValueError as e:
            last = e
            print(f"第 {attempt} 次失败：{e}")
            time.sleep(delay)
    raise last

print(retry(flaky))
```

## 语句解释

### for attempt in range(1, times + 1)

循环体就是“一次尝试”，次数由 `times` 控制。

### try: return func()

成功就立刻 `return`，自然跳出循环——不需要额外标志位。

### except ... as e: last = e

记住最后一次异常；全部失败时 `raise last` 把它抛给调用方，而不是吞掉。

### time.sleep(delay)

失败后等待，避免立刻重试把对方打崩。真实场景应做退避（每次加长）。

## 原理解释

重试的本质是「把不可靠操作包进循环」，靠异常作为失败信号。
关键在两条：成功必须提前 `return`；失败必须保存并最终抛出，否则调用方以为成功了。
次数和等待决定了重试是“救急”还是“放大故障”——对端已经过载时疯狂重试会让情况更糟。

## 注意事项

- 只重试**可恢复**的错误（超时、连接重置），不要重试逻辑错误（参数非法）。
- 重试要幂等：写操作重试前确认不会重复扣款/重复插入。
- 生产代码建议用 `tenacity` 库，能配退避与抖动；手写至少要加次数上限。

## 使用场景

- 网络请求超时重试
- 临时文件冲突重试
- 调用外部服务失败重试
