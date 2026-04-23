#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
下载钉钉群聊中的图片和附件
"""

import json
import os
import re
import requests
from pathlib import Path

# 配置
WORKSPACE = Path("/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace")
QUOTES_JSON = WORKSPACE / "quotes_all.json"
OUTPUT_DIR = WORKSPACE / "quotes_download"

# 创建输出目录
OUTPUT_DIR.mkdir(exist_ok=True)
(OUTPUT_DIR / "images").mkdir(exist_ok=True)
(OUTPUT_DIR / "files").mkdir(exist_ok=True)

print(f"📂 工作目录：{OUTPUT_DIR}")

# 加载消息数据
with open(QUOTES_JSON, 'r', encoding='utf-8') as f:
    data = json.load(f)

messages = data.get('result', {}).get('messages', [])

# 提取图片和文件
images = []
files = []

for msg in messages:
    content = msg.get('content', '')
    
    # 提取图片 ID (格式：@lQLPJx...)
    image_matches = re.findall(r'!\[图片\]\(@([^)]+)\)', content)
    for img_id in image_matches:
        images.append({
            'media_id': img_id,
            'createTime': msg.get('createTime', ''),
            'sender': msg.get('sender', '')
        })
    
    # 提取文件名 (格式：[文件] xxx.xls)
    file_matches = re.findall(r'\[文件\]\s+([^\n]+)', content)
    for filename in file_matches:
        files.append({
            'filename': filename.strip(),
            'createTime': msg.get('createTime', ''),
            'sender': msg.get('sender', '')
        })

print(f"\n📊 统计:")
print(f"  - 图片：{len(images)} 张")
print(f"  - 文件：{len(files)} 个")

# 保存清单
with open(OUTPUT_DIR / 'images_list.json', 'w', encoding='utf-8') as f:
    json.dump(images, f, ensure_ascii=False, indent=2)

with open(OUTPUT_DIR / 'files_list.json', 'w', encoding='utf-8') as f:
    json.dump(files, f, ensure_ascii=False, indent=2)

print(f"\n✅ 清单已保存:")
print(f"  - {OUTPUT_DIR / 'images_list.json'}")
print(f"  - {OUTPUT_DIR / 'files_list.json'}")

# 说明
print(f"\n⚠️  重要说明:")
print(f"钉钉群聊媒体文件的下载需要通过以下 API:")
print(f"  1. 图片：https://oapi.dingtalk.com/media/get (需要 access_token)")
print(f"  2. 文件：需要通过钉盘 API 或消息附件 API")
print(f"\n当前 dws 命令没有直接提供媒体下载功能。")
print(f"\n建议方案:")
print(f"  1. 使用钉钉开放平台 API 自行下载")
print(f"  2. 在钉钉客户端手动保存到本地")
print(f"  3. 先转存到钉盘（如果还有空间），再用 dws drive download 下载")
