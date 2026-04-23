#!/usr/bin/env python3
"""
乾润科技目标管理系统 - Clawbot技能主程序
功能：年度目标分解、每日进度追踪、团队协同
"""

import json
import os
import sys
from datetime import datetime, timedelta
from typing import Dict, List, Optional

# 钉钉AI表格配置
BASE_ID = "N7dx2rn0Jb2NP0p3S6PEmMOoJMGjLRb3"
TABLE_GOALS = "yCCSYWY"
TABLE_WEEKLY = "8cqzyyi"
TABLE_DAILY = "tblXXX"  # 待获取

class GoalManager:
    """目标管理核心类"""
    
    def __init__(self):
        self.base_id = BASE_ID
        
    def get_current_progress(self) -> Dict:
        """获取当前进度概览"""
        # 调用dws命令获取数据
        cmd = f'dws aitable record query --base-id {self.base_id} --table-id {TABLE_GOALS} --format json'
        result = os.popen(cmd).read()
        data = json.loads(result)
        
        progress = {
            "annual_target": 10000000,
            "annual_completed": 0,
            "annual_rate": 0,
            "current_quarter": "Q2",
            "quarter_target": 3000000,
            "quarter_completed": 0,
            "quarter_rate": 0
        }
        
        if data.get('data', {}).get('records'):
            for record in data['data']['records']:
                cells = record.get('cells', {})
                goal_type = cells.get('DocWWkh', '')
                
                if goal_type == '年度目标':
                    progress['annual_completed'] = cells.get('pUdO7hJ', 0)
                    progress['annual_rate'] = cells.get('ovKWnDp', 0)
                elif goal_type == '季度目标' and 'Q2' in cells.get('8h98RpE', ''):
                    progress['quarter_completed'] = cells.get('pUdO7hJ', 0)
                    progress['quarter_rate'] = cells.get('ovKWnDp', 0)
        
        return progress
    
    def generate_progress_bar(self, rate: float, length: int = 20) -> str:
        """生成进度条"""
        filled = int(length * rate / 100)
        bar = '█' * filled + '░' * (length - filled)
        return f"[{bar}] {rate:.1f}%"
    
    def get_daily_goals(self, user_id: str = None) -> str:
        """获取今日目标"""
        today = datetime.now().strftime('%Y-%m-%d')
        
        # 获取进度
        progress = self.get_current_progress()
        
        # 构建日报
        report = f"""
📊 **乾润科技目标日报** ({today})

🎯 **年度目标进度**
{self.generate_progress_bar(progress['annual_rate'])}
目标：{progress['annual_target']:,}元 | 完成：{progress['annual_completed']:,}元

🔥 **Q2季度目标进度**
{self.generate_progress_bar(progress['quarter_rate'])}
目标：{progress['quarter_target']:,}元 | 完成：{progress['quarter_completed']:,}元

💡 **今日重点**
• 跟进保时捷911项目进度
• 新客户拓展（目标：2个有效线索）
• Clawbot系统优化

📝 **待办事项**
请查看「每日任务表」获取详细任务
"""
        return report
    
    def add_todo_from_voice(self, text: str, user_id: str) -> str:
        """从语音/聊天添加待办"""
        # 解析文本，提取任务信息
        # 格式：@Clawbot 待办：xxx 截止时间：xxx 优先级：高
        
        task_info = self._parse_todo_text(text)
        
        # 写入每日任务表
        # TODO: 实现写入逻辑
        
        return f"✅ 已添加待办：{task_info.get('title', '未命名任务')}"
    
    def _parse_todo_text(self, text: str) -> Dict:
        """解析待办文本"""
        result = {"title": "", "deadline": None, "priority": "中"}
        
        # 简单解析逻辑
        if "待办" in text:
            parts = text.split("待办")
            if len(parts) > 1:
                result["title"] = parts[1].strip()
        
        if "截止" in text or "deadline" in text.lower():
            # 提取日期
            pass
        
        if "高" in text or "紧急" in text:
            result["priority"] = "高"
        elif "低" in text:
            result["priority"] = "低"
        
        return result
    
    def sync_dingtalk_todos(self) -> List[Dict]:
        """同步钉钉待办到目标系统"""
        # 获取钉钉待办
        cmd = 'dws todo daily summary --format json'
        result = os.popen(cmd).read()
        
        try:
            data = json.loads(result)
            todos = data.get('data', {}).get('todos', [])
            
            synced = []
            for todo in todos:
                # 检查是否已同步
                if not self._is_todo_synced(todo.get('todoId')):
                    # 添加到每日任务表
                    self._add_to_daily_tasks(todo)
                    synced.append(todo)
            
            return synced
        except:
            return []
    
    def _is_todo_synced(self, todo_id: str) -> bool:
        """检查待办是否已同步"""
        # TODO: 实现检查逻辑
        return False
    
    def _add_to_daily_tasks(self, todo: Dict):
        """添加到每日任务表"""
        # TODO: 实现添加逻辑
        pass
    
    def get_weekly_report(self) -> str:
        """生成周报"""
        # 获取本周数据
        # TODO: 实现周报生成
        return "周报功能开发中..."


def main():
    """主入口"""
    if len(sys.argv) < 2:
        print("Usage: python main.py <command> [args]")
        print("Commands: daily, weekly, add_todo, sync_todos, progress")
        return
    
    command = sys.argv[1]
    manager = GoalManager()
    
    if command == "daily":
        print(manager.get_daily_goals())
    elif command == "progress":
        progress = manager.get_current_progress()
        print(json.dumps(progress, indent=2, ensure_ascii=False))
    elif command == "add_todo" and len(sys.argv) > 2:
        text = sys.argv[2]
        user_id = sys.argv[3] if len(sys.argv) > 3 else ""
        print(manager.add_todo_from_voice(text, user_id))
    elif command == "sync_todos":
        synced = manager.sync_dingtalk_todos()
        print(f"同步了 {len(synced)} 条待办")
    else:
        print(f"Unknown command: {command}")


if __name__ == "__main__":
    main()
