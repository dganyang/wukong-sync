#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
乾润科技团队听记智能分析 v6 - 洋哥专享版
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

# 身份映射配置：文档标题关键词 -> (发言人编号 -> 真实姓名)
SPEAKER_MAPPING = {
    "展会筹备": {"发言人 4": "杨楠"},
    "覆膜行业": {"发言人 1": "汪修超", "发言人 3": "玲姐"},
    "报价策略": {"发言人 2": "亚婷"},
}

# 全局身份映射（已确认的）
GLOBAL_SPEAKER_MAP = {
    "发言人 1": "许洋",  # 默认规则
    "许洋": "许洋",
    "洋哥": "许洋",
}


def run_dws_command(command):
    """执行 dws 命令并返回 JSON 结果"""
    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=60
        )
        if result.returncode == 0:
            return json.loads(result.stdout)
        else:
            print(f"❌ 命令执行失败：{result.stderr}")
            return None
    except Exception as e:
        print(f"❌ 执行错误：{e}")
        return None


def get_all_minutes():
    """获取所有听记文档列表"""
    data = run_dws_command("dws minutes list all --max 100 --format json")
    if data and 'result' in data and 'itemList' in data['result']:
        return data['result']['itemList']
    return []


def get_minute_transcription(uuid):
    """获取听记转写原文"""
    return run_dws_command(f"dws minutes get transcription --id {uuid} --format json")


def map_speaker_name(original_speaker, meeting_title):
    """根据会议标题映射发言人名称"""
    # 先检查是否是已知的全局映射
    if original_speaker in GLOBAL_SPEAKER_MAP:
        return GLOBAL_SPEAKER_MAP[original_speaker]
    
    # 检查文档特定的映射规则
    for keyword, mapping in SPEAKER_MAPPING.items():
        if keyword in meeting_title:
            if original_speaker in mapping:
                return mapping[original_speaker]
    
    # 如果没有特殊映射，保持原名
    return original_speaker


def extract_todos_and_suggestions(texts):
    """从发言文本中提取待办事项和优化建议"""
    todos = []
    suggestions = []
    collaborations = []
    
    todo_keywords = ["要", "需要", "得", "必须", "记得", "去", "给", "把", "让", "叫"]
    suggestion_keywords = ["可以", "应该", "最好", "建议", "考虑", "如果", "要不要"]
    collaboration_keywords = ["跟", "和", "与", "对接", "配合", "协同", "一起", "找"]
    
    action_verbs = ["做", "搞", "弄", "处理", "安排", "联系", "通知", "记录", "测试", "修改", "准备", "发", "拿", "找"]
    
    for text in texts:
        text = text.strip()
        if len(text) < 10:
            continue
        
        # 判断是否为待办事项
        is_todo = any(kw in text for kw in todo_keywords) and any(verb in text for verb in action_verbs)
        
        # 判断是否为建议
        is_suggestion = any(kw in text for kw in suggestion_keywords)
        
        # 判断是否为协同事项
        is_collaboration = any(kw in text for kw in collaboration_keywords)
        
        if is_todo:
            todos.append(text)
        elif is_suggestion:
            suggestions.append(text)
        elif is_collaboration:
            collaborations.append(text)
    
    return todos[:10], suggestions[:5], collaborations[:5]  # 限制数量


def analyze_all_minutes():
    """分析所有听记文档"""
    minutes_list = get_all_minutes()
    
    if not minutes_list:
        print("❌ 未找到任何听记文档")
        return
    
    print(f"\n共发现 {len(minutes_list)} 个听记\n")
    
    # 统计每个发言人的发言次数和内容
    all_speakers = defaultdict(lambda: {
        "original": "",
        "count": 0,
        "todos": [],
        "suggestions": [],
        "collaborations": [],
        "meetings": set(),
        "texts": []
    })
    
    # 统计每场会议的参与人员
    meeting_participants = {}
    
    for idx, minute in enumerate(minutes_list[:10], 1):  # 只分析最近 10 个
        uuid = minute.get('uuid', '')
        title = minute.get('title', '')
        created = minute.get('gmtCreate', '')
        
        date_str = ""
        if created:
            try:
                timestamp_ms = int(created)
                timestamp_s = timestamp_ms / 1000
                date_str = datetime.fromtimestamp(timestamp_s).strftime('%Y-%m-%d')
            except:
                date_str = created[:10] if len(created) > 10 else created
        
        print(f"[{idx}/10] {date_str} {title}")
        
        # 获取详细数据
        detail = get_minute_transcription(uuid)
        if not detail:
            print(f"  ⚠️ 返回数据为空")
            continue
        
        if 'result' not in detail:
            print(f"  ⚠️ 缺少 result 字段")
            continue
        
        # paragraphList 直接在 result 下
        paragraph_list = detail['result'].get('paragraphList', [])
        
        if not paragraph_list:
            print(f"  ⚠️ 没有发言段落数据")
            continue
        
        # 统计发言人
        speaker_stats = defaultdict(lambda: {"count": 0, "texts": []})
        
        for para in paragraph_list:
            speaker_name = para.get('speakerDisplay', {}).get('nickName', '')
            paragraph_text = para.get('paragraph', '')
            
            if speaker_name and paragraph_text:
                speaker_stats[speaker_name]["count"] += 1
                speaker_stats[speaker_name]["texts"].append(paragraph_text)
        
        total_segments = sum(s["count"] for s in speaker_stats.values())
        speaker_count = len(speaker_stats)
        
        print(f"  ✓ {total_segments}段发言，{speaker_count}人参与")
        
        # 存储会议参与者
        meeting_participants[title] = []
        
        # 处理每个发言人的数据
        for original_name, stats in speaker_stats.items():
            # 映射发言人名称
            mapped_name = map_speaker_name(original_name, title)
            
            # 添加到会议参与者列表
            if mapped_name not in meeting_participants[title]:
                meeting_participants[title].append(mapped_name)
            
            texts = stats["texts"]
            
            # 全局统计
            if mapped_name not in all_speakers:
                all_speakers[mapped_name] = {
                    "original": original_name,
                    "count": 0,
                    "todos": [],
                    "suggestions": [],
                    "collaborations": [],
                    "meetings": set(),
                    "texts": []
                }
            
            all_speakers[mapped_name]["count"] += len(texts)
            all_speakers[mapped_name]["meetings"].add(title)
            all_speakers[mapped_name]["texts"].extend(texts)
            
            # 提取待办、建议、协同
            if texts:
                todos, suggestions, collaborations = extract_todos_and_suggestions(texts)
                all_speakers[mapped_name]["todos"].extend(todos)
                all_speakers[mapped_name]["suggestions"].extend(suggestions)
                all_speakers[mapped_name]["collaborations"].extend(collaborations)
    
    # 生成报告
    generate_report(all_speakers, meeting_participants, len(minutes_list))


def generate_report(all_speakers, meeting_participants, total_meetings):
    """生成 Markdown 格式的分析报告"""
    
    # 排序：按发言次数降序
    sorted_speakers = sorted(
        all_speakers.items(),
        key=lambda x: x[1]["count"],
        reverse=True
    )
    
    report = []
    report.append("# 📊 乾润科技团队协作分析报告（v6 增强版）")
    report.append("")
    report.append(f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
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
    
    for name, data in sorted_speakers:
        role = "老板/总经理" if name == "许洋" else "技术负责人" if name == "杨楠" else "财务" if name == "玲姐" else "生产主管" if "师傅" in name else "同事"
        report.append(f"| {name} | {role} | {data['count']} | {len(data['meetings'])} |")
    
    report.append("")
    report.append("---")
    report.append("")
    
    # 核心团队成员详细分析
    report.append("## 👥 核心团队成员详细分析")
    report.append("")
    
    core_members = ["许洋", "杨楠", "汪修超", "玲姐", "亚婷", "黄师傅", "伟峰", "鹏程"]
    
    for name, data in sorted_speakers:
        if data["count"] < 3:
            continue
            
        report.append(f"\n### 🔹 {name}\n")
        report.append(f"- **发言次数**: {data['count']} 次\n")
        report.append(f"- **参与会议**: {len(data['meetings'])} 场\n")
        
        # 待办事项
        if data["todos"]:
            report.append(f"\n**📋 待办事项** ({len(data['todos'])}项):\n")
            for i, todo in enumerate(data["todos"][:5], 1):
                report.append(f"{i}. {todo}\n")
            if len(data["todos"]) > 5:
                report.append(f"... 还有 {len(data['todos']) - 5} 项\n")
        
        # 优化建议
        if data["suggestions"]:
            report.append(f"\n**💡 优化建议** ({len(data['suggestions'])}条):\n")
            for i, sug in enumerate(data["suggestions"][:3], 1):
                report.append(f"{i}. {sug}\n")
        
        # 协同事项
        if data["collaborations"]:
            report.append(f"\n**🤝 协同事项** ({len(data['collaborations'])}项):\n")
            for i, col in enumerate(data["collaborations"][:3], 1):
                report.append(f"{i}. {col}\n")
        
        report.append("\n---\n")
    
    # 会议纪要
    report.append("\n## 📋 会议纪要概览\n")
    for meeting, participants in meeting_participants.items():
        report.append(f"- **{meeting}**: {', '.join(participants)}")
    
    # 保存报告
    report_path = "team_report_v6.md"
    with open(report_path, "w", encoding="utf-8") as f:
        f.write("\n".join(report))
    
    print(f"\n{'='*80}")
    print(f"✅ 分析完成！")
    print(f"{'='*80}\n")
    print(f"📄 报告已保存：{report_path}")
    print(f"👥 共识别 {len(sorted_speakers)} 位发言人")
    print(f"📅 共分析 {min(10, total_meetings)} 场会议\n")
    
    print("【核心团队成员统计】")
    for name in core_members:
        if name in all_speakers:
            print(f"  ✓ {name}: {all_speakers[name]['count']} 次发言")


if __name__ == "__main__":
    print("="*80)
    print("乾润科技团队听记智能分析 v6 - 洋哥专享版")
    print("="*80)
    analyze_all_minutes()
