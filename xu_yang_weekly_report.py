#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
许洋周度听记分析报告生成器
基于"发言人 1=许洋"的规则，分析所有听记中的发言内容
"""

import json
import subprocess
import sys
from datetime import datetime, timedelta
from collections import defaultdict

def run_command(cmd):
    """执行钉钉命令并返回 JSON 结果"""
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"命令执行失败：{cmd}\n错误：{result.stderr}")
        return None
    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError:
        print(f"JSON 解析失败：{result.stdout}")
        return None

def get_all_minutes(start_date, end_date):
    """获取指定时间范围内的所有听记"""
    cmd = f'dws minutes list all --start "{start_date}" --end "{end_date}" --max 50 --format json'
    data = run_command(cmd)
    if not data or 'result' not in data:
        return []
    
    items = data.get('result', {}).get('itemList', [])
    print(f"第一页发现 {len(items)} 个听记")
    
    # 分页获取所有听记
    all_items = items.copy()
    while data.get('result', {}).get('hasMore', False):
        next_token = data['result'].get('nextToken')
        if not next_token:
            break
        
        cmd = f'dws minutes list all --start "{start_date}" --end "{end_date}" --max 50 --offset "{next_token}" --format json'
        data = run_command(cmd)
        if not data or 'result' not in data:
            break
        
        items = data.get('result', {}).get('itemList', [])
        if items:
            print(f"继续获取下一页（offset: {next_token[:20]}...），发现 {len(items)} 个听记")
            all_items.extend(items)
    
    return all_items

def get_transcription(task_uuid):
    """获取听记的完整转写内容"""
    cmd = f'dws minutes get transcription --id "{task_uuid}" --format json'
    data = run_command(cmd)
    if not data or 'result' not in data:
        return []
    return data['result'].get('paragraphList', [])

def analyze_speaker_1_content(transcripts):
    """分析发言人 1 的所有发言内容"""
    speaker_1_paragraphs = []
    
    for para in transcripts:
        if para.get('nickName') == '发言人 1':
            speaker_1_paragraphs.append({
                'text': para.get('paragraph', ''),
                'startTime': para.get('startTime', 0),
                'endTime': para.get('endTime', 0)
            })
    
    return speaker_1_paragraphs

def extract_key_points(paragraphs):
    """从发言中提取关键点、观点和待办"""
    if not paragraphs:
        return {'views': [], 'todos': [], 'problems': []}
    
    # 简单关键词匹配提取观点
    views = []
    todos = []
    problems = []
    
    for p in paragraphs:
        text = p['text']
        
        # 提取观点（包含判断、建议、决策的内容）
        if any(kw in text for kw in ['应该', '要', '需要', '必须', '我觉得', '我认为', '我们']):
            views.append(text)
        
        # 提取待办（包含行动指令的内容）
        if any(kw in text for kw in ['去', '做', '安排', '处理', '跟进', '联系', '准备']):
            todos.append(text)
        
        # 提取问题（疑问句或问题描述）
        if any(kw in text for kw in ['？', '吗', '怎么', '如何', '为什么', '问题']):
            problems.append(text)
    
    return {
        'views': views[:10],  # 最多保留 10 条
        'todos': todos[:10],
        'problems': problems[:10]
    }

def generate_weekly_report(all_analysis):
    """生成周度分析报告"""
    report = []
    report.append("# 许洋周度会议参与分析报告\n")
    report.append(f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n")
    report.append(f"**统计周期**: 2026-03-03 至 2026-04-03\n\n")
    
    # 按周分组
    weekly_data = defaultdict(lambda: {'meetings': 0, 'speeches': 0, 'views': [], 'todos': [], 'problems': []})
    
    for item in all_analysis:
        date_str = item['date']
        week_key = f"第{int(date_str.split('-')[1]) // 7 + 1}周 ({date_str[:7]})"
        
        weekly_data[week_key]['meetings'] += 1
        weekly_data[week_key]['speeches'] += item['speech_count']
        weekly_data[week_key]['views'].extend(item['key_points']['views'])
        weekly_data[week_key]['todos'].extend(item['key_points']['todos'])
        weekly_data[week_key]['problems'].extend(item['key_points']['problems'])
    
    # 汇总统计
    total_meetings = sum(w['meetings'] for w in weekly_data.values())
    total_speeches = sum(w['speeches'] for w in weekly_data.values())
    
    report.append("## 📊 本月整体统计\n")
    report.append(f"- **参加会议总数**: {total_meetings} 场")
    report.append(f"- **您的发言次数**: {total_speeches} 次")
    report.append(f"- **涉及议题**: {len(set(v for w in weekly_data.values() for v in w['views']))} 个\n")
    
    # 分周报告
    report.append("\n## 📅 分周详细分析\n")
    
    for week_key in sorted(weekly_data.keys()):
        data = weekly_data[week_key]
        report.append(f"\n### {week_key}\n")
        report.append(f"- 参加会议：{data['meetings']} 场")
        report.append(f"- 发言次数：{data['speeches']} 次")
        
        if data['views']:
            report.append(f"\n**核心观点**:")
            for i, view in enumerate(data['views'][:5], 1):
                report.append(f"{i}. {view}")
        
        if data['todos']:
            report.append(f"\n**待办事项**:")
            for i, todo in enumerate(data['todos'][:5], 1):
                report.append(f"{i}. {todo}")
        
        if data['problems']:
            report.append(f"\n**重点问题**:")
            for i, problem in enumerate(data['problems'][:5], 1):
                report.append(f"{i}. {problem}")
    
    return '\n'.join(report)

def main():
    print("=" * 80)
    print("许洋周度听记智能分析报告")
    print("=" * 80)
    
    # 获取最近一个月的听记
    start_date = "2026-03-03T00:00:00+08:00"
    end_date = "2026-04-03T23:59:59+08:00"
    
    print(f"\n正在获取 {start_date[:10]} 到 {end_date[:10]} 的听记列表...")
    all_minutes = get_all_minutes(start_date, end_date)
    
    if not all_minutes:
        print("未找到听记记录")
        return
    
    print(f"总共发现 {len(all_minutes)} 个听记\n")
    
    # 分析每个听记
    all_analysis = []
    for i, item in enumerate(all_minutes, 1):
        title = item.get('title', '未知标题')
        uuid = item.get('uuid', '')
        start_time = item.get('startTime', 0)
        
        # 转换时间戳为日期
        if start_time:
            date_str = datetime.fromtimestamp(start_time / 1000).strftime('%Y-%m-%d')
        else:
            date_str = 'unknown'
        
        print(f"[{i}/{len(all_minutes)}] 处理：{title}")
        
        # 获取转写内容
        transcripts = get_transcription(uuid)
        if not transcripts:
            print(f"  ⚠ 无法获取转写内容")
            continue
        
        # 提取发言人 1 的内容
        speaker_1_paras = analyze_speaker_1_content(transcripts)
        
        if not speaker_1_paras:
            print(f"  ⚠ 未找到发言人 1 的发言")
            continue
        
        print(f"  ✓ 发言人 1 发言 {len(speaker_1_paras)} 次")
        
        # 提取关键点
        key_points = extract_key_points(speaker_1_paras)
        
        all_analysis.append({
            'title': title,
            'date': date_str,
            'uuid': uuid,
            'speech_count': len(speaker_1_paras),
            'speeches': speaker_1_paras,
            'key_points': key_points
        })
    
    # 生成报告
    print("\n" + "=" * 80)
    print("生成周度分析报告")
    print("=" * 80)
    
    if all_analysis:
        report = generate_weekly_report(all_analysis)
        
        # 保存报告
        output_file = "xu_yang_weekly_report.md"
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(report)
        
        print(f"\n✓ 报告已保存：{output_file}")
        print("\n" + "=" * 80)
        print("分析完成！")
        print("=" * 80)
    else:
        print("\n⚠ 没有找到发言人 1 的有效发言内容")

if __name__ == "__main__":
    main()
