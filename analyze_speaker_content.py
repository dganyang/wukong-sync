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

print("=== 详细发言内容分析 ===\n")

for speaker, texts in speakers.items():
    all_text = ''.join(texts)
    print(f"\n{'='*80}")
    print(f"{speaker} (共{len(texts)}条发言，{len(all_text)}字)")
    print(f"{'='*80}")
    
    # 检查是否包含关键特征词
    keywords = ['乾润', '我们厂', '报价', '模具', '项目', '客户', '价格', '订单']
    found_keywords = [kw for kw in keywords if kw in all_text]
    
    print(f"关键特征词：{found_keywords}")
    print(f"\n完整发言内容：\n")
    for i, text in enumerate(texts, 1):
        print(f"{i}. {text}")
    print("\n")
