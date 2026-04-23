#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
查找缺失的团队成员（玲姐、丁亚婷、许敏）在哪些听记中发言
"""

import json
import subprocess

def run_dws_command(command):
    result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=60)
    if result.returncode == 0:
        try:
            return json.loads(result.stdout)
        except:
            return None
    return None

# 查找这些关键词
TARGET_MEMBERS = ["玲姐", "丁亚婷", "亚婷", "许敏"]

data = run_dws_command("dws minutes list all --max 100 --format json")
if not data or 'result' not in data:
    print("❌ 无法获取听记列表")
    exit(1)

minutes_list = data['result']['itemList']
print(f"共检查 {len(minutes_list)} 个听记\n")

for idx, minute in enumerate(minutes_list, 1):
    uuid = minute.get('uuid', '')
    title = minute.get('title', '')
    
    # 跳过培训课程
    if any(kw in title for kw in ["课堂授课", "培训", "视频课"]):
        continue
    
    # 获取详情
    detail = run_dws_command(f"dws minutes get transcription --id {uuid} --format json")
    if not detail or 'result' not in detail:
        continue
    
    transcription = detail['result']
    
    # 检查是否有目标成员
    found_members = []
    for paragraph in transcription.get('paragraphList', []):
        speaker_name = paragraph.get('nickName', '')
        for target in TARGET_MEMBERS:
            if target in speaker_name and target not in found_members:
                found_members.append(target)
    
    if found_members:
        print(f"[{idx}] {title}")
        print(f"   📍 发现：{', '.join(found_members)}")
        
        # 显示发言人分布
        speaker_count = {}
        for paragraph in transcription.get('paragraphList', []):
            speaker = paragraph.get('nickName', '未知')
            speaker_count[speaker] = speaker_count.get(speaker, 0) + 1
        
        print(f"   📊 发言人分布:")
        for speaker, count in sorted(speaker_count.items(), key=lambda x: -x[1])[:5]:
            print(f"      - {speaker}: {count} 段发言")
        print()
