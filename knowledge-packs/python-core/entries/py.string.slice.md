---
id: py.string.slice
title: "截取字符串的一部分"
description: "用切片取字符串中的一段，返回新字符串。"
language: python
category_id: programming.builtins
module: "builtins"
origin: builtin
qualname: "str[start:end:step]"
signature: "text[start:stop:step]"
args:
  - name: "start"
    required: false
    accepts: "起始下标，省略表示从头"
    nesting: "可以"
  - name: "stop"
    required: false
    accepts: "结束下标（不含），省略表示到尾"
    nesting: "可以"
returns: "str：切片得到的新字符串（原串不变）"

object:
  id: string.text
  name: "字符串文本"
  aliases: [字符串, 文本, string, str]

action:
  id: get.obtain
  name: "获取"
  aliases: [获取, 取出, 读取, 拿到, get]

targets: ["截取", "取前几个", "子串", "substring", "截断", "中间一段"]
utterances:
  direct:
    - "截取字符串的一部分"
    - "取前几个字符"
  questions:
    - "怎么截取字符串的一段"
    - "Python 怎么取子串"
  colloquial:
    - "把前面几个字截出来"
    - "只想要中间那一截"
  goal_based:
    - "取文件名的一部分"
    - "截断过长的标题"
  technical:
    - "slice string"
    - "s[0:5]"
  short_queries:
    - "切片"
    - "截取"
    - "substring"

related_ids:
  - py.string.find
  - py.list.slice

status: tested
tested_versions: ["3.10", "3.11", "3.12", "3.13", "3.14"]
min_version: "3.10"
version_note: "3.10–3.14 实测；写法本身在 3.9 也成立（pairwise 需要 3.10+）"
sources:
  - "Python 官方文档"
  - "PEP 官方说明"
---

# 截取字符串的一部分

## 功能描述

用切片取字符串中的一段，返回新字符串。

## 推荐代码

```python
text = "hello world"
print(text[0:5])      # hello（下标 0 到 4，不含 5）
print(text[:5])       # 省略 start，等价于 0
print(text[6:])       # world（省略 stop，取到末尾）
print(text[-5:])      # world（负下标从末尾数）
print(text[::2])      # hlowrd（步长 2）
print(text[::-1])     # dlrow olleh（步长 -1 反转）
print(text)           # 原串没变
```

## 语句解释

### text[start:stop]

左闭右开：含 `start`、不含 `stop`。所以 `text[0:5]` 是 5 个字符而不是 6 个。

### text[:5] / text[6:]

省略 `start` 表示从 0 开始，省略 `stop` 表示到末尾。这两个写法比写死数字更安全。

### text[::2]

第三个位置是步长。步长为负时方向反过来，`[::-1]` 就是最常用的反转。

### 负下标

`-1` 是最后一个字符，`-5:` 表示从倒数第 5 个取到末尾。下标越界在切片里不报错，只会得到较短的结果。

## 原理解释

切片先算出实际的 `(start, stop, step)`，再把区间内的字符逐个复制到新的字符串对象。
越界会被自动夹到合法范围（例如 `text[0:100]` 等于整串），所以切片比 `text[100]` 这种下标访问安全。
字符串不可变，切片一定是新对象——原字符串的引用不变，所以可以放心切。

## 注意事项

- 单个下标 `text[100]` 会抛 `IndexError`，切片的越界不报错，两者行为不同。
- 用切片反转字符串（`[::-1]`）比 `reversed()` 更直接，因为返回的就是 `str`。
- 切片结果长度是 `(stop-start)//step` 的正数部分，写 `text[5:2]` 会得到空串而不是报错。

## 使用场景

- 取日志行的前 20 个字符做摘要
- 截掉文件名的扩展名
- 去掉字符串首尾固定位置的内容
