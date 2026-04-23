#!/usr/bin/env python3
import subprocess
import json

# 获取听记列表
result = subprocess.run(['dws', 'minutes', 'list', 'all', '--start', '2026-03-03T00:00:00+08:00', '--end', '2026-04-03T23:59:59+08:00', '--max', '50', '--format', 'json'], 
                       capture_output=True, text=True)
data = json.loads(result.stdout)
print(f"发现 {len(data.get('result', {}).get('itemList', []))} 个听记")

for item in data.get('result', {}).get('itemList', []):
    print(f"- {item.get('title')} ({item.get('uuid')})")
