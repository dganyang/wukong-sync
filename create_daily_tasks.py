#!/usr/bin/env python3
"""将04-07销售拜访的待办任务录入每日任务表"""

import subprocess
import json

base_id = "N7dx2rn0Jb2NP0p3S6PEmMOoJMGjLRb3"
table_id = "8cqzyyi"

# 任务列表
tasks = [
    {
        "任务名称": "准备AI电话系统开通资料（营业执照、法人身份证、话术模板）",
        "日期": "2026-04-07",
        "所属周": "2026-W14",
        "今日目标": "完成资料准备",
        "完成状态": "进行中",
        "任务类型": "客户对接",
        "优先级": "P0",
        "预计耗时": 2,
        "负责人": [{"corpId": "dingda4d7dd798dbf58a35c2f4657eb6378f", "userId": "manager7986"}],
        "备注": "来源：04-07销售拜访听记，用于开通AI外呼系统账号，需发送至合作方微信群"
    },
    {
        "任务名称": "发送AI电话系统资料至合作方微信群",
        "日期": "2026-04-07",
        "所属周": "2026-W14",
        "今日目标": "完成资料发送",
        "完成状态": "待开始",
        "任务类型": "客户对接",
        "优先级": "P0",
        "预计耗时": 0.5,
        "负责人": [{"corpId": "dingda4d7dd798dbf58a35c2f4657eb6378f", "userId": "manager7986"}],
        "备注": "来源：04-07销售拜访听记，依赖任务：准备AI电话系统开通资料"
    },
    {
        "任务名称": "保存客户联系人电话18666454360",
        "日期": "2026-04-07",
        "所属周": "2026-W14",
        "今日目标": "完成通讯录更新",
        "完成状态": "已完成",
        "任务类型": "客户对接",
        "优先级": "P1",
        "预计耗时": 0.2,
        "负责人": [{"corpId": "dingda4d7dd798dbf58a35c2f4657eb6378f", "userId": "manager7986"}],
        "备注": "来源：04-07销售拜访听记，客户：来客麦汽（广州迅腾）"
    }
]

# 字段ID映射
field_map = {
    "日期": "X1vW3fU",
    "所属周": "pf3uvvg",
    "今日目标": "4yk9yyC",
    "完成状态": "pUhRAgC",
    "任务类型": "WUZ0UGM",
    "优先级": "1oCq9Vd",
    "预计耗时": "w0JXBqR",
    "负责人": "z7vDlFl",
    "备注": "KVMmGS9"
}

# 构建记录
records = []
for task in tasks:
    record = {
        "fields": {}
    }
    for key, value in task.items():
        if key == "任务名称":
            # 任务名称映射到今日目标字段
            record["fields"][field_map["今日目标"]] = value
        elif key in field_map:
            record["fields"][field_map[key]] = value
    records.append(record)

print(f"准备录入 {len(records)} 条任务记录")
print(json.dumps(records, ensure_ascii=False, indent=2))
