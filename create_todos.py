#!/usr/bin/env python3
"""创建待办事项记录到公司事项总表"""

import subprocess
import json

base_id = "NZQYprEoWoAbgB1GTqwdayzpJ1waOeDk"
table_id = "JcmCLyS"
user_id = "manager7986"

# 3条待办事项
todos = [
    {
        "content": "完善底层逻辑以便让AI开始剪辑视频，负责人在两周内完成",
        "deadline": "2026-04-13",
        "priority": "高",
        "source": "03-30 内部会议: AI视频自动化流程搭建"
    },
    {
        "content": "本周开始尝试让AI剪辑一个视频以测试效果",
        "deadline": "2026-04-06",
        "priority": "高",
        "source": "03-30 内部会议: AI视频自动化流程搭建"
    },
    {
        "content": "本周调整并发布用于私域营销的H5官网页面",
        "deadline": "2026-04-06",
        "priority": "高",
        "source": "03-30 内部会议: AI视频自动化流程搭建"
    }
]

records = []
for todo in todos:
    record = {
        "cells": {
            "K2PqJyL": todo["content"],  # 待办事项
            "tahRVUZ": [{"userId": user_id}],  # 负责人
            "3LNGgOQ": todo["deadline"],  # 截止时间
            "JK8avK0": todo["priority"],  # 优先级
            "gD4Jh3Q": "待办",  # 状态
            "K6hlduu": todo["source"]  # 来源听记
        }
    }
    records.append(record)

cmd = [
    "dws", "aitable", "record", "create",
    "--base-id", base_id,
    "--table-id", table_id,
    "--records", json.dumps(records, ensure_ascii=False),
    "--format", "json"
]

print("执行命令:", " ".join(cmd))
result = subprocess.run(cmd, capture_output=True, text=True)
print("返回码:", result.returncode)
if result.stdout:
    print("输出:", result.stdout)
if result.stderr:
    print("错误:", result.stderr)
