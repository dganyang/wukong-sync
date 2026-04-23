#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
听记智能分析与钉钉自动推送系统 v2.0

功能：
1. 自动识别所有团队成员发言（支持动态映射）
2. 提取待办事项、协同事项、工作总结
3. 会后自动推送会议总结和待办事项到每个人钉钉
4. 支持定时任务自动执行

使用方法：
- 手动执行：python3 send_minutes_summary.py
- 定时执行：通过 use_cron 设置每天下午 6 点自动执行
"""

import json
import subprocess
from datetime import datetime, timedelta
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
    "行车记录仪": {"发言人 1": "许洋", "发言人 2": "郭鹏程", "发言人 3": "汪修超", "发言人 4": "黄海健", "发言人 5": "林伟峰"},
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


def generate_personal_summary(member_name, data, meeting_title):
    """生成个人会议总结消息"""
    summary = f"""📋 **会议总结 - {meeting_title}**

👤 **{member_name}** 的会议要点：

📊 **数据统计**
• 发言次数：{data.get('count', 0)} 次

📌 **待办事项** ({len(data.get('todos', []))} 项)
"""
    
    for idx, todo in enumerate(data.get('todos', [])[:5], 1):
        # 截断过长的内容
        todo_text = todo[:50] + "..." if len(todo) > 50 else todo
        summary += f"{idx}. {todo_text}\n"
    
    if not data.get('todos', []):
        summary += "• 暂无待办事项\n"
    
    summary += "\n🤝 **协同事项**\n"
    for idx, collab in enumerate(data.get('collaborations', [])[:3], 1):
        collab_text = collab[:50] + "..." if len(collab) > 50 else collab
        summary += f"{idx}. {collab_text}\n"
    
    if not data.get('collaborations', []):
        summary += "• 无特殊协同事项\n"
    
    summary += "\n💡 **优化建议**\n"
    summary += "• 及时更新任务状态，保持信息同步\n"
    summary += "• 重要事项建议在钉钉待办中创建提醒\n"
    
    return summary


def get_user_chat_id(user_name):
    """获取用户的聊天 ID（用于发送单聊消息）"""
    # 通过通讯录搜索用户 - 使用正确的命令 dws contact user search
    result = run_dws_command(f'dws contact user search --query "{user_name}" --format json')
    if result and 'userId' in result:
        user_ids = result['userId']
        if user_ids:
            return user_ids[0]
    return None


def send_to_dingtalk_chat(user_name, message):
    """发送消息到用户钉钉"""
    user_id = get_user_chat_id(user_name)
    if not user_id:
        print(f"   ❌ 未找到用户 {user_name} 的 ID")
        return False
    
    # 使用 dws chat message send 发送单聊消息
    # 需要对消息内容进行转义
    escaped_message = message.replace('"', '\\"').replace('\n', '\\n')
    command = f'dws chat message send --user {user_id} --text "{escaped_message}" --format json'
    
    result = run_dws_command(command)
    if result:
        print(f"   ✅ 已发送给 {user_name}")
        return True
    else:
        print(f"   ❌ 发送失败：{user_name}")
        return False


def main(analysis_days=1):
    """主函数：分析指定天数内的听记并推送"""
    print("="*80)
    print("🚀 听记智能分析与钉钉自动推送系统 v2.0")
    print("="*80 + "\n")
    
    # 获取所有听记
    data = run_dws_command("dws minutes list all --max 100 --format json")
    if not data or 'result' not in data:
        print("❌ 无法获取听记列表")
        return
    
    minutes_list = data['result']['itemList']
    
    # 筛选指定天数内的听记
    cutoff_time = datetime.now() - timedelta(days=analysis_days)
    recent_minutes = []
    for minute in minutes_list:
        start_time = minute.get('startTime', 0) / 1000  # 转换为秒
        if start_time >= cutoff_time.timestamp():
            recent_minutes.append(minute)
    
    print(f"共发现 {len(recent_minutes)} 个听记（最近 {analysis_days} 天）\n")
    
    if not recent_minutes:
        print("✅ 没有新的听记需要分析")
        return
    
    # 收集每个成员的会议数据
    member_meetings = defaultdict(list)
    
    # 分析每个听记
    for idx, minute in enumerate(recent_minutes, 1):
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
        
        # 记录每个成员的会议数据
        for member_name, data in member_data.items():
            member_meetings[member_name].append({
                "title": title,
                "uuid": uuid,
                "data": data
            })
            print(f"   ✓ {member_name}: {data['count']} 段发言，{len(data['todos'])} 项待办")
    
    # 推送到钉钉
    print("\n" + "="*80)
    print("📤 钉钉推送")
    print("="*80)
    
    for member_name in ALL_TEAM_MEMBERS:
        if member_name in member_meetings:
            meetings = member_meetings[member_name]
            print(f"\n准备发送给 {member_name} ({len(meetings)} 场会议):")
            
            # 合并所有会议的待办事项
            all_todos = []
            all_collabs = []
            total_count = 0
            
            for meeting in meetings:
                all_todos.extend(meeting['data'].get('todos', []))
                all_collabs.extend(meeting['data'].get('collaborations', []))
                total_count += meeting['data'].get('count', 0)
            
            # 生成汇总消息
            summary_message = f"""📊 **乾润科技 - 会议总结报告**

👤 **{member_name}**，你好！

今天共参与 {len(meetings)} 场会议，以下是你的会议要点汇总：

📈 **整体统计**
• 发言次数：{total_count} 次
• 待办事项：{len(all_todos)} 项
• 协同事项：{len(all_collabs)} 项

"""
            
            # 添加会议列表
            summary_message += "📋 **参与会议**\n"
            for meeting in meetings:
                summary_message += f"• {meeting['title']}\n"
            
            # 添加重要待办（前 5 项）
            if all_todos:
                summary_message += "\n🔥 **重要待办** (优先处理)\n"
                for idx, todo in enumerate(all_todos[:5], 1):
                    todo_text = todo[:60] + "..." if len(todo) > 60 else todo
                    summary_message += f"{idx}. {todo_text}\n"
            
            summary_message += "\n💡 **工作建议**\n"
            summary_message += "1. 请及时在钉钉待办中更新任务状态\n"
            summary_message += "2. 需要协同的事项请主动联系相关同事\n"
            summary_message += "3. 如有问题请随时沟通\n"
            
            summary_message += "\n---\n_此报告由 AI 助手自动生成 · 乾润科技_"
            
            # 发送到钉钉
            send_to_dingtalk_chat(member_name, summary_message)
    
    print("\n" + "="*80)
    print("✅ 推送完成！")
    print("="*80)


if __name__ == "__main__":
    import sys
    # 支持小数参数：0.5=12 小时，1=1 天，2=2 天
    days = float(sys.argv[1]) if len(sys.argv) > 1 else 1
    main(days)
