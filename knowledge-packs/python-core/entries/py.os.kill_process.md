---
id: py.os.kill_process
title: "结束一个进程"
description: "按进程号给进程发信号，默认要求它退出。"
language: python
category_id: programming.os
module: "os"
origin: stdlib
import: "import os, signal"
qualname: "os.kill / Process.terminate"
signature: "os.kill(pid, signal.SIGTERM)"
args:
  - name: "pid"
    required: true
    accepts: "进程号"
    nesting: "可以"
  - name: "sig"
    required: false
    accepts: "信号，默认 SIGTERM"
    nesting: "可以"
returns: "None：成功无返回，进程不存在会抛 ProcessLookupError"

object:
  id: process.info
  name: "进程"
  aliases: [进程, 正在运行的程序, process, pid]

action:
  id: run.execute
  name: "执行"
  aliases: [执行, 运行, 调用, run]

targets: ["杀进程", "结束进程", "kill", "pid", "关闭程序"]
utterances:
  direct:
    - "结束指定进程"
    - "杀掉一个进程"
  questions:
    - "Python 怎么杀进程"
    - "怎么根据 pid 结束程序"
  colloquial:
    - "把那个程序关掉"
    - "强行停掉它"
  goal_based:
    - "清理测试子进程"
    - "关闭残留的服务进程"
  technical:
    - "os.kill"
    - "terminate subprocess"
  short_queries:
    - "杀进程"
    - "kill"
    - "pid"

related_ids:
  - py.os.env_all
  - py.exceptions.try

status: tested
tested_versions: ["3.10", "3.11", "3.12", "3.13", "3.14"]
min_version: "3.10"
version_note: "3.10–3.14 实测；写法本身在 3.9 也成立（pairwise 需要 3.10+）"
sources:
  - "Python 官方文档"
  - "PEP 官方说明"
---

# 结束一个进程

## 功能描述

按进程号给进程发信号，默认要求它退出。

## 推荐代码

```python
import subprocess, sys, time, os, signal

# 起一个会跑 30 秒的子进程
proc = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)"])
print("子进程 pid =", proc.pid)

# 方式1：用 Popen 对象（推荐，能确认是自己的孩子）
proc.terminate()
proc.wait(timeout=5)
print("已结束，返回码 =", proc.returncode)

# 方式2：只知道 pid 时
proc2 = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)"])
try:
    os.kill(proc2.pid, signal.SIGTERM)
    proc2.wait(timeout=5)
    print("os.kill 也结束了它")
except ProcessLookupError:
    print("进程已经不存在")
```

## 语句解释

### proc.terminate()

给子进程发终止信号并**等待它退出**（`wait`）。有 Popen 对象时优先用它。

### os.kill(pid, SIGTERM)

给任意 pid 发信号。要求进程还在；进程已退出会抛 `ProcessLookupError`。

### proc.wait(timeout=5)

等待退出并可设超时，避免自己卡死。超时会抛 `TimeoutExpired`，可再 `kill()` 强杀。

### SIGTERM vs SIGKILL

`SIGTERM` 是可被程序捕获的“请退出”；`SIGKILL` 无法拦截、立即杀死（Windows 上 `terminate` 近似强杀）。

## 原理解释

进程间通过信号通信：内核把信号投递给目标进程，目标默认动作是退出。
`SIGTERM` 允许程序在退出前保存数据、关闭连接；`SIGKILL` 直接由内核回收，程序没有机会清理。
所以“优雅关闭”用 SIGTERM 并等待，“卡死清理”才用 SIGKILL——顺序反了容易留下损坏的文件。

## 注意事项

- Windows 上信号语义与 Linux 不同：`os.kill(pid, 0)` 用来“探测进程是否存在”。
- 杀父进程不会自动带走子进程，需要自己管理进程组。
- 没有权限杀别的用户的进程，会抛 `PermissionError`。

## 使用场景

- 测试结束后清理子进程
- 关闭残留的服务
- 超时任务强制结束
