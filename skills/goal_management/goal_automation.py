#!/usr/bin/env python3
"""
乾润科技目标管理系统 - 自动化脚本
功能：定时推送、进度同步、待办集成
"""

import json
import os
import subprocess
import sys
from datetime import datetime, timedelta

BASE_ID = "N7dx2rn0Jb2NP0p3S6PEmMOoJMGjLRb3"
TABLE_GOALS = "yCCSYWY"
TABLE_WEEKLY = "8cqzyyi"


def run_dws_command(cmd: str) -> dict:
    """执行dws命令并返回JSON结果"""
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            timeout=30
        )
        return json.loads(result.stdout)
    except Exception as e:
        print(f"Command failed: {e}")
        return {}


def get_progress_data():
    """获取进度数据"""
    cmd = f'dws aitable record query --base-id {BASE_ID} --table-id {TABLE_GOALS} --format json'
    return run_dws_command(cmd)


def generate_progress_bar(rate: float, length: int = 20) -> str:
    """生成进度条"""
    filled = int(length * rate / 100)
    bar = '█' * filled + '░' * (length - filled)
    return f"[{bar}] {rate:.1f}%"


def get_status_emoji(rate: float) -> str:
    """根据完成率返回状态表情"""
    if rate >= 100:
        return "🎉"
    elif rate >= 80:
        return "🟢"
    elif rate >= 60:
        return "🟡"
    elif rate >= 40:
        return "🟠"
    else:
        return "🔴"


def push_daily_goals():
    """推送每日目标"""
    today = datetime.now().strftime('%Y-%m-%d')
    
    # 获取进度
    data = get_progress_data()
    records = data.get('data', {}).get('records', [])
    
    annual_rate = 0
    q2_rate = 0
    
    for record in records:
        cells = record.get('cells', {})
        goal_name = cells.get('8h98RpE', '')
        goal_type = cells.get('DocWWkh', '')
        
        if goal_type == '年度目标':
            annual_rate = cells.get('ovKWnDp', 0)
        elif goal_type == '季度目标' and 'Q2' in goal_name:
            q2_rate = cells.get('ovKWnDp', 0)
    
    # 构建消息
    message = f"""
📊 **乾润科技目标日报** ({today})

{get_status_emoji(annual_rate)} **年度目标** (1000万)
{generate_progress_bar(annual_rate)}

{get_status_emoji(q2_rate)} **Q2季度目标** (300万)
{generate_progress_bar(q2_rate)}

💡 **今日重点**
• 跟进高价值客户线索
• 推进系统自动化建设
• 完成今日待办事项

📱 **快速操作**
• 查看完整表格：https://alidocs.dingtalk.com/i/nodes/{BASE_ID}
• 语音录入待办：@Clawbot 待办：xxx
"""
    
    # 发送到钉钉（使用bot_broadcast）
    send_to_dingtalk(message)


def push_weekly_goals():
    """推送周目标"""
    today = datetime.now()
    week_start = today - timedelta(days=today.weekday())
    week_end = week_start + timedelta(days=6)
    
    message = f"""
📅 **乾润科技周目标** ({week_start.strftime('%m/%d')}-{week_end.strftime('%m/%d')})

🎯 **本周关键目标**
• 新客户拓展：2个有效线索
• 项目交付：保时捷911内饰项目
• 系统建设：Clawbot技能优化
• 团队协同：周计划同步

📊 **上周回顾**
请查看AI表格了解上周完成情况

🔗 **表格入口**：https://alidocs.dingtalk.com/i/nodes/{BASE_ID}
"""
    
    send_to_dingtalk(message)


def sync_dingtalk_todos():
    """同步钉钉待办"""
    # 获取钉钉待办
    cmd = 'dws todo daily summary --format json'
    data = run_dws_command(cmd)
    
    todos = data.get('data', {}).get('todos', [])
    new_todos = []
    
    for todo in todos:
        # 只同步未完成的
        if todo.get('status') != 'done':
            new_todos.append({
                'title': todo.get('subject', ''),
                'deadline': todo.get('dueTime', ''),
                'priority': '高' if todo.get('priority') == 'high' else '中'
            })
    
    if new_todos:
        print(f"发现 {len(new_todos)} 条待办需要同步")
        # TODO: 写入每日任务表
    else:
        print("没有新的待办需要同步")


def send_to_dingtalk(message: str):
    """发送消息到钉钉"""
    # 使用bot_broadcast发送
    cmd = f'dws chat bot broadcast --message "{message}" --format json'
    run_dws_command(cmd)


def main():
    """主入口"""
    if len(sys.argv) < 2:
        print("Usage: python goal_automation.py <command>")
        print("Commands: daily, weekly, sync")
        return
    
    command = sys.argv[1]
    
    if command == "daily":
        push_daily_goals()
    elif command == "weekly":
        push_weekly_goals()
    elif command == "sync":
        sync_dingtalk_todos()
    else:
        print(f"Unknown command: {command}")


if __name__ == "__main__":
    main()
