#!/usr/bin/env python3
"""
查看所有记录详情
"""

import json
import subprocess

BASE_ID = "N7dx2rn0Jb2NP0p3S6PEmMOoJMGjLRb3"
TABLE_DAILY = "8cqzyyi"

def run_dws_command(cmd: str) -> dict:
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

def query_all_tasks():
    cmd = f'dws aitable record query --base-id {BASE_ID} --table-id {TABLE_DAILY} --limit 100 --format json'
    return run_dws_command(cmd)

if __name__ == "__main__":
    result = query_all_tasks()
    records = result.get('data', {}).get('records', [])
    
    print(f"共 {len(records)} 条记录\n")
    
    for i, record in enumerate(records, 1):
        print(f"记录 {i}:")
        print(f"  ID: {record.get('recordId')}")
        cells = record.get('cells', {})
        for key, value in cells.items():
            print(f"  {key}: {value}")
        print()
