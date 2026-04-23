#!/usr/bin/env python3
import subprocess
import json

# 创建关联客户字段（双向关联到客户表）
fields = [
    {
        "fieldName": "关联客户",
        "type": "bidirectionalLink",
        "config": {
            "linkedSheetId": "8BwE5FZ",
            "symmetricFieldName": "关联项目"
        }
    }
]

cmd = [
    "dws", "aitable", "field", "create",
    "--base-id", "N7dx2rn0Jb2NP0p3S6PEmMOoJMGjLRb3",
    "--table-id", "wsKdaJ0",
    "--fields", json.dumps(fields),
    "--format", "json"
]

result = subprocess.run(cmd, capture_output=True, text=True)
print("stdout:", result.stdout)
print("stderr:", result.stderr)
print("exit_code:", result.returncode)
