#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
乾润科技团队听记快速分析报告
洋哥专用版 - 标注所有同事声音并提取待办/协同/建议
"""

import json
import subprocess
from datetime import datetime
from collections import defaultdict

def run_shell(cmd):
    """执行 shell 命令"""
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=120)
    return result.stdout.strip()

def get_transcription(minutes_id):
    """获取听记转写"""
    cmd = f'dws minutes get transcription --id "{minutes_id}" --format json'
    output = run_shell(cmd)
    if output:
        try:
            return json.loads(output)
        except:
            pass
    return None

def categorize(text):
    """简单分类文本"""
    categories = []
    
    # 待办事项
    todo_kws = ["要", "需要", "得", "记得", "去", "处理", "安排", "准备", "联系", 
                "确认", "核实", "检查", "测试", "完成", "做好", "提交", "跟进", "负责"]
    if any(kw in text for kw in todo_kws) and len(text) > 8:
        categories.append("待办")
    
    # 协同事项
    collab_kws = ["一起", "配合", "协助", "帮忙", "对接", "沟通", "协调", "同步",
                  "讨论", "商量", "对齐", "反馈", "汇报", "你们", "我们", "大家"]
    if any(kw in text for kw in collab_kws) and len(text) > 8:
        categories.append("协同")
    
    # 优化建议
    optimize_kws = ["建议", "应该", "最好", "可以", "改进", "优化", "提升", "问题",
                    "注意", "避免", "不要", "下次", "以后", "如果", "可能"]
    if any(kw in text for kw in optimize_kws) and len(text) > 10:
        categories.append("建议")
    
    if not categories and len(text) > 15:
        categories.append("总结")
    
    return categories if categories else ["其他"]

def main():
    print("=" * 80)
    print("乾润科技团队听记智能分析 - 洋哥专享版")
    print("=" * 80)
    
    # 读取听记列表
    with open('/tmp/all_minutes_full.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    minutes_list = data.get('result', {}).get('itemList', [])
    print(f"\n共发现 {len(minutes_list)} 个听记\n")
    
    # 存储结果
    all_speakers = defaultdict(lambda: {
        "count": 0, "todos": [], "collabs": [], "suggestions": [], "summaries": []
    })
    
    meetings_info = []
    
    # 逐个处理
    for idx, m in enumerate(minutes_list, 1):
        title = m.get('title', '未知')
        mid = m.get('uuid', '')
        
        print(f"[{idx}/{len(minutes_list)}] {title}")
        
        trans = get_transcription(mid)
        if not trans:
            print("  ⚠ 无法获取")
            continue
        
        paragraphs = trans.get('result', {}).get('paragraphList', [])
        meeting_speakers = defaultdict(int)
        
        for p in paragraphs:
            speaker = p.get('nickName', '未知')
            text = p.get('paragraph', '').strip()
            
            if not text:
                continue
            
            all_speakers[speaker]["count"] += 1
            meeting_speakers[speaker] += 1
            
            cats = categorize(text)
            
            if "待办" in cats:
                all_speakers[speaker]["todos"].append(text)
            if "协同" in cats:
                all_speakers[speaker]["collabs"].append(text)
            if "建议" in cats:
                all_speakers[speaker]["suggestions"].append(text)
            if "总结" in cats:
                all_speakers[speaker]["summaries"].append(text)
        
        meetings_info.append({"title": title, "speakers": dict(meeting_speakers)})
        print(f"  ✓ {len(paragraphs)}段发言，{len(meeting_speakers)}人参与")
    
    # 生成报告
    report = []
    report.append("# 📊 乾润科技团队协作分析报告（洋哥专享版）\n\n")
    report.append(f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n")
    report.append("---\n\n")
    
    # 统计概览
    report.append("## 📈 团队发言统计\n\n")
    report.append("| 成员 | 发言次数 | 待办 | 协同 | 建议 |\n")
    report.append("|------|---------|-----|-----|------|\n")
    
    sorted_speakers = sorted(all_speakers.items(), key=lambda x: x[1]["count"], reverse=True)
    for speaker, data in sorted_speakers:
        report.append(f"| {speaker} | {data['count']} | {len(data['todos'])} | {len(data['collabs'])} | {len(data['suggestions'])} |\n")
    
    report.append("\n---\n\n")
    
    # 详细分析 - 重点标注洋哥提到的同事
    key_members = ["玲姐", "杨楠", "亚婷", "许敏", "黄师傅", "伟峰", "鹏程", "许洋", "洋哥"]
    
    report.append("## 👥 核心团队成员分析\n\n")
    
    for speaker, data in sorted_speakers:
        is_key = any(km in speaker for km in key_members)
        prefix = "🔹 " if is_key else ""
        
        report.append(f"\n### {prefix}{speaker}\n\n")
        report.append(f"- **发言**: {data['count']} 次\n")
        
        if data['todos']:
            report.append(f"\n**📋 待办事项** ({len(data['todos'])}项):\n")
            for i, t in enumerate(data['todos'][:5], 1):
                report.append(f"{i}. {t}\n")
            if len(data['todos']) > 5:
                report.append(f"...等 {len(data['todos'])-5} 项\n")
        
        if data['suggestions']:
            report.append(f"\n**💡 优化建议** ({len(data['suggestions'])}项):\n")
            for i, s in enumerate(data['suggestions'][:5], 1):
                report.append(f"{i}. {s}\n")
            if len(data['suggestions']) > 5:
                report.append(f"...等 {len(data['suggestions'])-5} 条\n")
        
        if data['collabs']:
            report.append(f"\n**🤝 协同事项** ({len(data['collabs'])}项):\n")
            for i, c in enumerate(data['collabs'][:3], 1):
                report.append(f"{i}. {c}\n")
        
        report.append("\n")
    
    # 会议参与
    report.append("---\n\n")
    report.append("## 📅 各会议参与情况\n\n")
    for meeting in meetings_info:
        report.append(f"**{meeting['title']}**\n")
        speakers_sorted = sorted(meeting['speakers'].items(), key=lambda x: x[1], reverse=True)
        for sp, cnt in speakers_sorted[:5]:
            report.append(f"- {sp}: {cnt} 次\n")
        report.append("\n")
    
    # 总待办
    report.append("---\n\n")
    report.append("## 🎯 团队待办汇总（按发言人）\n\n")
    for speaker, data in sorted_speakers:
        if data['todos']:
            report.append(f"**{speaker}**:\n")
            for t in data['todos'][:3]:
                report.append(f"- {t}\n")
            report.append("\n")
    
    # 保存
    with open('/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/team_report_yangge.md', 'w', encoding='utf-8') as f:
        f.write("".join(report))
    
    print("\n" + "=" * 80)
    print("✅ 分析完成！")
    print("=" * 80)
    print(f"\n📄 报告已保存：team_report_yangge.md")
    print(f"👥 共分析 {len(all_speakers)} 位发言人")
    print(f"📅 共分析 {len(meetings_info)} 场会议")
    
    print("\n【核心团队成员】")
    for speaker, data in sorted_speakers:
        if any(km in speaker for km in key_members):
            print(f"  ✓ {speaker}: {data['count']} 次发言")

if __name__ == "__main__":
    main()
