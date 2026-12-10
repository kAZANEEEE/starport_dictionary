---
id: py.sqlite.upsert
title: "存在就更新，不存在就插入"
description: "一条 SQL 完成“有则更新、无则插入”，不会产生重复行。"
language: python
category_id: programming.sqlite3
module: "sqlite3"
origin: stdlib
import: "import sqlite3"
qualname: "INSERT ... ON CONFLICT DO UPDATE"
signature: "INSERT INTO t(...) VALUES(...) ON CONFLICT(k) DO UPDATE SET ..."
args:
  - name: "表"
    required: true
    accepts: "目标表"
    nesting: "可以"
  - name: "唯一键"
    required: true
    accepts: "用于判断“已存在”的列，需要 UNIQUE/PRIMARY KEY"
    nesting: "可以"
returns: "None：影响行数可用 cursor.rowcount 查看"

object:
  id: sql.connection
  name: "数据库连接"
  aliases: [数据库, sqlite, 表, sql]

action:
  id: modify.change
  name: "修改"
  aliases: [修改, 过滤掉, 去掉, 改成, modify]

targets: ["有就更新", "不存在就插入", "upsert", "冲突", "on conflict"]
utterances:
  direct:
    - "有就更新没有就插入"
    - "实现 upsert"
  questions:
    - "SQLite 怎么做 upsert"
    - "怎么避免重复插入"
  colloquial:
    - "同一份数据别插两遍"
    - "存在就改掉"
  goal_based:
    - "同步数据不产生重复行"
    - "缓存表按主键覆盖"
  technical:
    - "ON CONFLICT DO UPDATE"
    - "upsert sqlite"
  short_queries:
    - "upsert"
    - "存在就更新"
    - "冲突"

related_ids:
  - py.sqlite.insert
  - py.sqlite.update

status: tested
tested_versions: ["3.10", "3.11", "3.12", "3.13", "3.14"]
min_version: "3.10"
version_note: "3.10–3.14 实测；写法本身在 3.9 也成立（pairwise 需要 3.10+）"
sources:
  - "Python 官方文档"
  - "PEP 官方说明"
---

# 存在就更新，不存在就插入

## 功能描述

一条 SQL 完成“有则更新、无则插入”，不会产生重复行。

## 推荐代码

```python
import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()
cur.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT, score INTEGER)")

sql = """
INSERT INTO users (id, name, score) VALUES (?, ?, ?)
ON CONFLICT(id) DO UPDATE SET name = excluded.name, score = excluded.score
"""
cur.execute(sql, (1, "tom", 90))
cur.execute(sql, (1, "tom", 95))       # 同一个 id，改成 95
cur.execute(sql, (2, "amy", 88))

print(cur.execute("SELECT id, name, score FROM users ORDER BY id").fetchall())
# [(1, 'tom', 95), (2, 'amy', 88)]
con.commit()
con.close()
```

## 语句解释

### ON CONFLICT(id)

指定冲突判定依据：`id` 必须是 PRIMARY KEY 或 UNIQUE 列，否则冲突检测不生效。

### DO UPDATE SET ... = excluded.值

`excluded` 指“这次想插入的那一行”，用它把新值覆盖旧值。

### 参数化 (?, ?, ?)

值用参数传，不要字符串拼接——防注入且能正确处理类型。

## 原理解释

SQLite 先按唯一约束检查是否冲突：不冲突就插入，冲突就走 `DO UPDATE` 分支。
整个过程是一条语句、一次事务内完成，因此不会出现“先查后插”之间的竞态。
`excluded` 是 SQL 标准里的“被拒绝的那一行”，用它取值就不用把参数再写一遍。

## 注意事项

- 没有 UNIQUE/PRIMARY KEY 的列不能触发冲突，会直接插入重复行。
- `DO NOTHING` 是只忽略不更新；要更新必须写 `DO UPDATE SET`。
- 批量 upsert 用 `executemany` 包在同一事务里，比逐条快得多。

## 使用场景

- 同步数据避免重复行
- 缓存表按主键覆盖
- 导入 CSV 时幂等写入
