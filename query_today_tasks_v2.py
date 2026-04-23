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
TABLE_DAILY = "8cqzyyi"  # 每日任务表ID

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

def query_all_tasks():
    """查询所有任务"""
    cmd = f'dws aitable record query --base-id {BASE_ID} --table-id {TABLE_DAILY} --limit 100 --format json'
    return run_dws_command(cmd)

def main():
    today = datetime.now().strftime('%Y-%m-%d')
    print(f"查询日期: {today}")
    print(f"Base ID: {BASE_ID}")
    print(f"Table ID: {TABLE_DAILY}")
    print("-" * 50)
    
    # 获取表结构
    print("\n1. 获取表结构...")
    structure = get_table_structure()
    if not structure or 'data' not in structure:
        print("无法获取表结构")
        return
    
    tables = structure.get('data', {}).get('tables', [])
    if not tables:
        print("未找到数据表")
        return
    
    table = tables[0]
    fields = table.get('fields', [])
    
    # 查找关键字段ID
    field_map = {}
    for field in fields:
        field_map[field.get('fieldName')] = field.get('fieldId')
    
    print(f"字段映射: {json.dumps(field_map, indent=2, ensure_ascii=False)}")
    
    # 查询所有记录
    print("\n2. 查询所有记录...")
    result = query_all_tasks()
    
    if not result or 'data' not in result:
        print("无法获取记录")
        print(f"返回结果: {json.dumps(result, indent=2, ensure_ascii=False)}")
        return
    
    records = result.get('data', {}).get('records', [])
    print(f"共找到 {len(records)} 条记录")
    
    # 筛选今日任务
    print(f"\n3. 筛选今日 ({today}) 许洋的任务...")
    
    date_field = field_map.get('日期')
    owner_field = field_map.get('负责人')
    status_field = field_map.get('状态')
    task_field = field_map.get('任务名称')
    
    today_tasks = []
    
    for record in records:
        cells = record.get('cells', {})
        record_date = cells.get(date_field, '')
        owner = cells.get(owner_field, '')
        
        # 处理负责人字段（可能是数组）
        if isinstance(owner, list) and len(owner) > 0:
            owner_name = owner[0].get('name', '') if isinstance(owner[0], dict) else str(owner[0])
        else:
            owner_name = str(owner)
        
        # 检查是否是今天的任务且属于许洋
        if record_date == today and '许洋' in owner_name:
            status = cells.get(status_field, '')
            if isinstance(status, dict):
                status = status.get('name', '')
            
            task_name = cells.get(task_field, '')
            
            today_tasks.append({
                'record_id': record.get('recordId'),
                'task_name': task_name,
                'status': status,
                'owner': owner_name
            })
    
    print(f"找到 {len(today_tasks)} 条今日许洋的任务")
    print("\n任务列表:")
    for task in today_tasks:
        print(f"  - {task['task_name']} | 状态: {task['status']}")
    
    # 保存结果
    output = {
        'date': today,
        'field_map': field_map,
        'tasks': today_tasks
    }
    
    output_file = '/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/today_tasks.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(output, f, indent=2, ensure_ascii=False)
    
    print(f"\n结果已保存到: {output_file}")

if __name__ == "__main__":
    main()
