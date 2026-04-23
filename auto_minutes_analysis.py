#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
听记智能分析与自动推送系统
功能：
1. 自动识别所有团队成员发言
2. 提取待办事项、协同事项、工作总结
3. 会后自动推送会议总结和待办事项到每个人钉钉
"""

import json
import subprocess
from datetime import datetime
from collections import defaultdict

# ============ 完整的团队成员名单 ============
ALL_TEAM_MEMBERS = [
    "许洋", "郭鹏程", "汪修超", "黄海健", "林伟峰", 
    "杨楠", "丁亚婷", "许敏", "玲姐"
]

# ============ 身份映射配置 ============
GLOBAL_SPEAKER_MAP = {
    # 通用映射（默认情况）
    "发言人 1": "许洋",
    "发言人 2": "郭鹏程", 
    "发言人 3": "汪修超",
    "发言人 4": "黄海健",
    "发言人 5": "林伟峰",
    
    # 别名映射
    "许洋": "许洋", "洋哥": "许洋",
    "郭鹏程": "郭鹏程", "鹏程": "郭鹏程",
    "汪修超": "汪修超",
    "黄海健": "黄海健", "黄师傅": "黄海健",
    "林伟峰": "林伟峰", "伟峰": "林伟峰",
    "杨楠": "杨楠",
    "丁亚婷": "丁亚婷", "亚婷": "丁亚婷",
    "许敏": "许敏",
    "玲姐": "玲姐",
}

# 文档特定映射（优先级高于全局映射）
DOCUMENT_SPECIFIC_MAPS = {
    "展会筹备": {"发言人 4": "杨楠"},
    "覆膜行业": {"发言人 1": "汪修超", "发言人 3": "玲姐"},
    "报价策略": {"发言人 2": "丁亚婷"},
    "3-26 内部会议": {"发言人 1": "许洋", "发言人 2": "郭鹏程", "发言人 3": "汪修超", "发言人 4": "黄海健", "发言人 5": "林伟峰"},
    "中餐选择": {"发言人 1": "许洋", "发言人 2": "郭鹏程", "发言人 3": "汪修超", "发言人 4": "黄海健"},
    "模具修改": {"发言人 1": "黄海健", "发言人 2": "汪修超", "发言人 3": "郭鹏程"},
    "产品适配年份": {"发言人 1": "许洋", "发言人 2": "黄海健", "发言人 3": "林伟峰"},
    "AI 视频自动化": {"发言人 1": "许洋", "发言人 2": "郭鹏程"},
    "车型年份款数据管理": {"发言人 1": "许洋"},
    "车型适配与翻转屏": {"发言人 1": "郭鹏程", "发言人 2": "许洋", "发言人 3": "汪修超", "发言人 4": "黄海健"},
    "仪表台装配问题": {"发言人 1": "黄海健", "发言人 2": "许洋", "发言人 3": "郭鹏程", "发言人 4": "汪修超"},
    "车型电路测试": {"发言人 1": "许洋", "发言人 2": "郭鹏程", "发言人 3": "汪修超"},
}

# 需要排除的非工作会议
EXCLUDE_MEETING_KEYWORDS = ["课堂授课", "培训", "视频课", "修仙", "文案"]


def run_dws_command(command):
    """执行 DWS 命令"""
    result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=60)
    if result.returncode == 0:
        try:
            return json.loads(result.stdout)
        except:
            return None
    return None


def map_speaker_name(original_speaker, meeting_title):
    """映射发言人名称到真实成员"""
    # 先检查文档特定映射
    for doc_keyword, mapping in DOCUMENT_SPECIFIC_MAPS.items():
        if doc_keyword in meeting_title:
            if original_speaker in mapping:
                return mapping[original_speaker]
    
    # 再检查全局映射
    return GLOBAL_SPEAKER_MAP.get(original_speaker, None)


def extract_todos_collaborations(texts):
    """从发言中提取待办事项和协同事项"""
    todos = []
    collaborations = []
    suggestions = []
    
    for text in texts:
        if len(text) < 10:
            continue
        
        # 待办事项识别
        is_todo = any(kw in text for kw in ["要", "需要", "得", "必须", "记得"]) and \
                  any(v in text for v in ["做", "搞", "处理", "安排", "联系", "记录", "测试", "完成"])
        
        # 建议识别
        is_suggestion = any(kw in text for kw in ["可以", "应该", "最好", "建议", "不如"])
        
        # 协同事项识别
        is_collab = any(kw in text for kw in ["跟", "和", "对接", "配合", "协同", "一起"])
        
        if is_todo and not is_suggestion:
            todos.append(text)
        elif is_suggestion:
            suggestions.append(text)
        elif is_collab:
            collaborations.append(text)
    
    return todos[:10], suggestions[:5], collaborations[:5]


def analyze_single_minute(uuid, title):
    """分析单个听记文档"""
    detail = run_dws_command(f"dws minutes get transcription --id {uuid} --format json")
    if not detail or 'result' not in detail:
        return None
    
    transcription = detail['result']
    speaker_texts = defaultdict(list)
    
    # 正确的数据结构：paragraphList
    for paragraph in transcription.get('paragraphList', []):
        speaker_id = paragraph.get('subSpeakerId', '') or paragraph.get('nickName', '')
        text = paragraph.get('paragraph', '')
        if speaker_id and text:
            speaker_texts[speaker_id].append(text)
    
    # 按成员整理数据
    member_data = defaultdict(lambda: {
        "count": 0,
        "todos": [],
        "collaborations": [],
        "suggestions": [],
        "texts": []
    })
    
    for speaker_id, texts in speaker_texts.items():
        real_name = map_speaker_name(speaker_id, title)
        if not real_name:
            continue  # 无法识别的发言人跳过
        
        member_data[real_name]["count"] += len(texts)
        member_data[real_name]["texts"].extend(texts)
        
        todos, suggestions, collabs = extract_todos_collaborations(texts)
        member_data[real_name]["todos"].extend(todos)
        member_data[real_name]["suggestions"].extend(suggestions)
        member_data[real_name]["collaborations"].extend(collabs)
    
    return dict(member_data)


def send_to_dingtalk(member_name, summary_data):
    """发送会议总结到钉钉"""
    # TODO: 使用 dws 技能发送钉钉消息
    # 这里需要先获取成员的钉钉 ID
    print(f"📤 准备发送给 {member_name}:")
    print(f"   - 待办事项：{len(summary_data.get('todos', []))} 项")
    print(f"   - 协同事项：{len(summary_data.get('collaborations', []))} 项")
    print(f"   - 发言次数：{summary_data.get('count', 0)} 次")
    return True


def generate_member_report(member_name, data):
    """生成成员个人报告"""
    report = f"""# 👤 {member_name} - 会议总结与待办

**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M')}

---

## 📊 数据统计
- **发言次数**: {data.get('count', 0)} 次
- **待办事项**: {len(data.get('todos', []))} 项
- **协同事项**: {len(data.get('collaborations', []))} 项

---

## 📋 待办事项
"""
    
    for idx, todo in enumerate(data.get('todos', [])[:10], 1):
        report += f"{idx}. {todo}\n"
    
    report += "\n---\n\n## 🤝 协同事项\n"
    
    for idx, collab in enumerate(data.get('collaborations', [])[:5], 1):
        report += f"{idx}. {collab}\n"
    
    return report


def main():
    """主函数：分析所有听记并推送"""
    print("="*80)
    print("🚀 听记智能分析与自动推送系统")
    print("="*80 + "\n")
    
    # 获取所有听记
    data = run_dws_command("dws minutes list all --max 100 --format json")
    if not data or 'result' not in data:
        print("❌ 无法获取听记列表")
        return
    
    minutes_list = data['result']['itemList']
    print(f"共发现 {len(minutes_list)} 个听记\n")
    
    # 收集所有成员的数据
    all_members_data = defaultdict(lambda: {
        "count": 0,
        "todos": [],
        "collaborations": [],
        "suggestions": [],
        "meetings": []
    })
    
    # 分析每个听记
    for idx, minute in enumerate(minutes_list, 1):
        uuid = minute.get('uuid', '')
        title = minute.get('title', '')
        
        # 跳过非工作会议
        if any(kw in title for kw in EXCLUDE_MEETING_KEYWORDS):
            print(f"[{idx}] {title} - ⚠️ 跳过（非工作会议）")
            continue
        
        print(f"[{idx}] {title}")
        
        member_data = analyze_single_minute(uuid, title)
        if not member_data:
            print(f"   ❌ 分析失败")
            continue
        
        # 汇总到各成员
        for member_name, data in member_data.items():
            all_members_data[member_name]["count"] += data["count"]
            all_members_data[member_name]["todos"].extend(data["todos"])
            all_members_data[member_name]["collaborations"].extend(data["collaborations"])
            all_members_data[member_name]["suggestions"].extend(data["suggestions"])
            all_members_data[member_name]["meetings"].append(title)
            print(f"   ✓ {member_name}: {data['count']} 段发言，{len(data['todos'])} 项待办")
    
    # 生成总报告
    print("\n" + "="*80)
    print("📊 团队整体统计")
    print("="*80)
    
    for member_name in ALL_TEAM_MEMBERS:
        if member_name in all_members_data:
            data = all_members_data[member_name]
            print(f"\n{member_name}:")
            print(f"  - 参与会议：{len(data['meetings'])} 场")
            print(f"  - 发言次数：{data['count']} 次")
            print(f"  - 待办事项：{len(data['todos'])} 项")
            print(f"  - 协同事项：{len(data['collaborations'])} 项")
            
            # 生成个人报告文件
            report = generate_member_report(member_name, data)
            filename = f"member_summary_{member_name}.md"
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(report)
            print(f"  - ✅ 报告已生成：{filename}")
    
    # 推送到钉钉（需要实现）
    print("\n" + "="*80)
    print("📤 钉钉推送（待实现）")
    print("="*80)
    print("需要使用 dws 技能发送消息到每个成员的钉钉")
    

if __name__ == "__main__":
    main()
