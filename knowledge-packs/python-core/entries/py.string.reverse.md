---
id: py.string.reverse
title: "反转字符串"
description: "把字符串里的字符顺序整个倒过来。"
language: python
category_id: programming.builtins
module: "builtins"
origin: builtin
qualname: "str[::-1]"
signature: "text[::-1]"
args: []
returns: "str：字符顺序倒过来的新字符串"

object:
  id: string.text
  name: "字符串文本"
  aliases: [字符串, 文本, string, str]

action:
  id: convert.transform
  name: "转换"
  aliases: [转换, 变成, 转成, convert]

targets: ["反转", "倒序", "倒过来", "回文", "reverse"]
utterances:
  direct:
    - "反转字符串"
    - "把字符串倒过来"
  questions:
    - "怎么把字符串反过来"
    - "Python 怎么反转文字"
  colloquial:
    - "倒着念一遍"
    - "前后颠倒一下"
  goal_based:
    - "判断回文"
    - "生成倒序输出"
  technical:
    - "reverse string"
    - "s[::-1]"
  short_queries:
    - "反转"
    - "倒序"
    - "reverse"

related_ids:
  - py.string.slice

status: tested
tested_versions: ["3.10", "3.11", "3.12", "3.13", "3.14"]
min_version: "3.10"
version_note: "3.10–3.14 实测；写法本身在 3.9 也成立（pairwise 需要 3.10+）"
sources:
  - "Python 官方文档"
  - "PEP 官方说明"
---

# 反转字符串

## 功能描述

把字符串里的字符顺序整个倒过来。

## 推荐代码

```python
text = "abcde"
print(text[::-1])                 # edcba

s = "你好，世界"
print(s[::-1])                    # 界世，好你

# 判断回文
word = "level"
print(word == word[::-1])         # True
```

## 语句解释

### text[::-1]

步长写 `-1`：从末尾向开头逐字符取。省略了 start/stop，所以覆盖整串。

### 中文也能反转

切片按**字符**移动，不是按字节，所以中文、emoji 都不会被切成半个。

### word == word[::-1]

回文判断：反转后和原串相等。字符串比较是逐字符比较内容。

## 原理解释

步长为负时，切片从 `stop` 侧往 `start` 侧走，逐个取字符并拼进新字符串。
因为字符串不可变，结果是全新对象；原串完全不受影响。
时间复杂度 O(n)、额外内存 O(n)——它必须复制一遍才能给出倒序结果。

## 注意事项

- 不要用 `''.join(reversed(text))` 当首选，功能等价但多一次函数调用与中间迭代器。
- 反转**单词顺序**（而非字符）应该用 `split()` + `[::-1]` + `' '.join()`，别直接反转整串。
- 对超长字符串反复切片拼接待用列表收集，避免 O(n²)。

## 使用场景

- 回文检测
- 倒序输出
- 把名字倒过来处理
