---
id: py.json.sort_keys
title: "输出按键排序的 JSON"
description: "序列化时把字典的键按字母顺序排列，让输出稳定可比对。"
language: python
category_id: programming.json
module: "json"
origin: stdlib
import: "import json"
qualname: "json.dumps(sort_keys=True)"
signature: "json.dumps(obj, sort_keys=True, ensure_ascii=False)"
args:
  - name: "obj"
    required: true
    accepts: "要序列化的对象"
    nesting: "可以"
  - name: "sort_keys"
    required: false
    accepts: "是否按键排序，默认 False"
    nesting: "可以"
returns: "str：JSON 文本"

object:
  id: dict.value
  name: "字典值"
  aliases: [字典, 映射, 键值对, dict]

action:
  id: convert.transform
  name: "转换"
  aliases: [转换, 变成, 转成, convert]

targets: ["json排序", "键排序", "稳定输出", "sort_keys", "diff"]
utterances:
  direct:
    - "JSON 按键排序输出"
    - "让 json 的键按字母顺序"
  questions:
    - "Python 怎么让 json 输出有序"
    - "怎么保证 json 字符串稳定"
  colloquial:
    - "两次导出结果不一致怎么办"
    - "让输出固定下来"
  goal_based:
    - "对比两次导出的差异"
    - "生成可 diff 的配置"
  technical:
    - "json.dumps sort_keys"
    - "stable json"
  short_queries:
    - "json 排序"
    - "sort_keys"
    - "稳定输出"

related_ids:
  - py.json.dumps
  - py.json.loads

status: tested
tested_versions: ["3.10", "3.11", "3.12", "3.13", "3.14"]
min_version: "3.10"
version_note: "3.10–3.14 实测；写法本身在 3.9 也成立（pairwise 需要 3.10+）"
sources:
  - "Python 官方文档"
  - "PEP 官方说明"
---

# 输出按键排序的 JSON

## 功能描述

序列化时把字典的键按字母顺序排列，让输出稳定可比对。

## 推荐代码

```python
import json

data = {"b": 2, "a": 1, "c": {"y": 2, "x": 1}}

print(json.dumps(data))                              # 保持插入顺序
print(json.dumps(data, sort_keys=True))              # 键按字母序
print(json.dumps(data, sort_keys=True, indent=2))    # 带缩进，便于人读

# 中文不要被转成 \uXXXX
print(json.dumps({"名字": "张三"}, ensure_ascii=False))  # {"名字": "张三"}
print(json.dumps({"名字": "张三"}))                     # {"\u540d\u5b57": "\u5f20\u4e09"}
```

## 语句解释

### sort_keys=True

递归地按键排序（嵌套字典也排序），输出稳定，适合做 diff 或写测试期望值。

### indent=2

缩进美化，只影响可读性，不改变数据。

### ensure_ascii=False

默认会把非 ASCII 转成 `\uXXXX`；关掉才能输出中文原样。

### separators=(',', ':')

要最小体积时去掉空格：`separators=(',', ':')`。

## 原理解释

`json.dumps` 遍历 Python 对象，把每个键值对写成 JSON 文本；`sort_keys` 只改变**键的输出顺序**。
因为字典本身保留插入顺序，不加 `sort_keys` 时两次构造顺序不同就会得到不同字符串——diff 全是噪声。
所以“稳定输出”需要同时固定：键排序 + 缩进 + 编码策略（`ensure_ascii`），三者缺一都可能不一致。

## 注意事项

- `sort_keys` 只对 dict 有效，列表顺序不会动。
- 浮点数精度与 `NaN` 需要注意：`json.dumps(float('nan'))` 会输出 `NaN`，不是合法 JSON。
- 要写文件用 `json.dump(obj, f, ...)`，少一次字符串拷贝。

## 使用场景

- 生成可 diff 的配置文件
- 测试里比较 JSON 结果
- 输出给人看的中文 JSON
