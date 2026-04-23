#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
乾润科技团队听记智能分析报告 v2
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

# 团队成员映射（需要在听记中识别的名字）
TEAM_MEMBER_NAMES = [
    "玲姐", "杨楠", "亚婷", "许敏", "黄师傅", "伟峰", "鹏程", 
    "许洋", "洋哥", "李总", "王总", "张总"
]

# 待办事项关键词
TODO_KEYWORDS = [
    "要", "需要", "得", "必须", "记得", "别忘了", "去", "弄", "搞", 
    "处理", "安排", "准备", "联系", "确认", "核实", "检查", "测试",
    "完成", "做好", "提交", "发送", "回复", "跟进", "负责"
]

# 协同事项关键词
COLLAB_KEYWORDS = [
    "一起", "配合", "协助", "帮忙", "对接", "沟通", "协调", "同步",
    "会议", "讨论", "商量", "对齐", "反馈", "汇报", "你们", "我们",
    "大家", "团队", "部门"
]

# 优化建议关键词
OPTIMIZE_KEYWORDS = [
    "建议", "应该", "最好", "可以", "改进", "优化", "提升", "完善",
    "问题", "注意", "小心", "避免", "不要", "下次", "以后", "如果",
    "可能", "考虑"
]

def run_shell(cmd):
    """执行 shell 命令并返回结果"""
    print(f"  执行：{cmd[:80]}...")
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=60)
    return result.stdout.strip()

def get_minutes_transcription(uuid):
    """获取听记转写内容"""
    cmd = f'dws minutes get transcription --uuid "{uuid}" --format json'
    output = run_shell(cmd)
    if output:
        try:
            return json.loads(output)
        except Exception as e:
            print(f"    解析 JSON 失败：{e}")
    return None

def identify_speaker(text, meeting_context=None):
    """尝试从文本中识别说话人"""
    # 检查是否直接提到团队成员名字
    for name in TEAM_MEMBER_NAMES:
        if name in text:
            return name
    return None

def categorize_sentence(text, speaker_name):
    """将句子分类为待办、协同、总结、建议"""
    categories = {
        "待办事项": False,
        "协同事项": False,
        "工作总结": False,
        "优化建议": False
    }
    
    text_lower = text.lower()
    
    # 判断是否为待办（包含动作词 + 责任指向）
    has_todo_kw = any(kw in text for kw in TODO_KEYWORDS)
    has_responsibility = any(word in text for word in ["我", "你", "您", "他", "她", "咱们", "我们"])
    if has_todo_kw and has_responsibility and len(text) > 8:
        categories["待办事项"] = True
    
    # 判断是否为协同
    has_collab_kw = any(kw in text for kw in COLLAB_KEYWORDS)
    if has_collab_kw and len(text) > 8:
        categories["协同事项"] = True
    
    # 判断是否为优化建议
    has_optimize_kw = any(kw in text for kw in OPTIMIZE_KEYWORDS)
    if has_optimize_kw and len(text) > 10:
        categories["优化建议"] = True
    
    # 剩余的分类为工作总结
    if not any(categories.values()) and len(text) > 15:
        categories["工作总结"] = True
    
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
        
        print(f"[{idx}/{len(minutes_list)}] 处理：{title}")
        
        # 获取听记转写
        transcription = get_minutes_transcription(uuid)
        if not transcription:
            print(f"  ⚠ 无法获取转写内容")
            continue
        
        # 提取段落列表
        paragraphs = transcription.get('result', {}).get('paragraphList', [])
        
        if not paragraphs:
            print(f"  ⚠ 无转写段落")
            continue
        
        # 分析每个段落
        meeting_info = {
            "title": title,
            "uuid": uuid,
            "speakers": defaultdict(list)
        }
        
        for para in paragraphs:
            speaker_nick = para.get('nickName', '未知')
            text = para.get('paragraph', '').strip()
            
            if not text:
                continue
            
            # 记录发言（使用昵称作为标识）
            all_results["team_members"][speaker_nick]["speech_count"] += 1
            all_results["team_members"][speaker_nick]["speeches"].append(text)
            meeting_info["speakers"][speaker_nick].append(text)
            
            # 分类内容
            categories = categorize_sentence(text, speaker_nick)
            
            if categories["待办事项"]:
                all_results["team_members"][speaker_nick]["todos"].append(text)
            if categories["协同事项"]:
                all_results["team_members"][speaker_nick]["collaborations"].append(text)
            if categories["优化建议"]:
                all_results["team_members"][speaker_nick]["suggestions"].append(text)
            if categories["工作总结"]:
                all_results["team_members"][speaker_nick]["summaries"].append(text)
        
        all_results["meetings"].append(meeting_info)
        print(f"  ✓ 分析完成 ({len(paragraphs)} 段发言)")
    
    return all_results

def generate_report(results):
    """生成 Markdown 报告"""
    report = []
    report.append("# 📊 乾润科技团队协作分析报告\n\n")
    report.append(f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
    report.append("**统计范围**: 所有听记文档\n\n")
    report.append("---\n\n")
    
    # 整体统计
    report.append("## 📈 团队参与概览\n\n")
    report.append("| 成员 | 发言次数 | 待办事项 | 协同事项 | 优化建议 |\n")
    report.append("|------|---------|---------|---------|----------|\n")
    
    for member, data in sorted(results["team_members"].items(), key=lambda x: x[1]["speech_count"], reverse=True):
        report.append(f"| {member} | {data['speech_count']} | {len(data['todos'])} | {len(data['collaborations'])} | {len(data['suggestions'])} |\n")
    
    report.append("\n---\n\n")
    
    # 分成员详细报告
    report.append("## 👥 成员详细分析\n\n")
    
    for member, data in sorted(results["team_members"].items(), key=lambda x: x[1]["speech_count"], reverse=True):
        report.append(f"\n### {member}\n\n")
        report.append(f"- **发言次数**: {data['speech_count']} 次\n")
        
        if data['todos']:
            report.append(f"\n**📋 待办事项** ({len(data['todos'])}项):\n\n")
            for i, todo in enumerate(data['todos'][:5], 1):
                report.append(f"{i}. {todo}\n\n")
            if len(data['todos']) > 5:
                report.append(f"... 还有 {len(data['todos']) - 5} 项\n\n")
        
        if data['collaborations']:
            report.append(f"\n**🤝 协同事项** ({len(data['collaborations'])}项):\n\n")
            for i, collab in enumerate(data['collaborations'][:5], 1):
                report.append(f"{i}. {collab}\n\n")
            if len(data['collaborations']) > 5:
                report.append(f"... 还有 {len(data['collaborations']) - 5} 项\n\n")
        
        if data['suggestions']:
            report.append(f"\n**💡 优化建议** ({len(data['suggestions'])}项):\n\n")
            for i, sug in enumerate(data['suggestions'][:5], 1):
                report.append(f"{i}. {sug}\n\n")
            if len(data['suggestions']) > 5:
                report.append(f"... 还有 {len(data['suggestions']) - 5} 项\n\n")
        
        if data['summaries']:
            report.append(f"\n**📝 工作总结** ({len(data['summaries'])}项):\n\n")
            for i, summary in enumerate(data['summaries'][:3], 1):
                report.append(f"{i}. {summary}\n\n")
            if len(data['summaries']) > 3:
                report.append(f"... 还有 {len(data['summaries']) - 3} 项\n\n")
        
        report.append("---\n\n")
    
    # 会议参与情况
    report.append("## 📅 会议参与情况\n\n")
    for meeting in results["meetings"]:
        report.append(f"\n### {meeting['title']}\n\n")
        speakers_sorted = sorted(meeting["speakers"].items(), key=lambda x: len(x[1]), reverse=True)
        for speaker, speeches in speakers_sorted[:5]:  # 只显示前 5 位发言人
            report.append(f"- **{speaker}**: {len(speeches)} 次发言\n")
        if len(speakers_sorted) > 5:
            report.append(f"... 还有 {len(speakers_sorted) - 5} 位发言人\n")
    
    # 汇总待办
    report.append("\n---\n\n")
    report.append("## 🎯 团队待办总览\n\n")
    all_todos = []
    for member, data in results["team_members"].items():
        for todo in data['todos']:
            all_todos.append((member, todo))
    
    if all_todos:
        for i, (member, todo) in enumerate(sorted(all_todos, key=lambda x: len(x[1]), reverse=True)[:15], 1):
            report.append(f"{i}. **{member}**: {todo}\n\n")
        if len(all_todos) > 15:
            report.append(f"\n... 还有 {len(all_todos) - 15} 项待办\n\n")
    
    # 汇总协同
    report.append("---\n\n")
    report.append("## 🤝 团队协同事项总览\n\n")
    all_collabs = []
    for member, data in results["team_members"].items():
        for collab in data['collaborations']:
            all_collabs.append((member, collab))
    
    if all_collabs:
        for i, (member, collab) in enumerate(sorted(all_collabs, key=lambda x: len(x[1]), reverse=True)[:10], 1):
            report.append(f"{i}. **{member}**: {collab}\n\n")
        if len(all_collabs) > 10:
            report.append(f"\n... 还有 {len(all_collabs) - 10} 项协同事项\n\n")
    
    # 汇总优化建议
    report.append("---\n\n")
    report.append("## 💡 团队优化建议总览\n\n")
    all_suggestions = []
    for member, data in results["team_members"].items():
        for sug in data['suggestions']:
            all_suggestions.append((member, sug))
    
    if all_suggestions:
        for i, (member, sug) in enumerate(sorted(all_suggestions, key=lambda x: len(x[1]), reverse=True)[:10], 1):
            report.append(f"{i}. **{member}**: {sug}\n\n")
        if len(all_suggestions) > 10:
            report.append(f"\n... 还有 {len(all_suggestions) - 10} 条建议\n\n")
    
    return "".join(report)

if __name__ == "__main__":
    try:
        # 执行分析
        results = analyze_minutes()
        
        # 生成报告
        report_md = generate_report(results)
        
        # 保存报告
        with open('/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/team_minutes_analysis_v2.md', 'w', encoding='utf-8') as f:
            f.write(report_md)
        
        print("\n" + "=" * 80)
        print("分析完成！")
        print("=" * 80)
        print(f"\n✓ 报告已保存：team_minutes_analysis_v2.md")
        print(f"✓ 共分析 {len(results['team_members'])} 位发言人")
        print(f"✓ 共分析 {len(results['meetings'])} 场会议")
        
        # 输出简要统计
        print("\n【团队发言统计】")
        for member, data in sorted(results["team_members"].items(), key=lambda x: x[1]["speech_count"], reverse=True):
            print(f"  {member}: {data['speech_count']} 次发言，{len(data['todos'])} 项待办，{len(data['suggestions'])} 条建议")
    
    except Exception as e:
        print(f"\n❌ 分析失败：{e}")
        import traceback
        traceback.print_exc()
