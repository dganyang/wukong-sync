#!/usr/bin/env python3
import json

# 读取转写数据
with open('/tmp/transcript_0331.json', 'r') as f:
    data = json.load(f)

paragraphs = data.get('result', {}).get('paragraphList', [])

# 统计每个发言人的发言内容
speakers = {}
for p in paragraphs:
    speaker = p.get('nickName', 'Unknown')
    text = p.get('paragraph', '')
    if speaker not in speakers:
        speakers[speaker] = []
    speakers[speaker].append(text)

print("=== 发言人统计 ===")
for speaker, texts in speakers.items():
    print(f"\n{speaker}: {len(texts)} 条发言")
    # 显示前 3 条发言用于识别
    for i, text in enumerate(texts[:3], 1):
        print(f"  {i}. {text[:50]}...")
