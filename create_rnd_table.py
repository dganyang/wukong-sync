import subprocess
import json
import sys

base_id = "N7dx2rn0Jb2NP0p3S6PEmMOoJMGjLRb3"
table_name = "内部研发项目表"

# 定义字段结构
fields = [
    {"fieldName": "项目名称", "type": "text"},
    {"fieldName": "项目负责人", "type": "user"},
    {
        "fieldName": "当前阶段", 
        "type": "singleSelect", 
        "config": {
            "options": [
                {"name": "需求调研"}, 
                {"name": "UI设计"}, 
                {"name": "开发中"}, 
                {"name": "测试中"}, 
                {"name": "已上线"}
            ]
        }
    },
    {"fieldName": "预计上线日", "type": "date"},
    {
        "fieldName": "优先级", 
        "type": "singleSelect", 
        "config": {
            "options": [
                {"name": "P0"}, 
                {"name": "P1"}, 
                {"name": "P2"}
            ]
        }
    },
    {"fieldName": "关键备注", "type": "text"}
]

cmd = [
    "dws", "aitable", "table", "create",
    "--base-id", base_id,
    "--table-name", table_name,
    "--fields", json.dumps(fields),
    "--format", "json"
]

print(f"Executing: {' '.join(cmd)}")
result = subprocess.run(cmd, capture_output=True, text=True)

if result.returncode == 0:
    print("Success:", result.stdout)
else:
    print("Error:", result.stderr)
    sys.exit(1)
