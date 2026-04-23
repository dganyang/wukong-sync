#!/usr/bin/env python3
"""
下载项目核价群的报价图片和 Excel 文件
"""

import json
import subprocess
import os
from pathlib import Path

# 创建工作目录
DOWNLOAD_DIR = Path('/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/quotes_backup')
DOWNLOAD_DIR.mkdir(exist_ok=True)

print('📂 工作目录:', DOWNLOAD_DIR)

# 读取消息数据
with open('quotes_all.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

messages = data.get('result', {}).get('messages', [])

# 提取所有文件
files_found = []
images_found = []

for msg in messages:
    content = msg.get('content', '')
    create_time = msg.get('createTime', '')
    sender = msg.get('sender', '')
    
    # 检查是否是文件
    if '[文件]' in content:
        filename = content.replace('[文件]', '').strip()
        files_found.append({
            'time': create_time,
            'sender': sender,
            'filename': filename
        })
    
    # 检查是否是图片
    if '![图片](@' in content:
        # 提取图片 ID
        import re
        match = re.search(r'!\[图片\]\(@([^)]+)\)', content)
        if match:
            image_id = match.group(1)
            images_found.append({
                'time': create_time,
                'sender': sender,
                'image_id': image_id
            })

print(f'\n📊 统计:')
print(f'  - Excel 文件：{len(files_found)} 个')
print(f'  - 图片：{len(images_found)} 张')

# 保存文件清单
with open(DOWNLOAD_DIR / 'files_list.json', 'w', encoding='utf-8') as f:
    json.dump(files_found, f, ensure_ascii=False, indent=2)

with open(DOWNLOAD_DIR / 'images_list.json', 'w', encoding='utf-8') as f:
    json.dump(images_found, f, ensure_ascii=False, indent=2)

print(f'\n✅ 文件清单已保存到:')
print(f'  - {DOWNLOAD_DIR / "files_list.json"}')
print(f'  - {DOWNLOAD_DIR / "images_list.json"}')

print('\n⚠️  重要说明:')
print('钉钉群聊附件和图片的下载需要通过钉盘 API 或消息附件 API。')
print('当前 dws drive download 命令仅支持下载「我的文件」空间中的文件。')
print('')
print('建议方案:')
print('1. 手动在钉钉中打开项目核价群')
print('2. 进入群文件/相册查看历史附件')
print('3. 批量下载到本地备份')
print('')
print('或者，如果你知道这些文件已经上传到钉盘，我可以帮你从钉盘下载。')
