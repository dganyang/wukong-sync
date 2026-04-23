#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
构建完整的发言人映射规则库
分析所有听记文档，识别团队成员并建立映射关系
"""

import json
import subprocess
from collections import defaultdict

def run_dws_command(command):
    result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=60)
    if result.returncode == 0:
        try:
            return json.loads(result.stdout)
        except:
            return None
    return None

# 已知团队成员名单
TEAM_MEMBERS = {
    "许洋": ["许洋", "洋哥"],
    "郭鹏程": ["郭鹏程", "鹏程"],
    "汪修超": ["汪修超"],
    "黄海健": ["黄海健", "黄师傅"],
    "林伟峰": ["林伟峰", "伟峰"],
    "杨楠": ["杨楠"],
    "丁亚婷": ["丁亚婷", "亚婷"],
    "玲姐": ["玲姐"],
    "许敏": ["许敏"],
}

# 需要排除的非工作会议关键词
EXCLUDE_KEYWORDS = ["课堂授课", "培训", "视频课", "修仙", "文案"]

def analyze_all_minutes():
    """分析所有听记，建立发言人映射"""
    data = run_dws_command("dws minutes list all --max 100 --format json")
    if not data or 'result' not in data:
        print("❌ 无法获取听记列表")
        return
    
    minutes_list = data['result']['itemList']
    print(f"共发现 {len(minutes_list)} 个听记\n")
    
    # 映射规则库
    document_maps = {}
    
    for idx, minute in enumerate(minutes_list, 1):
        uuid = minute.get('uuid', '')
        title = minute.get('title', '')
        
        # 跳过非工作会议
        if any(kw in title for kw in EXCLUDE_KEYWORDS):
            continue
        
        # 获取听记详情
        detail = run_dws_command(f"dws minutes get transcription --id {uuid} --format json")
        if not detail or 'result' not in detail:
            continue
        
        transcription = detail['result']
        speakers_data = transcription.get('speakers', [])
        
        # 分析这个文档的发言人
        speaker_texts = defaultdict(list)
        for item in transcription.get('items', []):
            speaker_id = item.get('speakerId', '')
            text = item.get('text', '')
            if speaker_id and text:
                speaker_texts[speaker_id].append(text)
        
        # 尝试识别每个发言人
        doc_mapping = {}
        for speaker_id, texts in speaker_texts.items():
            # 合并前 5 段发言用于识别
            sample_text = " ".join(texts[:5])
            
            # 查找是否有成员名字被提及
            identified_member = None
            for member_name, aliases in TEAM_MEMBERS.items():
                for alias in aliases:
                    # 检查是否有其他人称呼这个名字
                    if any(alias in t for t in texts[:10]):
                        identified_member = member_name
                        break
                    # 检查发言人是否自称
                    if f"我是{alias}" in sample_text or f"我叫{alias}" in sample_text:
                        identified_member = member_name
                        break
                if identified_member:
                    break
            
            if identified_member:
                doc_mapping[speaker_id] = identified_member
                print(f"[{idx}] {title}: {speaker_id} → {identified_member}")
        
        if doc_mapping:
            document_maps[title] = doc_mapping
    
    # 输出映射规则
    print("\n" + "="*80)
    print("📋 建议的 DOCUMENT_SPECIFIC_MAPS 配置：")
    print("="*80)
    print("\nDOCUMENT_SPECIFIC_MAPS = {")
    for doc_title, mapping in document_maps.items():
        # 简化标题作为 key
        short_title = doc_title.split(":")[-1].strip()[:20]
        mapping_str = ", ".join([f'"{k}": "{v}"' for k, v in mapping.items()])
        print(f'    "{short_title}": {{{mapping_str}}},')
    print("}")
    
    return document_maps

if __name__ == "__main__":
    analyze_all_minutes()
