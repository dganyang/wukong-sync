#!/usr/bin/env python3
"""
查询乾润科技-目标管理系统中今日许洋的任务
"""

import json
import subprocess
import sys
from datetime import datetime

# 目标管理系统配置
BASE_ID = "N7dx2rn0Jb2NP0p3S6PEmMOoJMGjLRb3"
TABLE_DAILY = "tblYpizt7tYdY1un"  # 每日任务表ID

def run_dws_command(cmd: str) -> dict:
    """执行dws命令并返回JSON结果"""
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            timeout=60
        )
        if result.returncode == 0:
            return json.loads(result.stdout)
        else:
            print(f"Error: {result.stderr}")
            return {}
    except Exception as e:
        print(f"Command failed: {e}")
        return {}

def get_table_structure():
    """获取每日任务表结构"""
    cmd = f'dws aitable table get --base-id {BASE_ID} --table-ids {TABLE_DAILY} --format json'
    return run_dws_command(cmd)

def query_today_tasks():
    """查询今日任务"""
    today = datetime.now().strftime('%Y-%m-%d')
    print(f"查询日期: {today}")
    
    # 先获取表结构以确定字段ID
    structure = get_table_structure()
    if not structure or 'data' not in structure:
        print("无法获取表结构")
        return {}
    
    tables = structure.get('data', {}).get('tables', [])
    if not tables:
        print("未找到数据表")
        return {}
    
    table = tables[0]
    fields = table.get('fields', [])
    
    # 查找关键字段ID
    field_map = {}
    for field in fields:
        field_map[field.get('fieldName')] = field.get('fieldId')
    
    print(f"字段映射: {field_map}")
    
    # 构建筛选条件：日期为今天，负责人为许洋，状态为进行中或未开始
    # 注意：filters需要正确的JSON格式
    filters = {
        "operator": "and",
        "operands": [
            {
                "operator": "eq",
                "operands": [field_map.get('日期', ''), today]
            },
            {
                "operator": "eq",
                "operands": [field_map.get('负责人', ''), '许洋']
            }
        ]
    }
    
    filters_json = json.dumps(filters)
    
    cmd = f'dws aitable record query --base-id {BASE_ID} --table-id {TABLE_DAILY} --filters \'{filters_json}\' --format json'
    print(f"执行命令: {cmd}")
    
    return run_dws_command(cmd)

if __name__ == "__main__":
    result = query_today_tasks()
    print(json.dumps(result, indent=2, ensure_ascii=False))
