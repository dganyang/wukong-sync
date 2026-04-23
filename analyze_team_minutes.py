#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
乾润科技团队听记智能分析报告
功能：
1. 标注玲姐、杨楠、亚婷、许敏、黄师傅、伟峰、鹏程、许洋（洋哥）的发言
2. 提取所有同事的待办事项、协同事项、工作总结、优化建议
3. 生成团队协作分析报告
"""

import json
import subprocess
import re
from datetime import datetime
from collections import defaultdict

# 团队成员映射（发言人编号 -> 姓名）
TEAM_MEMBERS = {
    "发言人 1": "许洋（洋哥）",
    "玲姐": "玲姐",
    "杨楠": "杨楠",
    "亚婷": "亚婷",
    "许敏": "许敏",
    "黄师傅": "黄师傅",
    "伟峰": "伟峰",
    "鹏程": "鹏程"
}

# 待办事项关键词
TODO_KEYWORDS = [
    "要", "需要", "得", "必须", "记得", "别忘了", "去", "弄", "搞", 
    "处理", "安排", "准备", "联系", "确认", "核实", "检查", "测试",
    "完成", "做好", "提交", "发送", "回复", "跟进"
]

# 协同事项关键词
COLLAB_KEYWORDS = [
    "一起", "配合", "协助", "帮忙", "对接", "沟通", "协调", "同步",
    "会议", "讨论", "商量", "对齐", "确认", "反馈", "汇报"
]

# 优化建议关键词
OPTIMIZE_KEYWORDS = [
    "建议", "应该", "最好", "可以", "改进", "优化", "提升", "完善",
    "问题", "注意", "小心", "避免", "不要", "下次", "以后"
]

def run_shell(cmd):
    """执行 shell 命令并返回结果"""
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return result.stdout.strip()

def get_minutes_detail(uuid):
    """获取听记详情"""
    cmd = f'dws minutes get --uuid "{uuid}" --format json'
    output = run_shell(cmd)
    if output:
        try:
            return json.loads(output)
        except:
            pass
    return None

def extract_speaker_name(text):
    """从发言文本中尝试识别说话人"""
    # 检查是否直接提到团队成员名字
    for name in TEAM_MEMBERS.values():
        if name in text or name.split("(")[0] in text:
            return name
    return None

def categorize_content(text):
    """将内容分类为待办、协同、总结、建议"""
    categories = {
        "待办事项": [],
        "协同事项": [],
        "工作总结": [],
        "优化建议": []
    }
    
    sentences = re.split(r'[。！？.!?\n]', text)
    
    for sentence in sentences:
        sentence = sentence.strip()
        if len(sentence) < 5:
            continue
            
        # 判断类别
        is_todo = any(kw in sentence for kw in TODO_KEYWORDS)
        is_collab = any(kw in sentence for kw in COLLAB_KEYWORDS)
        is_optimize = any(kw in sentence for kw in OPTIMIZE_KEYWORDS)
        
        if is_todo and ("我" in sentence or "你" in sentence or "您" in sentence):
            categories["待办事项"].append(sentence)
        elif is_collab:
            categories["协同事项"].append(sentence)
        elif is_optimize:
            categories["优化建议"].append(sentence)
        elif len(sentence) > 10:
            categories["工作总结"].append(sentence)
    
    return categories

def analyze_minutes():
    """主分析函数"""
    print("=" * 80)
    print("乾润科技团队听记智能分析报告")
    print("=" * 80)
    
    # 读取听记列表
    with open('/tmp/all_minutes_full.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    minutes_list = data.get('result', {}).get('itemList', [])
    print(f"\n发现 {len(minutes_list)} 个听记\n")
    
    # 存储所有分析结果
    all_results = {
        "team_members": defaultdict(lambda: {
            "speech_count": 0,
            "speeches": [],
            "todos": [],
            "collaborations": [],
            "summaries": [],
            "suggestions": []
        }),
        "meetings": []
    }
    
    # 逐个处理听记
    for idx, minutes in enumerate(minutes_list, 1):
        title = minutes.get('title', '未知标题')
        uuid = minutes.get('uuid', '')
        create_time = minutes.get('createTime', '')
        
        print(f"[{idx}/{len(minutes_list)}] 处理：{title}")
        
        # 获取听记详情
        detail = get_minutes_detail(uuid)
        if not detail:
            print(f"  ⚠ 无法获取详情")
            continue
        
        # 提取转写文本
        transcript = detail.get('result', {}).get('transcript', {})
        sentences = transcript.get('sentences', [])
        
        if not sentences:
            print(f"  ⚠ 无转写内容")
            continue
        
        # 分析每个句子
        meeting_info = {
            "title": title,
            "date": create_time[:10] if create_time else "未知",
            "speakers": defaultdict(list)
        }
        
        for sentence in sentences:
            speaker_id = sentence.get('speakerId', '未知')
            text = sentence.get('text', '').strip()
            
            if not text:
                continue
            
            # 记录发言
            if speaker_id in TEAM_MEMBERS:
                speaker_name = TEAM_MEMBERS[speaker_id]
                all_results["team_members"][speaker_name]["speech_count"] += 1
                all_results["team_members"][speaker_name]["speeches"].append(text)
                meeting_info["speakers"][speaker_name].append(text)
                
                # 分类内容
                categories = categorize_content(text)
                all_results["team_members"][speaker_name]["todos"].extend(categories["待办事项"])
                all_results["team_members"][speaker_name]["collaborations"].extend(categories["协同事项"])
                all_results["team_members"][speaker_name]["summaries"].extend(categories["工作总结"])
                all_results["team_members"][speaker_name]["suggestions"].extend(categories["优化建议"])
        
        all_results["meetings"].append(meeting_info)
        print(f"  ✓ 分析完成")
    
    return all_results

def generate_report(results):
    """生成 Markdown 报告"""
    report = []
    report.append("# 📊 乾润科技团队协作分析报告\n")
    report.append(f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    report.append("**统计范围**: 所有听记文档\n")
    report.append("---\n")
    
    # 整体统计
    report.append("## 📈 团队参与概览\n")
    report.append("| 成员 | 发言次数 | 待办事项 | 协同事项 | 优化建议 |\n")
    report.append("|------|---------|---------|---------|----------|\n")
    
    for member, data in results["team_members"].items():
        report.append(f"| {member} | {data['speech_count']} | {len(data['todos'])} | {len(data['collaborations'])} | {len(data['suggestions'])} |\n")
    
    report.append("\n---\n")
    
    # 分成员详细报告
    report.append("## 👥 成员详细分析\n")
    
    for member, data in sorted(results["team_members"].items(), key=lambda x: x[1]["speech_count"], reverse=True):
        report.append(f"\n### {member}\n")
        report.append(f"- **发言次数**: {data['speech_count']} 次\n")
        
        if data['todos']:
            report.append(f"\n**📋 待办事项** ({len(data['todos'])}项):\n")
            for i, todo in enumerate(data['todos'][:5], 1):
                report.append(f"{i}. {todo}\n")
            if len(data['todos']) > 5:
                report.append(f"... 还有 {len(data['todos']) - 5} 项\n")
        
        if data['collaborations']:
            report.append(f"\n**🤝 协同事项** ({len(data['collaborations'])}项):\n")
            for i, collab in enumerate(data['collaborations'][:5], 1):
                report.append(f"{i}. {collab}\n")
            if len(data['collaborations']) > 5:
                report.append(f"... 还有 {len(data['collaborations']) - 5} 项\n")
        
        if data['suggestions']:
            report.append(f"\n**💡 优化建议** ({len(data['suggestions'])}项):\n")
            for i, sug in enumerate(data['suggestions'][:5], 1):
                report.append(f"{i}. {sug}\n")
            if len(data['suggestions']) > 5:
                report.append(f"... 还有 {len(data['suggestions']) - 5} 项\n")
        
        if data['summaries']:
            report.append(f"\n**📝 工作总结** ({len(data['summaries'])}项):\n")
            for i, summary in enumerate(data['summaries'][:3], 1):
                report.append(f"{i}. {summary}\n")
            if len(data['summaries']) > 3:
                report.append(f"... 还有 {len(data['summaries']) - 3} 项\n")
        
        report.append("\n---\n")
    
    # 会议参与情况
    report.append("## 📅 会议参与情况\n")
    for meeting in results["meetings"]:
        report.append(f"\n### {meeting['title']} ({meeting['date']})\n")
        for speaker, speeches in meeting["speakers"].items():
            report.append(f"- **{speaker}**: {len(speeches)} 次发言\n")
    
    # 汇总待办
    report.append("\n---\n")
    report.append("## 🎯 团队待办总览\n")
    all_todos = []
    for member, data in results["team_members"].items():
        for todo in data['todos']:
            all_todos.append((member, todo))
    
    if all_todos:
        for i, (member, todo) in enumerate(all_todos[:15], 1):
            report.append(f"{i}. **{member}**: {todo}\n")
        if len(all_todos) > 15:
            report.append(f"\n... 还有 {len(all_todos) - 15} 项待办\n")
    
    return "".join(report)

if __name__ == "__main__":
    # 执行分析
    results = analyze_minutes()
    
    # 生成报告
    report_md = generate_report(results)
    
    # 保存报告
    with open('/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/team_minutes_analysis.md', 'w', encoding='utf-8') as f:
        f.write(report_md)
    
    print("\n" + "=" * 80)
    print("分析完成！")
    print("=" * 80)
    print(f"\n✓ 报告已保存：team_minutes_analysis.md")
    print(f"✓ 共分析 {len(results['team_members'])} 位成员")
    print(f"✓ 共分析 {len(results['meetings'])} 场会议")
    
    # 输出简要统计
    print("\n【团队发言统计】")
    for member, data in sorted(results["team_members"].items(), key=lambda x: x[1]["speech_count"], reverse=True):
        print(f"  {member}: {data['speech_count']} 次发言")
