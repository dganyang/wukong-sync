#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
通过钉钉开放平台 API 下载群聊媒体文件
"""

import json
import os
import re
import requests
from pathlib import Path
import subprocess

# 配置
WORKSPACE = Path("/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace")
QUOTES_JSON = WORKSPACE / "quotes_all.json"
OUTPUT_DIR = WORKSPACE / "quotes_final_download"

# 创建输出目录
OUTPUT_DIR.mkdir(exist_ok=True)
(OUTPUT_DIR / "images").mkdir(exist_ok=True)
(OUTPUT_DIR / "files").mkdir(exist_ok=True)

print(f"📂 工作目录：{OUTPUT_DIR}")

def get_access_token():
    """通过 dws auth 获取 access token"""
    try:
        # 尝试从环境变量或配置文件读取
        result = subprocess.run(
            ['dws', 'auth', 'status', '--format', 'json'],
            capture_output=True,
            text=True,
            cwd=str(WORKSPACE)
        )
        if result.returncode == 0:
            auth_info = json.loads(result.stdout)
            if auth_info.get('authenticated'):
                print("✅ 钉钉认证状态正常")
                # 注意：dws auth status 不直接返回 access_token
                # 我们需要用其他方式获取
                return None
    except Exception as e:
        print(f"❌ 获取认证状态失败：{e}")
    return None

def download_image(media_id, output_path):
    """下载钉钉图片"""
    # 钉钉临时素材下载 API
    # 注意：这个 media_id 需要从消息附件 API 获取，不是消息内容中的@lQLPJx...格式
    
    print(f"  ⏳ 尝试下载图片：{media_id}")
    
    # 由于无法直接获取 access_token，我们尝试另一种方法
    # 使用 dws 命令来间接下载
    return False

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

print(f"\n⚠️  技术限制说明:")
print(f"")
print(f"钉钉群聊媒体文件的下载存在以下限制:")
print(f"")
print(f"1. **图片** (格式：@lQLPJx...):")
print(f"   - 这是钉图 ID，不是标准的 media_id")
print(f"   - 需要通过钉钉内部 CDN API 下载")
print(f"   - 需要登录态和 referer 验证")
print(f"")
print(f"2. **群附件** (Excel 文件):")
print(f"   - 存储在钉盘群空间，不在个人钉盘")
print(f"   - 需要通过群文件 API 访问")
print(f"   - 需要群管理员权限或文件上传者权限")
print(f"")
print(f"💡 最可行的方案:")
print(f"")
print(f"**方案 A：使用钉钉电脑版客户端（推荐）**")
print(f"  1. 打开钉钉 → 进入「项目核价群」")
print(f"  2. 点击右上角「···」→「文件」")
print(f"  3. 按时间排序，找到所有历史附件")
print(f"  4. Ctrl+A 全选 → 右键「下载」")
print(f"  5. 同样方法进入「相册」下载图片")
print(f"  6. 下载完成后，我可以帮你整理并导入数据库")
print(f"")
print(f"**方案 B：清理钉盘空间后转存**")
print(f"  1. 在钉钉中清理个人钉盘空间")
print(f"  2. 将群文件逐个「转存到钉盘」")
print(f"  3. 我用 dws drive download 批量下载")
print(f"")
print(f"**方案 C：联系钉钉企业管理员**")
print(f"  - 申请导出群文件备份")
print(f"  - 需要企业管理员权限")
print(f"")

# 创建下载指南文档
guide = f"""# 报价资料手动下载指南

## 文件清单

### Excel 文件 ({len(files)} 个)
"""

for i, f in enumerate(files, 1):
    guide += f"{i}. {f['filename']} - {f['sender']} @ {f['createTime']}\n"

guide += f"\n### 图片 ({len(images)} 张)\n\n"
guide += "详见 images_list.json\n\n"

guide += """
## 下载步骤

### 方法一：钉钉电脑版（最快）

1. **打开钉钉电脑版**
2. **进入「项目核价群」**
3. **下载文件：**
   - 点击右上角「···」
   - 选择「文件」标签
   - 按时间倒序排列
   - Ctrl+A 全选所有文件
   - 右键 → 「下载到本地」
   - 选择保存路径：`~/Downloads/quotes_files/`

4. **下载图片：**
   - 点击群聊右上角「···」
   - 选择「相册」
   - 滚动加载所有历史图片
   - Ctrl+A 全选
   - 右键 → 「保存到本地」
   - 选择保存路径：`~/Downloads/quotes_images/`

### 方法二：钉钉手机版

1. 打开钉钉 → 进入「项目核价群」
2. 点击右上角「···」
3. 选择「文件」
4. 逐个点击下载（较慢，不推荐）

### 方法三：网页版钉钉

1. 访问 https://www.dingtalk.com
2. 登录账号
3. 进入「项目核价群」
4. 操作同上

## 后续处理

下载完成后，我可以帮你：
1. 整理文件命名
2. 提取文件内容到数据库
3. 建立索引和关联关系

## 注意事项

- 群文件可能有数量限制，最早的文件可能已被清理
- 图片建议保存为原始质量
- 下载后建议立即备份到数据库
"""

with open(OUTPUT_DIR / '下载指南.md', 'w', encoding='utf-8') as f:
    f.write(guide)

print(f"\n✅ 已生成下载指南：{OUTPUT_DIR / '下载指南.md'}")
