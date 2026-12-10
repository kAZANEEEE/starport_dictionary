---
id: py.fs.human_size
title: "把字节数变成可读大小"
description: "把字节数换算成 KB/MB/GB 并保留一位小数，给人看。"
language: python
category_id: programming.builtins
module: "builtins"
origin: builtin
qualname: "自定义函数"
signature: "f\"{size / 1024 ** i:.1f} {unit}\""
args:
  - name: "size"
    required: true
    accepts: "字节数"
    nesting: "可以"
returns: "str：如 '1.5 MB'"

object:
  id: file.size
  name: "文件大小"
  aliases: [文件大小, 文件体积, size]

action:
  id: convert.transform
  name: "转换"
  aliases: [转换, 变成, 转成, convert]

targets: ["文件大小", "MB", "KB", "可读", "human readable"]
utterances:
  direct:
    - "文件大小转成 KB MB"
    - "字节数变成易读格式"
  questions:
    - "Python 怎么把字节转成 MB"
    - "怎么显示文件大小"
  colloquial:
    - "这个文件多大，别给我一串数字"
    - "转成多少 G"
  goal_based:
    - "日志里显示文件大小"
    - "上传前提示体积"
  technical:
    - "human readable size"
    - "bytes to mb"
  short_queries:
    - "文件大小"
    - "可读"
    - "MB"

related_ids:
  - py.fs.get_size
  - py.string.format

status: tested
tested_versions: ["3.10", "3.11", "3.12", "3.13", "3.14"]
min_version: "3.10"
version_note: "3.10–3.14 实测；写法本身在 3.9 也成立（pairwise 需要 3.10+）"
sources:
  - "Python 官方文档"
  - "PEP 官方说明"
---

# 把字节数变成可读大小

## 功能描述

把字节数换算成 KB/MB/GB 并保留一位小数，给人看。

## 推荐代码

```python
def human_size(size: int) -> str:
    units = ["B", "KB", "MB", "GB", "TB"]
    value = float(size)
    for unit in units:
        if value < 1024:
            return f"{value:.1f} {unit}"
        value /= 1024
    return f"{value:.1f} PB"

print(human_size(0))            # 0.0 B
print(human_size(1536))         # 1.5 KB
print(human_size(1048576))      # 1.0 MB
print(human_size(5 * 1024**3))  # 5.0 GB
```

## 语句解释

### units 列表

单位按 1024 递增排列，循环一次就“降到”合适的单位。

### if value < 1024: return

小于 1024 就用当前单位返回，所以循环天然处理了“选哪个单位”。

### f"{value:.1f} {unit}"

格式化保留一位小数；`:.1f` 会四舍五入。

## 原理解释

计算机里 1 KB = 1024 B（二进制单位），所以换算是不断除以 1024，而不是 1000。
循环把值一路除下去，直到小于 1024 就用当前单位——这保证了结果落在 0–1023.9 之间。
注意这只是**显示**换算；磁盘厂商标的 GB 常用 1000 进制，所以“500 GB 硬盘”在系统里显示会小一些。

## 注意事项

- 用 1000 还是 1024 要统一：混用会让数字看起来对不上。
- 负数或非整数传入要先校验。
- 要精确比较大小用原始字节数，别拿格式化后的字符串比较。

## 使用场景

- 文件管理器显示大小
- 上传前提示体积
- 日志统计占用
