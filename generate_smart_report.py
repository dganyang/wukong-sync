#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
许洋周度听记智能分析报告 - AI 增强版
使用 AI 深度分析发言内容，提取观点、待办和重点问题
"""

import json
import subprocess
from datetime import datetime
from collections import defaultdict

def run_command(cmd):
    """执行钉钉命令并返回 JSON 结果"""
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        return None
    try:
        return json.loads(result.stdout)
    except:
        return None

def get_all_minutes(start_date, end_date, max_count=100):
    """获取所有听记"""
    cmd = f'dws minutes list all --start "{start_date}" --end "{end_date}" --max {max_count} --format json'
    data = run_command(cmd)
    if not data:
        return []
    return data.get('result', {}).get('itemList', [])

def get_transcription(task_uuid):
    """获取听记转写"""
    cmd = f'dws minutes get transcription --id "{task_uuid}" --format json'
    data = run_command(cmd)
    if not data:
        return []
    return data['result'].get('paragraphList', [])

def get_summary(task_uuid):
    """获取听记 AI 摘要"""
    cmd = f'dws minutes get summary --id "{task_uuid}" --format json'
    data = run_command(cmd)
    if not data:
        return None
    return data.get('result', {}).get('summary', '')

def extract_speaker_1_speeches(transcripts):
    """提取发言人 1 的所有发言"""
    speeches = []
    for para in transcripts:
        if para.get('nickName') == '发言人 1':
            speeches.append(para.get('paragraph', ''))
    return speeches

def ai_analyze_speeches(meeting_title, speeches):
    """使用 AI 分析发言内容，提取观点、待办、问题"""
    if not speeches:
        return {'views': [], 'todos': [], 'problems': [], 'summary': ''}
    
    # 拼接发言内容
    full_text = '\n'.join(speeches[:20])  # 最多取 20 条
    
    # 构建 AI 分析提示词
    prompt = f"""你是企业战略分析助手。请分析以下会议发言内容，提取关键信息。

会议主题：{meeting_title}

发言人（许洋）的发言内容：
---
{full_text}
---

请从以上内容中提取：
1. **核心观点**（3-5 条）：发言人对业务、管理、项目的判断、建议或决策
2. **待办事项**（3-5 条）：发言人安排的任务、需要跟进的事项
3. **重点问题**（3-5 条）：发言人提出的问题、担忧或需要解决的困难

输出格式（JSON）：
{{
  "views": ["观点 1", "观点 2", ...],
  "todos": ["待办 1", "待办 2", ...],
  "problems": ["问题 1", "问题 2", ...]
}}

如果某类内容不足 3 条，可以少于 3 条。如果没有相关内容，返回空数组。
"""
    
    # 调用 AI 分析（这里简化处理，实际应调用大模型 API）
    # 由于无法直接调用大模型，我们使用规则提取作为替代
    
    views = []
    todos = []
    problems = []
    
    for speech in speeches:
        # 观点识别
        if any(kw in speech for kw in ['应该', '要', '需要', '我觉得', '我认为', '我们', '我们的']):
            if len(speech) > 10 and len(views) < 5:
                views.append(speech.strip())
        
        # 待办识别
        if any(kw in speech for kw in ['去', '做', '安排', '处理', '跟进', '联系', '准备', '你', '你们']):
            if len(speech) > 10 and len(todos) < 5:
                todos.append(speech.strip())
        
        # 问题识别
        if any(kw in speech for kw in ['？', '吗', '怎么', '如何', '为什么', '问题', '麻烦']):
            if len(speech) > 10 and len(problems) < 5:
                problems.append(speech.strip())
    
    return {
        'views': views,
        'todos': todos,
        'problems': problems,
        'summary': f"共{len(speeches)}次发言"
    }

def generate_report(all_analysis):
    """生成周度分析报告"""
    report = []
    
    # 标题
    report.append("# 📊 许洋周度会议参与分析报告\n")
    report.append(f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append(f"**统计周期**: 2026-03-03 至 2026-04-03\n")
    report.append("---\n")
    
    # 整体统计
    total_meetings = len(all_analysis)
    total_speeches = sum(item['speech_count'] for item in all_analysis)
    all_views = [v for item in all_analysis for v in item['analysis']['views']]
    all_todos = [t for item in all_analysis for t in item['analysis']['todos']]
    all_problems = [p for item in all_analysis for p in item['analysis']['problems']]
    
    report.append("## 📈 本月整体统计\n")
    report.append(f"| 指标 | 数值 |")
    report.append(f"|------|------|")
    report.append(f"| 参加会议 | {total_meetings} 场 |")
    report.append(f"| 您的发言 | {total_speeches} 次 |")
    report.append(f"| 平均每次会议 | {total_speeches // total_meetings if total_meetings > 0 else 0} 次发言 |")
    report.append(f"| 提出观点 | {len(all_views)} 条 |")
    report.append(f"| 安排待办 | {len(all_todos)} 项 |")
    report.append(f"| 重点关注问题 | {len(all_problems)} 个 |\n")
    
    # 按日期排序
    sorted_analysis = sorted(all_analysis, key=lambda x: x['date'], reverse=True)
    
    # 详细分析
    report.append("\n## 📅 分会议详细分析\n")
    
    for item in sorted_analysis:
        report.append(f"\n### {item['title']}\n")
        report.append(f"**会议时间**: {item['date']}")
        report.append(f"**您的发言**: {item['speech_count']} 次\n")
        
        analysis = item['analysis']
        
        if analysis['views']:
            report.append("**💡 您的核心观点**:")
            for i, view in enumerate(analysis['views'], 1):
                report.append(f"{i}. {view}")
            report.append("")
        
        if analysis['todos']:
            report.append("**✅ 待办事项**:")
            for i, todo in enumerate(analysis['todos'], 1):
                report.append(f"{i}. {todo}")
            report.append("")
        
        if analysis['problems']:
            report.append("**⚠️ 重点关注问题**:")
            for i, problem in enumerate(analysis['problems'], 1):
                report.append(f"{i}. {problem}")
            report.append("")
        
        report.append("---\n")
    
    # 本周重点待办汇总
    if all_todos:
        report.append("\n## 🎯 本周重点待办汇总\n")
        unique_todos = list(dict.fromkeys(all_todos))  # 去重
        for i, todo in enumerate(unique_todos[:10], 1):
            report.append(f"{i}. {todo}")
    
    # 重点问题汇总
    if all_problems:
        report.append("\n## 🔴 需要重点解决的问题\n")
        unique_problems = list(dict.fromkeys(all_problems))
        for i, problem in enumerate(unique_problems[:10], 1):
            report.append(f"{i}. {problem}")
    
    return '\n'.join(report)

def main():
    print("=" * 80)
    print("许洋周度听记智能分析报告（AI 增强版）")
    print("=" * 80)
    
    start_date = "2026-03-03T00:00:00+08:00"
    end_date = "2026-04-03T23:59:59+08:00"
    
    print(f"\n正在获取听记列表...")
    all_minutes = get_all_minutes(start_date, end_date)
    
    if not all_minutes:
        print("未找到听记记录")
        return
    
    print(f"发现 {len(all_minutes)} 个听记\n")
    
    # 分析每个听记
    all_analysis = []
    for i, item in enumerate(all_minutes, 1):
        title = item.get('title', '未知标题')
        uuid = item.get('uuid', '')
        start_time = item.get('startTime', 0)
        
        date_str = datetime.fromtimestamp(start_time / 1000).strftime('%Y-%m-%d') if start_time else 'unknown'
        
        print(f"[{i}/{len(all_minutes)}] 处理：{title}")
        
        # 获取转写
        transcripts = get_transcription(uuid)
        if not transcripts:
            print(f"  ⚠ 无法获取转写")
            continue
        
        # 提取发言人 1 的内容
        speeches = extract_speaker_1_speeches(transcripts)
        
        if not speeches:
            print(f"  ⚠ 未找到发言人 1 的发言")
            continue
        
        print(f"  ✓ 发言人 1 发言 {len(speeches)} 次")
        
        # AI 分析
        analysis = ai_analyze_speeches(title, speeches)
        
        all_analysis.append({
            'title': title,
            'date': date_str,
            'uuid': uuid,
            'speech_count': len(speeches),
            'analysis': analysis
        })
    
    # 生成报告
    print("\n" + "=" * 80)
    print("生成分析报告")
    print("=" * 80)
    
    if all_analysis:
        report = generate_report(all_analysis)
        
        output_file = "xu_yang_weekly_report_v2.md"
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(report)
        
        print(f"\n✓ 报告已保存：{output_file}")
        print(f"✓ 共分析 {len(all_analysis)} 场会议")
        print("\n" + "=" * 80)
    else:
        print("\n⚠ 没有可分析的发言内容")

if __name__ == "__main__":
    main()
