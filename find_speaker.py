#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
查找特定内容的实际发言人
"""

import json
import subprocess
from collections import defaultdict

def run_dws_command(command):
    result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=60)
    if result.returncode == 0:
        return json.loads(result.stdout)
    return None

# 目标关键词（用于识别培训内容）
TARGET_KEYWORDS = ["九十分", "文案", "修仙", "化神", "产品思维", "第一性原理", "视频课"]

print("="*80)
print("查找培训内容的实际发言人")
print("="*80)

data = run_dws_command("dws minutes list all --max 100 --format json")
if not data or 'result' not in data:
    print("❌ 无法获取听记列表")
    exit(1)

minutes_list = data['result']['itemList'][:20]
print(f"\n共发现 {len(minutes_list)} 个听记\n")

found_content = []

for idx, minute in enumerate(minutes_list, 1):
    uuid = minute.get('uuid', '')
    title = minute.get('title', '')
    
    # 检查标题是否包含培训相关关键词
    is_training = any(kw in title for kw in ["视频课", "培训", "课程", "修仙", "文案", "商业项目"])
    
    if is_training:
        print(f"[{idx}] {title}")
        found_content.append(title)
    
    # 获取详细内容
    detail = run_dws_command(f"dws minutes get transcription --id {uuid} --format json")
    if not detail or 'result' not in detail:
        continue
    
    paragraph_list = detail['result'].get('paragraphList', [])
    if not paragraph_list:
        continue
    
    # 统计每个发言人的内容
    speaker_stats = defaultdict(lambda: {"count": 0, "texts": [], "has_training_content": False})
    
    for para in paragraph_list:
        speaker_name = para.get('speakerDisplay', {}).get('nickName', '')
        paragraph_text = para.get('paragraph', '')
        
        if speaker_name and paragraph_text:
            speaker_stats[speaker_name]["count"] += 1
            speaker_stats[speaker_name]["texts"].append(paragraph_text)
            
            # 检查是否包含培训内容
            if any(kw in paragraph_text for kw in TARGET_KEYWORDS):
                speaker_stats[speaker_name]["has_training_content"] = True
    
    # 如果这个听记包含培训内容，显示发言人统计
    if any(s["has_training_content"] for s in speaker_stats.values()):
        print(f"  📍 发言人分布:")
        for name, stats in speaker_stats.items():
            if stats["has_training_content"]:
                print(f"    - {name}: {stats['count']}段发言 ⭐ 包含培训内容")
                # 显示匹配的内容片段
                for text in stats["texts"][:3]:
                    if any(kw in text for kw in TARGET_KEYWORDS):
                        print(f"      → \"{text[:50]}...\"")
        print()

if not found_content:
    print("\n⚠️ 未在听记标题中找到明显的培训课程文档")
    print("可能这些内容被错误地归类到某个内部会议听记中了")

print("\n" + "="*80)
