import subprocess
import json
import sys

base_id = "N7dx2rn0Jb2NP0p3S6PEmMOoJMGjLRb3"
table_id = "wsKdaJ0"

# 字段ID映射
fields = {
    "name": "AcmRD0h",
    "owner": "5nfRYFJ",
    "stage": "GxhLVjv",
    "date": "ssolCtu",
    "priority": "gbx2ilg",
    "remark": "8EqVpwE"
}

# 选项ID映射
options = {
    "stage": {
        "需求调研": "gOOuB1gFIW",
        "UI设计": "giAcIbyztw"
    },
    "priority": {
        "P0": "zh98zFzxbn",
        "P1": "XUfnl0SPGl"
    }
}

# 人员ID
users = {
    "许洋": {"userId": "manager7986"},
    "杨楠": {"userId": "672660400436941641"} # 假设杨楠和郭鹏程ID不同，这里先查一下杨楠
}

# 查一下杨楠的ID
result = subprocess.run(["dws", "contact", "user", "search", "--keyword", "杨楠", "--format", "json"], capture_output=True, text=True)
if result.returncode == 0:
    data = json.loads(result.stdout)
    if data.get("userId"):
        users["杨楠"] = {"userId": data["userId"][0]}

records = [
    {
        "cells": {
            fields["name"]: "自动报价系统 V1.0",
            fields["owner"]: [{"userId": users.get("杨楠", {}).get("userId", "manager7986")}], # 暂归杨楠或许洋
            fields["stage"]: {"id": options["stage"]["需求调研"]},
            fields["priority"]: {"id": options["priority"]["P0"]},
            fields["remark"]: "核心基建项目，需结合Clawbot实现自然语言报价，替代现有Excel流程。"
        }
    },
    {
        "cells": {
            fields["name"]: "乾润科技 H5 官网",
            fields["owner"]: [{"userId": users.get("杨楠", {}).get("userId", "manager7986")}],
            fields["stage"]: {"id": options["stage"]["UI设计"]},
            fields["priority"]: {"id": options["priority"]["P1"]},
            fields["remark"]: "用于抖音引流及私域沉淀，需包含案例展示、在线询价入口。"
        }
    }
]

cmd = [
    "dws", "aitable", "record", "create",
    "--base-id", base_id,
    "--table-id", table_id,
    "--records", json.dumps(records),
    "--format", "json"
]

print(f"Executing: {' '.join(cmd)}")
result = subprocess.run(cmd, capture_output=True, text=True)

if result.returncode == 0:
    print("Success:", result.stdout)
else:
    print("Error:", result.stderr)
    sys.exit(1)
