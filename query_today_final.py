#!/usr/bin/env python3
"""
查询今日任务 - 最终版
"""

import json
import subprocess
from datetime import datetime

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

def main():
    today = datetime.now().strftime('%Y-%m-%d')
    print(f"查询日期: {today}\n")
    
    result = query_all_tasks()
    records = result.get('data', {}).get('records', [])
    
    # 字段ID映射（从之前的查询结果）
    field_date = "X1vW3fU"      # 日期
    field_owner = "z7vDlFl"     # 负责人
    field_task = "4yk9yyC"      # 今日目标（任务名称）
    field_status = "pUhRAgC"    # 完成状态
    field_type = "WUZ0UGM"      # 任务类型
    field_priority = "1oCq9Vd"  # 优先级
    field_note = "KVMmGS9"      # 备注
    
    # 处理记录
    all_tasks = []
    for record in records:
        cells = record.get('cells', {})
        
        # 日期处理
        date_val = cells.get(field_date, '')
        if date_val:
            # 处理ISO格式日期
            if 'T' in str(date_val):
                date_str = date_val.split('T')[0]
            else:
                date_str = str(date_val)
        else:
            date_str = ''
        
        # 负责人处理
        owner_val = cells.get(field_owner, [])
        owner_names = []
        if isinstance(owner_val, list):
            for o in owner_val:
                if isinstance(o, dict):
                    # 需要根据userId查询姓名，这里先记录userId
                    owner_names.append(o.get('userId', ''))
        
        # 任务名称
        task_name = cells.get(field_task, '')
        
        # 状态处理
        status_val = cells.get(field_status, {})
        if isinstance(status_val, dict):
            status = status_val.get('name', '')
        else:
            status = str(status_val)
        
        # 任务类型
        type_val = cells.get(field_type, {})
        if isinstance(type_val, dict):
            task_type = type_val.get('name', '')
        else:
            task_type = str(type_val)
        
        # 优先级
        priority_val = cells.get(field_priority, {})
        if isinstance(priority_val, dict):
            priority = priority_val.get('name', '')
        else:
            priority = str(priority_val)
        
        # 备注
        note = cells.get(field_note, '')
        
        all_tasks.append({
            'record_id': record.get('recordId'),
            'date': date_str,
            'task_name': task_name,
            'status': status,
            'task_type': task_type,
            'priority': priority,
            'note': note,
            'owner_ids': owner_names
        })
    
    # 筛选今日任务（日期为今天）
    today_tasks = [t for t in all_tasks if t['date'] == today]
    
    print(f"今日任务 ({today}):")
    print("-" * 60)
    for task in today_tasks:
        print(f"任务: {task['task_name']}")
        print(f"  状态: {task['status']}")
        print(f"  类型: {task['task_type']}")
        print(f"  优先级: {task['priority']}")
        print(f"  备注: {task['note'][:50]}..." if len(task['note']) > 50 else f"  备注: {task['note']}")
        print()
    
    # 保存结果
    output = {
        'query_date': today,
        'all_tasks': all_tasks,
        'today_tasks': today_tasks
    }
    
    with open('/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/today_tasks_final.json', 'w', encoding='utf-8') as f:
        json.dump(output, f, indent=2, ensure_ascii=False)
    
    print(f"\n共找到 {len(today_tasks)} 条今日任务")
    print(f"所有任务已保存到 today_tasks_final.json")

if __name__ == "__main__":
    main()
