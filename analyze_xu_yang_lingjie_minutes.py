#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
许洋 & 玲姐听记智能分析报告
功能：
1. 筛选包含许洋和玲姐的听记
2. 提取两人的发言内容
3. 生成待办事项和工作总结
"""

import json
import subprocess
from datetime import datetime
from collections import defaultdict

# 目标人员
TARGET_MEMBERS = ["许洋", "玲姐"]

# 发言人映射
GLOBAL_SPEAKER_MAP = {
    "发言人 1": "许洋",
    "发言人 2": "郭鹏程", 
    "发言人 3": "汪修超",
    "发言人 4": "黄海健",
    "发言人 5": "林伟峰",
    "玲姐": "玲姐",
}

# 文档特定映射
DOCUMENT_SPECIFIC_MAPS = {
    "覆膜行业": {"发言人 1": "汪修超", "发言人 3": "玲姐"},
    "3-26 内部会议": {"发言人 1": "许洋", "发言人 2": "郭鹏程", "发言人 3": "汪修超", "发言人 4": "黄海健", "发言人 5": "林伟峰"},
}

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
    """映射发言人名称"""
    # 先检查文档特定映射
    for doc_keyword, mapping in DOCUMENT_SPECIFIC_MAPS.items():
        if doc_keyword in meeting_title:
            if original_speaker in mapping:
                return mapping[original_speaker]
    
    # 再检查全局映射
    return GLOBAL_SPEAKER_MAP.get(original_speaker, None)

def categorize_content(texts):
    """将内容分类为待办、协同、总结"""
    todos = []
    collaborations = []
    summaries = []
    decisions = []
    
    for text in texts:
        if len(text) < 8:
            continue
        
        # 待办事项识别（明确的任务指派）
        is_todo = any(kw in text for kw in ["要", "需要", "得", "必须", "记得", "去"]) and \
                  any(v in text for v in ["做", "搞", "处理", "安排", "联系", "记录", "测试", "完成", "准备", "确认"])
        
        # 协同事项识别
        is_collab = any(kw in text for kw in ["跟", "和", "对接", "配合", "协同", "一起", "帮忙", "协助"])
        
        # 决策识别
        is_decision = any(kw in text for kw in ["决定", "确定", "定了", "就这么", "好", "行", "可以", "同意"])
        
        if is_todo and not is_collab:
            todos.append(text)
        elif is_collab:
            collaborations.append(text)
        elif is_decision:
            decisions.append(text)
        else:
            # 其他作为工作总结素材
            if len(text) > 15:
                summaries.append(text)
    
    return todos, collaborations, summaries, decisions

def analyze_single_minute(uuid, title):
    """分析单个听记文档"""
    detail = run_dws_command(f"dws minutes get transcription --id {uuid} --format json")
    if not detail or 'result' not in detail:
        return None
    
    transcription = detail['result']
    speaker_texts = defaultdict(list)
    
    # 解析转写内容
    for paragraph in transcription.get('paragraphList', []):
        speaker_id = paragraph.get('subSpeakerId', '') or paragraph.get('nickName', '')
        text = paragraph.get('paragraph', '')
        if speaker_id and text:
            speaker_texts[speaker_id].append(text)
    
    # 按成员整理数据
    member_data = {}
    
    for speaker_id, texts in speaker_texts.items():
        real_name = map_speaker_name(speaker_id, title)
        if real_name not in TARGET_MEMBERS:
            continue
        
        todos, collabs, summaries, decisions = categorize_content(texts)
        
        member_data[real_name] = {
            "count": len(texts),
            "all_texts": texts,
            "todos": todos,
            "collaborations": collabs,
            "summaries": summaries,
            "decisions": decisions
        }
    
    return member_data if member_data else None

def generate_report(all_results):
    """生成 Markdown 报告"""
    report = []
    report.append("# 📋 许洋 & 玲姐听记分析报告\n\n")
    report.append(f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
    report.append("---\n\n")
    
    # 整体统计
    report.append("## 📊 会议参与概览\n\n")
    report.append(f"**分析听记数量**: {len(all_results['meetings'])} 场\n\n")
    
    total_todos_xu = sum(m['members'].get('许洋', {}).get('todo_count', 0) for m in all_results['meetings'])
    total_todos_ling = sum(m['members'].get('玲姐', {}).get('todo_count', 0) for m in all_results['meetings'])
    
    report.append(f"**许洋总待办**: {total_todos_xu} 项\n\n")
    report.append(f"**玲姐总待办**: {total_todos_ling} 项\n\n")
    report.append("---\n\n")
    
    # 许洋的详细报告
    report.append("## 👤 许洋（洋哥）\n\n")
    xu_yang_todos = []
    xu_yang_summaries = []
    xu_yang_decisions = []
    
    for meeting in all_results['meetings']:
        if '许洋' in meeting['members']:
            data = meeting['members']['许洋']
            xu_yang_todos.extend([(meeting['title'], todo) for todo in data.get('todos', [])])
            xu_yang_summaries.extend(data.get('summaries', [])[:3])
            xu_yang_decisions.extend([(meeting['title'], dec) for dec in data.get('decisions', [])])
    
    # 待办事项
    report.append("### 📌 待办事项\n\n")
    if xu_yang_todos:
        for idx, (meeting, todo) in enumerate(xu_yang_todos[:10], 1):
            report.append(f"{idx}. **{meeting}**\n")
            report.append(f"   - {todo}\n\n")
        if len(xu_yang_todos) > 10:
            report.append(f"*...还有 {len(xu_yang_todos) - 10} 项待办*\n\n")
    else:
        report.append("暂无待办事项\n\n")
    
    # 工作总结
    report.append("### 📝 工作总结\n\n")
    if xu_yang_summaries:
        unique_summaries = list(dict.fromkeys(xu_yang_summaries))  # 去重
        for idx, summary in enumerate(unique_summaries[:5], 1):
            report.append(f"{idx}. {summary}\n\n")
    else:
        report.append("暂无工作总结内容\n\n")
    
    # 重要决策
    report.append("### ✅ 重要决策\n\n")
    if xu_yang_decisions:
        for idx, (meeting, decision) in enumerate(xu_yang_decisions[:5], 1):
            report.append(f"{idx}. **{meeting}**: {decision}\n\n")
    else:
        report.append("暂无明确决策\n\n")
    
    report.append("---\n\n")
    
    # 玲姐的详细报告
    report.append("## 👤 玲姐\n\n")
    lingjie_todos = []
    lingjie_summaries = []
    lingjie_decisions = []
    
    for meeting in all_results['meetings']:
        if '玲姐' in meeting['members']:
            data = meeting['members']['玲姐']
            lingjie_todos.extend([(meeting['title'], todo) for todo in data.get('todos', [])])
            lingjie_summaries.extend(data.get('summaries', [])[:3])
            lingjie_decisions.extend([(meeting['title'], dec) for dec in data.get('decisions', [])])
    
    # 待办事项
    report.append("### 📌 待办事项\n\n")
    if lingjie_todos:
        for idx, (meeting, todo) in enumerate(lingjie_todos[:10], 1):
            report.append(f"{idx}. **{meeting}**\n")
            report.append(f"   - {todo}\n\n")
        if len(lingjie_todos) > 10:
            report.append(f"*...还有 {len(lingjie_todos) - 10} 项待办*\n\n")
    else:
        report.append("暂无待办事项\n\n")
    
    # 工作总结
    report.append("### 📝 工作总结\n\n")
    if lingjie_summaries:
        unique_summaries = list(dict.fromkeys(lingjie_summaries))  # 去重
        for idx, summary in enumerate(unique_summaries[:5], 1):
            report.append(f"{idx}. {summary}\n\n")
    else:
        report.append("暂无工作总结内容\n\n")
    
    # 重要决策
    report.append("### ✅ 重要决策\n\n")
    if lingjie_decisions:
        for idx, (meeting, decision) in enumerate(lingjie_decisions[:5], 1):
            report.append(f"{1}. **{meeting}**: {decision}\n\n")
    else:
        report.append("暂无明确决策\n\n")
    
    report.append("---\n\n")
    
    # 协同事项汇总
    report.append("## 🤝 协同事项汇总\n\n")
    all_collabs = []
    for meeting in all_results['meetings']:
        for member_name, data in meeting['members'].items():
            all_collabs.extend([(member_name, meeting['title'], collab) for collab in data.get('collaborations', [])])
    
    if all_collabs:
        for idx, (member, meeting, collab) in enumerate(all_collabs[:10], 1):
            report.append(f"{idx}. **{member}** ({meeting})\n")
            report.append(f"   - {collab}\n\n")
    else:
        report.append("暂无协同事项\n\n")
    
    return "".join(report)

def main():
    """主函数"""
    print("="*80)
    print("🚀 许洋 & 玲姐听记智能分析")
    print("="*80 + "\n")
    
    # 获取所有听记
    data = run_dws_command("dws minutes list all --max 100 --format json")
    if not data or 'result' not in data:
        print("❌ 无法获取听记列表")
        return
    
    minutes_list = data['result']['itemList']
    print(f"共发现 {len(minutes_list)} 个听记\n")
    
    # 存储分析结果
    all_results = {
        "meetings": []
    }
    
    # 分析每个听记
    analyzed_count = 0
    for idx, minute in enumerate(minutes_list, 1):
        uuid = minute.get('uuid', '')
        title = minute.get('title', '')
        
        print(f"[{idx}] {title}")
        
        member_data = analyze_single_minute(uuid, title)
        if not member_data:
            print(f"   ⚠️ 无许洋或玲姐发言")
            continue
        
        # 记录结果
        meeting_info = {
            "title": title,
            "uuid": uuid,
            "members": {}
        }
        
        for member_name, data in member_data.items():
            meeting_info["members"][member_name] = {
                "count": data['count'],
                "todos": data['todos'],
                "todo_count": len(data['todos']),
                "collaborations": data['collaborations'],
                "summaries": data['summaries'],
                "decisions": data['decisions']
            }
            print(f"   ✓ {member_name}: {data['count']} 段发言，{len(data['todos'])} 项待办")
        
        all_results["meetings"].append(meeting_info)
        analyzed_count += 1
    
    print(f"\n共分析 {analyzed_count} 场包含许洋或玲姐的会议\n")
    
    # 生成报告
    report_md = generate_report(all_results)
    
    # 保存报告
    output_path = '/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/xu_yang_lingjie_minutes_report.md'
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(report_md)
    
    print("="*80)
    print("✅ 分析完成！")
    print("="*80)
    print(f"\n📄 报告已保存：xu_yang_lingjie_minutes_report.md")
    print(f"📊 共分析 {analyzed_count} 场会议")
    
    # 输出简要统计
    print("\n【会议列表】")
    for meeting in all_results["meetings"]:
        members_str = ", ".join(meeting["members"].keys())
        print(f"  • {meeting['title']} ({members_str})")

if __name__ == "__main__":
    main()
