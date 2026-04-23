#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
乾润科技团队听记智能分析 v7 - 洋哥专享版
精确识别所有团队成员发言并提取待办事项

身份映射规则：
- 展会筹备与营销系统搭建：发言人 4 = 杨楠
- 覆膜行业挑战与经营策略：发言人 1 = 汪修超，发言人 3 = 玲姐
- 报价策略与客户结构优化：发言人 2 = 亚婷
"""

import json
import subprocess
from datetime import datetime
from collections import defaultdict

# 身份映射配置
SPEAKER_MAPPING = {
    "展会筹备": {"发言人 4": "杨楠"},
    "覆膜行业": {"发言人 1": "汪修超", "发言人 3": "玲姐"},
    "报价策略": {"发言人 2": "亚婷"},
}

GLOBAL_SPEAKER_MAP = {
    "发言人 1": "许洋",
    "许洋": "许洋",
    "洋哥": "许洋",
}


def run_dws_command(command):
    result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=60)
    if result.returncode == 0:
        return json.loads(result.stdout)
    return None


def map_speaker_name(original_speaker, meeting_title):
    if original_speaker in GLOBAL_SPEAKER_MAP:
        return GLOBAL_SPEAKER_MAP[original_speaker]
    
    for keyword, mapping in SPEAKER_MAPPING.items():
        if keyword in meeting_title and original_speaker in mapping:
            return mapping[original_speaker]
    
    return original_speaker


def extract_items(texts):
    todos = []
    suggestions = []
    collaborations = []
    
    for text in texts:
        text = text.strip()
        if len(text) < 10:
            continue
        
        is_todo = any(kw in text for kw in ["要", "需要", "得", "必须"]) and any(v in text for v in ["做", "搞", "处理", "安排", "联系", "记录", "测试"])
        is_suggestion = any(kw in text for kw in ["可以", "应该", "最好", "建议"])
        is_collab = any(kw in text for kw in ["跟", "和", "对接", "配合", "协同"])
        
        if is_todo:
            todos.append(text)
        elif is_suggestion:
            suggestions.append(text)
        elif is_collab:
            collaborations.append(text)
    
    return todos[:10], suggestions[:5], collaborations[:5]


def analyze_minutes():
    data = run_dws_command("dws minutes list all --max 100 --format json")
    if not data or 'result' not in data:
        print("❌ 无法获取听记列表")
        return
    
    minutes_list = data['result']['itemList'][:10]
    print(f"\n共发现 {len(minutes_list)} 个听记\n")
    
    all_speakers = defaultdict(lambda: {"original": "", "count": 0, "todos": [], "suggestions": [], "collaborations": [], "meetings": set(), "texts": []})
    meeting_participants = {}
    
    for idx, minute in enumerate(minutes_list, 1):
        uuid = minute.get('uuid', '')
        title = minute.get('title', '')
        
        print(f"[{idx}/10] {title}")
        
        detail = run_dws_command(f"dws minutes get transcription --id {uuid} --format json")
        if not detail or 'result' not in detail:
            print(f"  ⚠️ 无法获取详细内容")
            continue
        
        paragraph_list = detail['result'].get('paragraphList', [])
        if not paragraph_list:
            print(f"  ⚠️ 没有发言数据")
            continue
        
        speaker_stats = defaultdict(lambda: {"count": 0, "texts": []})
        for para in paragraph_list:
            speaker_name = para.get('speakerDisplay', {}).get('nickName', '')
            paragraph_text = para.get('paragraph', '')
            if speaker_name and paragraph_text:
                speaker_stats[speaker_name]["count"] += 1
                speaker_stats[speaker_name]["texts"].append(paragraph_text)
        
        total = sum(s["count"] for s in speaker_stats.values())
        print(f"  ✓ {total}段发言，{len(speaker_stats)}人参与")
        
        meeting_participants[title] = []
        
        for original_name, stats in speaker_stats.items():
            mapped_name = map_speaker_name(original_name, title)
            if mapped_name not in meeting_participants[title]:
                meeting_participants[title].append(mapped_name)
            
            texts = stats["texts"]
            if mapped_name not in all_speakers:
                all_speakers[mapped_name] = {"original": original_name, "count": 0, "todos": [], "suggestions": [], "collaborations": [], "meetings": set(), "texts": []}
            
            all_speakers[mapped_name]["count"] += len(texts)
            all_speakers[mapped_name]["meetings"].add(title)
            all_speakers[mapped_name]["texts"].extend(texts)
            
            if texts:
                todos, suggestions, collaborations = extract_items(texts)
                all_speakers[mapped_name]["todos"].extend(todos)
                all_speakers[mapped_name]["suggestions"].extend(suggestions)
                all_speakers[mapped_name]["collaborations"].extend(collaborations)
    
    generate_report(all_speakers, meeting_participants)


def generate_report(all_speakers, meeting_participants):
    sorted_speakers = sorted(all_speakers.items(), key=lambda x: x[1]["count"], reverse=True)
    
    report = ["# 📊 乾润科技团队协作分析报告（v7 增强版）", "", f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M')}", ""]
    report.append("**说明**: 已应用最新身份映射规则")
    report.append("- 展会筹备与营销系统搭建：发言人 4 = 杨楠")
    report.append("- 覆膜行业挑战与经营策略：发言人 1 = 汪修超，发言人 3 = 玲姐")
    report.append("- 报价策略与客户结构优化：发言人 2 = 亚婷")
    report.append("")
    report.append("---")
    report.append("")
    
    report.append("## 📈 团队发言统计")
    report.append("")
    report.append("| 成员 | 角色 | 发言次数 | 会议数 |")
    report.append("|------|------|---------|--------|")
    
    for name, data in sorted_speakers:
        role = "老板/总经理" if name == "许洋" else "技术负责人" if name == "杨楠" else "财务" if name == "玲姐" else "生产主管" if "师傅" in name else "同事"
        report.append(f"| {name} | {role} | {data['count']} | {len(data['meetings'])} |")
    
    report.append("")
    report.append("---")
    report.append("")
    report.append("## 👥 核心团队成员详细分析")
    report.append("")
    
    for name, data in sorted_speakers:
        if data["count"] < 3:
            continue
        
        report.append(f"\n### 🔹 {name}\n")
        report.append(f"- **发言次数**: {data['count']} 次\n")
        report.append(f"- **参与会议**: {len(data['meetings'])} 场\n")
        
        if data["todos"]:
            report.append(f"\n**📋 待办事项** ({len(data['todos'])}项):\n")
            for i, todo in enumerate(data["todos"][:5], 1):
                report.append(f"{i}. {todo}\n")
            if len(data["todos"]) > 5:
                report.append(f"... 还有 {len(data['todos']) - 5} 项\n")
        
        if data["suggestions"]:
            report.append(f"\n**💡 优化建议** ({len(data['suggestions'])}条):\n")
            for i, sug in enumerate(data["suggestions"][:3], 1):
                report.append(f"{i}. {sug}\n")
        
        if data["collaborations"]:
            report.append(f"\n**🤝 协同事项** ({len(data['collaborations'])}项):\n")
            for i, col in enumerate(data["collaborations"][:3], 1):
                report.append(f"{i}. {col}\n")
        
        report.append("\n---\n")
    
    report_path = "team_report_v7.md"
    with open(report_path, "w", encoding="utf-8") as f:
        f.write("\n".join(report))
    
    print(f"\n{'='*80}")
    print(f"✅ 分析完成！报告已保存：{report_path}")
    print(f"{'='*80}\n")
    print(f"👥 共识别 {len(sorted_speakers)} 位发言人")
    
    core_members = ["许洋", "杨楠", "汪修超", "玲姐", "亚婷", "黄师傅", "伟峰", "鹏程"]
    print("\n【核心团队成员统计】")
    for name in core_members:
        if name in all_speakers:
            print(f"  ✓ {name}: {all_speakers[name]['count']} 次发言")


if __name__ == "__main__":
    print("="*80)
    print("乾润科技团队听记智能分析 v7 - 洋哥专享版")
    print("="*80)
    analyze_minutes()
