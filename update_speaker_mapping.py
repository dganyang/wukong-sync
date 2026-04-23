#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
更新发言人身份映射 - 洋哥专享版 v4

根据最新提供的信息：
1. 展会筹备与营销系统搭建文档 → 发言人 4 = 杨楠
2. 覆膜行业挑战与经营策略文档 → 发言人 1 = 汪修超，发言人 3 = 玲姐
3. 报价策略与客户结构优化会议文档 → 发言人 2 = 亚婷
"""

import json
import subprocess
import re
from datetime import datetime

# 目标同事列表
TARGET_COLLEAGUES = ["玲姐", "杨楠", "亚婷", "许敏", "黄师傅", "伟峰", "鹏程", "汪修超"]

# 新增身份映射规则（基于文档标题和发言内容）
SPEAKER_MAPPING_RULES = {
    # 规则 1: 展会筹备与营销系统搭建 → 发言人 4 = 杨楠
    "展会": {"发言人 4": "杨楠"},
    
    # 规则 2: 覆膜行业挑战与经营策略 → 发言人 1 = 汪修超，发言人 3 = 玲姐
    "覆膜": {"发言人 1": "汪修超", "发言人 3": "玲姐"},
    
    # 规则 3: 报价策略与客户结构优化 → 发言人 2 = 亚婷
    "报价策略": {"发言人 2": "亚婷"},
}

# 智能识别关键词（用于从发言内容识别人物）
IDENTITY_KEYWORDS = {
    "玲姐": ["阿玲", "玲姐", "财务", "记录", "账"],
    "杨楠": ["杨楠", "技术", "测试", "车型", "仪表", "屏幕"],
    "亚婷": ["亚婷", "丁亚婷", "客服", "客户", "报价"],
    "许敏": ["许敏", "小敏"],
    "黄师傅": ["黄师傅", "老黄", "师傅", "模具", "生产", "涂油墨", "烤箱"],
    "伟峰": ["伟峰", "林伟峰", "项目经理"],
    "鹏程": ["鹏程", "AI", "视频", "token", "模型", "底层逻辑"],
    "汪修超": ["汪修超", "汪总", "覆膜", "行业", "经营"],
    "许洋": ["许洋", "洋哥", "老板", "总经理", "我", "我们"],
    "李总": ["李总", "李工"],
    "蔡龙": ["蔡龙"],
}

def get_minutes_list():
    """获取听记列表"""
    cmd = [
        "dws", "minutes", "list", "all", "--max", "100", "--format", "json"
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode == 0:
        data = json.loads(result.stdout)
        return data.get("result", {}).get("itemList", [])
    else:
        print(f"❌ 获取听记列表失败：{result.stderr}")
        return []

def get_transcription(minutes_id):
    """获取听记转写内容"""
    cmd = [
        "dws", "minutes", "get", "transcription",
        "--id", minutes_id,
        "--format", "json"
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode == 0:
        try:
            data = json.loads(result.stdout)
            return data.get("result", {}).get("paragraphList", [])
        except:
            return []
    return []

def identify_speaker_from_content(text, speaker_name):
    """根据发言内容识别说话人身份"""
    for name, keywords in IDENTITY_KEYWORDS.items():
        for keyword in keywords:
            if keyword in text:
                return name
    return speaker_name

def apply_document_specific_mapping(title, speaker_name):
    """应用特定文档的身份映射规则"""
    for keyword, mapping in SPEAKER_MAPPING_RULES.items():
        if keyword in title:
            if speaker_name in mapping:
                return mapping[speaker_name]
    return None

def analyze_all_minutes():
    """分析所有听记并应用新的身份映射"""
    print("=" * 80)
    print("乾润科技团队听记智能分析 v4 - 洋哥专享版")
    print("=" * 80)
    print()
    
    minutes_list = get_minutes_list()
    print(f"共发现 {len(minutes_list)} 个听记\n")
    
    # 存储所有发言人数据
    all_speakers = {}
    meeting_participants = {}
    
    for i, minutes in enumerate(minutes_list, 1):
        minutes_id = minutes.get("uuid", "")
        title = minutes.get("title", "无标题")
        
        print(f"[{i}/{len(minutes_list)}] {title}")
        
        paragraphs = get_transcription(minutes_id)
        if not paragraphs:
            print(f"  ⚠ 无法获取详情\n")
            continue
        
        # 统计每个发言人的内容
        speakers_in_meeting = {}
        for p in paragraphs:
            original_speaker = p.get("nickName", "Unknown")
            text = p.get("paragraph", "")
            
            # 步骤 1: 应用文档特定映射规则
            mapped_name = apply_document_specific_mapping(title, original_speaker)
            
            # 步骤 2: 如果没有文档特定规则，使用内容识别
            if not mapped_name:
                mapped_name = identify_speaker_from_content(text, original_speaker)
            
            # 步骤 3: 如果还是没识别出来，保持原名
            if not mapped_name:
                mapped_name = original_speaker
            
            # 存储数据
            if mapped_name not in speakers_in_meeting:
                speakers_in_meeting[mapped_name] = {
                    "original": original_speaker,
                    "count": 0,
                    "todos": [],
                    "suggestions": [],
                    "collaborations": [],
                    "texts": []
                }
            
            speakers_in_meeting[mapped_name]["count"] += 1
            speakers_in_meeting[mapped_name]["texts"].append(text)
            
            # 全局统计
            if mapped_name not in all_speakers:
                all_speakers[mapped_name] = {
                    "original": original_speaker,
                    "count": 0,
                    "todos": [],
                    "suggestions": [],
                    "collaborations": [],
                    "meetings": set(),
                    "texts": []
                }
            
            all_speakers[mapped_name]["count"] += 1
            all_speakers[mapped_name]["meetings"].add(title)
            all_speakers[mapped_name]["texts"].append(text)
        
        meeting_participants[title] = speakers_in_meeting
        print(f"  ✓ {len(paragraphs)}段发言，{len(speakers_in_meeting)}人参与\n")
    
    # 生成报告
    generate_report(all_speakers, meeting_participants, len(minutes_list))
    
    return all_speakers

def extract_todos_and_suggestions(texts):
    """从发言中提取待办事项和建议"""
    todos = []
    suggestions = []
    collaborations = []
    
    todo_keywords = ["要", "需要", "必须", "得", "应该", "记得", "去搞", "去做", "搞定"]
    suggestion_keywords = ["建议", "可以", "最好", "我觉得", "我认为", "问题是", "不合理", "改进"]
    collab_keywords = ["对接", "配合", "一起", "协同", "你...我...", "我们", "大家"]
    
    for text in texts[:50]:  # 限制处理数量
        text_short = text.strip()
        if len(text_short) < 5:
            continue
        
        # 判断是否为待办
        is_todo = any(kw in text_short for kw in todo_keywords)
        # 判断是否为建议
        is_suggestion = any(kw in text_short for kw in suggestion_keywords)
        # 判断是否为协同
        is_collab = any(kw in text_short for kw in collab_keywords)
        
        if is_todo:
            todos.append(text_short)
        elif is_suggestion:
            suggestions.append(text_short)
        elif is_collab:
            collaborations.append(text_short)
    
    return todos, suggestions, collaborations

def generate_report(all_speakers, meeting_participants, total_meetings):
    """生成 Markdown 报告"""
    report = []
    report.append("# 📊 乾润科技团队协作分析报告（v4 增强版）")
    report.append("")
    report.append("**生成时间**: " + datetime.now().strftime("%Y-%m-%d %H:%M"))
    report.append("")
    report.append("**说明**: 已应用最新身份映射规则")
    report.append("- 展会筹备与营销系统搭建：发言人 4 = 杨楠")
    report.append("- 覆膜行业挑战与经营策略：发言人 1 = 汪修超，发言人 3 = 玲姐")
    report.append("- 报价策略与客户结构优化：发言人 2 = 亚婷")
    report.append("")
    report.append("---")
    report.append("")
    
    # 团队发言统计
    report.append("## 📈 团队发言统计")
    report.append("")
    report.append("| 成员 | 角色 | 发言次数 | 会议数 |")
    report.append("|------|------|---------|--------|")
    
    # 按发言次数排序
    sorted_speakers = sorted(all_speakers.items(), key=lambda x: x[1]["count"], reverse=True)
    
    for name, data in sorted_speakers:
        role = get_role(name)
        report.append(f"| {name} | {role} | {data['count']} | {len(data['meetings'])} |")
    
    report.append("")
    report.append("---")
    report.append("")
    
    # 核心团队成员详细分析
    report.append("## 👥 核心团队成员详细分析")
    report.append("")
    
    target_members = ["许洋", "汪修超", "杨楠", "亚婷", "玲姐", "黄师傅", "伟峰", "鹏程", "许敏"]
    
    for member in target_members:
        if member not in all_speakers:
            continue
        
        data = all_speakers[member]
        report.append(f"\n### 🔹 {member} ({get_role(member)})\n")
        report.append(f"- **发言次数**: {data['count']} 次\n")
        report.append(f"- **参与会议**: {len(data['meetings'])} 场\n")
        
        # 提取待办、建议、协同
        todos, suggestions, collaborations = extract_todos_and_suggestions(data["texts"])
        
        if todos:
            report.append(f"**📋 待办事项** ({len(todos)}项):\n")
            for j, todo in enumerate(todos[:5], 1):
                report.append(f"{j}. {todo}\n")
            if len(todos) > 5:
                report.append(f"... 还有 {len(todos) - 5} 项\n")
            report.append("\n")
        
        if suggestions:
            report.append(f"**💡 优化建议** ({len(suggestions)}条):\n")
            for j, sug in enumerate(suggestions[:5], 1):
                report.append(f"{j}. {sug}\n")
            if len(suggestions) > 5:
                report.append(f"... 还有 {len(suggestions) - 5} 条\n")
            report.append("\n")
        
        if collaborations:
            report.append(f"**🤝 协同事项** ({len(collaborations)}项):\n")
            for j, collab in enumerate(collaborations[:3], 1):
                report.append(f"{j}. {collab}\n")
            report.append("\n")
        
        report.append("---\n")
    
    # 保存报告
    report_path = "/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/team_report_v4.md"
    with open(report_path, "w") as f:
        f.write("\n".join(report))
    
    print("=" * 80)
    print("✅ 分析完成！")
    print("=" * 80)
    print(f"\n📄 报告已保存：team_report_v4.md")
    print(f"👥 共识别 {len(all_speakers)} 位发言人")
    print(f"📅 共分析 {total_meetings} 场会议")
    print(f"\n【核心团队成员统计】")
    
    for member in target_members:
        if member in all_speakers:
            data = all_speakers[member]
            print(f"  ✓ {member}: {data['count']} 次发言")

def get_role(name):
    """获取角色描述"""
    roles = {
        "许洋": "老板/总经理",
        "汪修超": "行业专家/顾问",
        "杨楠": "技术负责人",
        "亚婷": "客服/销售",
        "玲姐": "财务",
        "黄师傅": "生产主管",
        "伟峰": "项目经理",
        "鹏程": "技术/AI",
        "许敏": "员工",
        "李总": "高管",
        "蔡龙": "员工",
    }
    return roles.get(name, "同事")

if __name__ == "__main__":
    analyze_all_minutes()
