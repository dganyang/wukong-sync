#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
钉钉听记智能分析脚本
功能：
1. 批量获取最近一个月的听记转写原文
2. 提取许洋的所有发言内容
3. 按周聚合分析：观点提炼、待办事项、重点问题
4. 生成《许洋本周会议参与分析报告》
"""

import json
import subprocess
import sys
from datetime import datetime, timedelta
from collections import defaultdict

def run_dws_command(cmd):
    """执行 dws 命令并返回 JSON 结果"""
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"命令执行失败：{cmd}")
        print(f"错误：{result.stderr}")
        return None
    
    try:
        data = json.loads(result.stdout)
        if data.get('success'):
            return data.get('result', {})
        else:
            print(f"DWS 错误：{data.get('errorMsg', 'Unknown error')}")
            return None
    except json.JSONDecodeError as e:
        print(f"JSON 解析错误：{e}")
        print(f"输出：{result.stdout[:500]}")
        return None

def get_all_minutes(start_date, end_date):
    """获取指定时间段内的所有听记"""
    print(f"正在获取 {start_date} 到 {end_date} 的听记列表...")
    
    cmd = f'dws minutes list all --start "{start_date}" --end "{end_date}" --max 50 --format json'
    result = run_dws_command(cmd)
    
    if not result:
        return []
    
    items = result.get('itemList', [])
    print(f"发现 {len(items)} 个听记")
    
    # 如果有更多，继续分页获取
    offset = result.get('offset')
    while result.get('hasMore') and offset:
        print(f"继续获取下一页（offset: {offset[:20]}...）...")
        cmd = f'dws minutes list all --start "{start_date}" --end "{end_date}" --max 50 --offset "{offset}" --format json'
        result = run_dws_command(cmd)
        
        if result:
            items.extend(result.get('itemList', []))
            offset = result.get('offset')
        else:
            break
    
    return items

def get_transcription(uuid):
    """获取听记的完整转写原文"""
    cmd = f'dws minutes get transcription --id "{uuid}" --format json'
    result = run_dws_command(cmd)
    return result

def get_todos(uuid):
    """获取听记中提取的待办事项"""
    cmd = f'dws minutes get todos --id "{uuid}" --format json'
    result = run_dws_command(cmd)
    return result if result else []

def extract_xu_yang_speech(transcription_data):
    """从转写数据中提取许洋的发言"""
    if not transcription_data:
        return []
    
    xu_yang_lines = []
    lines = transcription_data if isinstance(transcription_data, list) else []
    
    for line in lines:
        speaker = line.get('speakerName', '') or line.get('speaker', '')
        text = line.get('text', '') or line.get('content', '')
        timestamp = line.get('timestamp', line.get('time', 0))
        
        # 匹配许洋的各种可能称呼
        if '许洋' in speaker or '许总' in speaker or 'yang' in speaker.lower():
            xu_yang_lines.append({
                'speaker': speaker,
                'text': text,
                'timestamp': timestamp
            })
    
    return xu_yang_lines

def analyze_speech_content(speech_lines):
    """分析发言内容，提取观点和待办"""
    if not speech_lines:
        return {'views': [], 'todos': [], 'issues': []}
    
    views = []
    todos = []
    issues = []
    
    for line in speech_lines:
        text = line['text']
        
        # 简单规则提取待办（包含"要"、"需要"、"安排"、"负责"等词）
        if any(keyword in text for keyword in ['要', '需要', '安排', '负责', '去', '完成']):
            todos.append(text)
        
        # 提取问题（包含"问题"、"风险"、"注意"、"解决"等词）
        if any(keyword in text for keyword in ['问题', '风险', '注意', '解决', '困难', '挑战']):
            issues.append(text)
        
        # 其余视为观点陈述
        if len(text) > 10:  # 过滤太短的回复
            views.append(text)
    
    return {
        'views': views[:20],  # 限制数量
        'todos': todos,
        'issues': issues
    }

def generate_weekly_report(weekly_data, week_start, week_end):
    """生成周度分析报告"""
    report = []
    report.append("=" * 80)
    report.append(f"📊 许洋本周会议参与分析报告")
    report.append(f"时间范围：{week_start} 至 {week_end}")
    report.append("=" * 80)
    report.append("")
    
    total_meetings = weekly_data['meeting_count']
    total_speech = weekly_data['total_speech_count']
    
    report.append("## 📈 核心数据")
    report.append(f"- 参加会议：**{total_meetings}** 场")
    report.append(f"- 个人发言：**{total_speech}** 次")
    report.append(f"- 产生待办：**{len(weekly_data['todos'])}** 项")
    report.append(f"- 重点关注问题：**{len(weekly_data['issues'])}** 个")
    report.append("")
    
    if weekly_data['meetings']:
        report.append("## 📋 参会清单")
        for meeting in weekly_data['meetings']:
            report.append(f"- {meeting['title']} ({meeting['date']})")
        report.append("")
    
    if weekly_data['views']:
        report.append("## 💬 主要观点")
        for i, view in enumerate(weekly_data['views'][:10], 1):
            report.append(f"{i}. {view}")
        report.append("")
    
    if weekly_data['todos']:
        report.append("## ✅ 待办事项")
        for i, todo in enumerate(weekly_data['todos'], 1):
            report.append(f"{i}. {todo}")
        report.append("")
    
    if weekly_data['issues']:
        report.append("## 🔴 重点问题")
        for i, issue in enumerate(weekly_data['issues'], 1):
            report.append(f"{i}. {issue}")
        report.append("")
    
    report.append("=" * 80)
    report.append("报告生成时间：" + datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    report.append("=" * 80)
    
    return "\n".join(report)

def main():
    # 计算最近一个月的时间范围
    end_date = datetime.now()
    start_date = end_date - timedelta(days=30)
    
    start_str = start_date.strftime("%Y-%m-%dT00:00:00+08:00")
    end_str = end_date.strftime("%Y-%m-%dT23:59:59+08:00")
    
    print("=" * 80)
    print("钉钉听记智能分析系统")
    print("=" * 80)
    
    # Step 1: 获取所有听记
    minutes_list = get_all_minutes(start_str, end_str)
    
    if not minutes_list:
        print("未找到听记记录")
        return
    
    # Step 2: 按周分组
    weekly_reports = defaultdict(lambda: {
        'meeting_count': 0,
        'total_speech_count': 0,
        'views': [],
        'todos': [],
        'issues': [],
        'meetings': []
    })
    
    # Step 3: 逐个处理听记
    for i, minute in enumerate(minutes_list, 1):
        uuid = minute.get('uuid')
        title = minute.get('title', '无标题')
        start_time = minute.get('startTime', 0)
        
        if not uuid:
            continue
        
        print(f"\n[{i}/{len(minutes_list)}] 处理：{title}")
        
        # 计算所属周
        if start_time:
            meeting_date = datetime.fromtimestamp(start_time / 1000)
            week_key = meeting_date.strftime("%Y-W%W")
            date_str = meeting_date.strftime("%Y-%m-%d")
        else:
            week_key = "unknown"
            date_str = "未知日期"
        
        # 获取转写原文
        transcription = get_transcription(uuid)
        
        # 提取许洋的发言
        xu_yang_speech = extract_xu_yang_speech(transcription)
        
        if xu_yang_speech:
            analysis = analyze_speech_content(xu_yang_speech)
            
            weekly_reports[week_key]['meeting_count'] += 1
            weekly_reports[week_key]['total_speech_count'] += len(xu_yang_speech)
            weekly_reports[week_key]['views'].extend(analysis['views'])
            weekly_reports[week_key]['todos'].extend(analysis['todos'])
            weekly_reports[week_key]['issues'].extend(analysis['issues'])
            weekly_reports[week_key]['meetings'].append({
                'title': title,
                'date': date_str,
                'speech_count': len(xu_yang_speech)
            })
            
            print(f"  ✓ 提取许洋发言 {len(xu_yang_speech)} 条")
        else:
            print(f"  ⚠ 未找到许洋的发言")
    
    # Step 4: 生成周度报告
    print("\n" + "=" * 80)
    print("生成周度分析报告")
    print("=" * 80)
    
    all_reports = []
    for week_key in sorted(weekly_reports.keys()):
        data = weekly_reports[week_key]
        # 解析周键为日期范围
        year, week_num = week_key.split('-W')
        week_start = datetime.strptime(f"{year}-W{week_num}-1", "%Y-W%W-%w")
        week_end = week_start + timedelta(days=6)
        
        report = generate_weekly_report(data, week_start.strftime("%Y-%m-%d"), week_end.strftime("%Y-%m-%d"))
        all_reports.append(report)
        
        # 保存单个周报告
        report_file = f"xu_yang_weekly_report_{week_key}.md"
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write(report)
        print(f"✓ 已保存：{report_file}")
    
    # Step 5: 生成汇总报告
    summary_report = "\n\n".join(all_reports)
    summary_file = "xu_yang_monthly_summary.md"
    with open(summary_file, 'w', encoding='utf-8') as f:
        f.write(summary_report)
    
    print(f"\n✓ 汇总报告已保存：{summary_file}")
    print("=" * 80)
    print("分析完成！")
    print("=" * 80)

if __name__ == '__main__':
    main()
