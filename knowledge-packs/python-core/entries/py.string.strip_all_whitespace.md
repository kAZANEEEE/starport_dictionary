---
id: py.string.strip_all_whitespace
title: "去掉字符串里所有空白"
description: "把字符串中所有空白字符（空格、制表符、换行）全部删掉，不只是首尾。"
language: python
category_id: programming.builtins
module: "builtins"
origin: builtin
qualname: "re.sub / split+join"
signature: "\"\".join(text.split())"
args:
  - name: "text"
    required: true
    accepts: "要处理的字符串"
    nesting: "可以"
returns: "str：不含任何空白字符的新字符串"

object:
  id: string.text
  name: "字符串文本"
  aliases: [字符串, 文本, string, str]

action:
  id: modify.change
  name: "修改"
  aliases: [修改, 过滤掉, 去掉, 改成, modify]

targets: ["去空格", "删除空白", "清除空格", "所有空白", "whitespace"]
utterances:
  direct:
    - "去掉所有空格"
    - "删除字符串里的空白"
  questions:
    - "怎么去掉字符串中全部空格"
    - "Python 怎么清除所有空白"
  colloquial:
    - "把中间的空格也删掉"
    - "只留字不留空"
  goal_based:
    - "清洗用户输入"
    - "比较前统一格式"
  technical:
    - "remove whitespace"
    - "split join trick"
  short_queries:
    - "去空白"
    - "去空格"
    - "whitespace"

related_ids:
  - py.string.strip
  - py.regex.sub

status: tested
tested_versions: ["3.10", "3.11", "3.12", "3.13", "3.14"]
min_version: "3.10"
version_note: "3.10–3.14 实测；写法本身在 3.9 也成立（pairwise 需要 3.10+）"
sources:
  - "Python 官方文档"
  - "PEP 官方说明"
---

# 去掉字符串里所有空白

## 功能描述

把字符串中所有空白字符（空格、制表符、换行）全部删掉，不只是首尾。

## 推荐代码

```python
text = "  a b\tc\nd  "

# 方法1：split 后拼接（最常用）
clean = "".join(text.split())
print(repr(clean))          # 'abcd'

# 方法2：re.sub（想保留单个空格时改 pattern）
import re
no_space = re.sub(r"\s+", "", text)
print(repr(no_space))       # 'abcd'

# 只把连续空白压成一个空格，而不是全删
collapsed = " ".join(text.split())
print(repr(collapsed))      # 'a b c d' 
```

## 语句解释

### text.split()

不带参数时按**任意长度**空白切分，并自动丢弃空字符串。这是它和 `split(' ')` 的关键区别。

### "".join(...)

用空串把切出来的片段粘回去，等于删掉所有空白。换成 `' '` 就是“压缩空白”。

### re.sub(r"\s+", "", text)

正则替换：`\s+` 匹配一段连续空白，替换成空串。适合需要更复杂规则的场景。

## 原理解释

`split()` 无参时的语义是“按空白分词”，连续空白算一个分隔符，所以不会产生空片段。
`join` 再把片段按给定分隔符粘起来——分隔符为空就等于全部删掉。
这比 `replace(' ', '')` 更全面，因为后者只处理半角空格，不管 `\t`、`\n`、全角空格。

## 注意事项

- `replace(' ', '')` 只删半角空格，制表符和换行还在，别用它当“去所有空白”。
- 如果只想处理首尾，用 `strip()`，不要用这套。
- 正则方式要 `import re`，简单场景优先用 `split`+`join`。

## 使用场景

- 清洗用户粘贴的输入
- 比较前统一格式
- 生成无空格的文件名
