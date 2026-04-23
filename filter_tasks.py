import json

with open('/tmp/all_records.json') as f:
    data = json.load(f)

records = data.get('data', {}).get('records', [])
yang_tasks = []

for r in records:
    cells = r.get('cells', {})
    owner = cells.get('z7vDlFl', [])
    if isinstance(owner, list):
        owner_ids = [o.get('userId', '') for o in owner]
        if 'manager7986' in owner_ids:
            task_name = cells.get('4yk9yyC', '')
            date = cells.get('X1vW3fU', '')
            status = cells.get('pUhRAgC', {})
            if isinstance(status, dict):
                status_name = status.get('name', '')
            else:
                status_name = str(status)
            yang_tasks.append({
                'task': task_name,
                'date': date,
                'status': status_name
            })

print('许洋负责任务:')
for t in yang_tasks:
    print("  - {} (日期: {}, 状态: {})".format(t['task'], t['date'], t['status']))
print('\n共 {} 条任务'.format(len(yang_tasks)))

# 分类
in_progress = [t for t in yang_tasks if t['status'] in ['进行中', '未开始', '待开始']]
completed = [t for t in yang_tasks if t['status'] == '已完成']
other = [t for t in yang_tasks if t['status'] not in ['进行中', '未开始', '待开始', '已完成']]

print('\n=== 未完成事项（进行中/未开始/待开始）===')
for t in in_progress:
    print("  - {} (日期: {})".format(t['task'], t['date']))

print('\n=== 已完成事项 ===')
for t in completed:
    print("  - {} (日期: {})".format(t['task'], t['date']))

print('\n=== 其他状态 ===')
for t in other:
    print("  - {} (日期: {}, 状态: {})".format(t['task'], t['date'], t['status']))
