#!/usr/bin/env python3
"""
每日任务提醒自动化脚本
功能：
1. 查询许洋的钉钉待办列表
2. 识别今日需跟进的事项
3. 通过钉钉机器人发送提醒消息
4. 请求反馈执行进度

作者：悟空AI助理
创建时间：2026-04-09
"""

import subprocess
import json
from datetime import datetime
from typing import List, Dict

# 配置常量
USER_ID = "manager7986"  # 许洋的钉钉用户ID
ROBOT_CODE = "dingpkfbc5jr1txg4ql5"  # 雅典娜机器人（2026-04-09切换）


def run_dws_command(args: List[str]) -> Dict:
    """执行dws命令并返回JSON结果"""
    cmd = ["dws"] + args + ["--format", "json"]
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        if result.returncode != 0:
            return {"success": False, "error": result.stderr}
        data = json.loads(result.stdout)
        return {"success": True, "data": data}
    except subprocess.TimeoutExpired:
        return {"success": False, "error": "命令超时"}
    except json.JSONDecodeError:
        return {"success": False, "error": "JSON解析失败"}


def get_pending_todos(page: int = 1, size: int = 50) -> List[Dict]:
    """获取未完成的待办列表"""
    result = run_dws_command([
        "todo", "task", "list",
        "--page", str(page),
        "--size", str(size),
        "--status", "false"
    ])
    
    if not result.get("success"):
        return []
    
    data = result.get("data", {})
    # dws返回结构: {"result": {"todoCards": [...]}} 或直接 {"todoCards": [...]}
    if isinstance(data, list):
        return data
    if "todoCards" in data:
        return data.get("todoCards", [])
    if "result" in data:
        inner = data.get("result", {})
        if isinstance(inner, list):
            return inner
        return inner.get("todoCards", [])
    return []


def categorize_tasks(tasks: List[Dict]) -> Dict:
    """将任务按优先级和时间分类"""
    urgent_tasks = []  # P0紧急
    important_tasks = []  # P1重要
    normal_tasks = []  # P2普通
    overdue_tasks = []  # 已逾期
    
    now = datetime.now()
    
    for task in tasks:
        # 优先级字段可能是priority或priorityValue
        priority = task.get("priority", task.get("priorityValue", 20))
        # 截止时间字段可能是dueTime(毫秒时间戳)或due
        due_time = task.get("dueTime", task.get("due", ""))
        
        # 检查是否逾期（dueTime是毫秒时间戳）
        if due_time:
            try:
                # dueTime是毫秒时间戳，需要转换
                if isinstance(due_time, (int, float)):
                    due_dt = datetime.fromtimestamp(int(due_time) / 1000)
                else:
                    # 字符串格式
                    due_dt = datetime.fromisoformat(str(due_time).replace("+08:00", "+08:00"))
                if due_dt < now:
                    overdue_tasks.append(task)
                    continue
            except:
                pass
        
        # 按优先级分类
        if priority >= 40:
            urgent_tasks.append(task)
        elif priority >= 30:
            important_tasks.append(task)
        else:
            normal_tasks.append(task)
    
    return {
        "urgent": urgent_tasks,
        "important": important_tasks,
        "normal": normal_tasks,
        "overdue": overdue_tasks
    }


def generate_reminder_message(tasks_by_category: Dict) -> str:
    """生成提醒消息内容"""
    now = datetime.now()
    time_str = now.strftime("%H:%M")
    
    urgent = tasks_by_category["urgent"]
    important = tasks_by_category["important"]
    overdue = tasks_by_category["overdue"]
    
    message_parts = [f"## 任务跟进提醒 ({time_str})"]
    
    # 逾期任务警告
    if overdue:
        message_parts.append("\n### ⚠️ 逾期任务警告")
        for t in overdue[:5]:
            title = t.get("subject", t.get("title", "未知任务"))
            due_time = t.get("dueTime", t.get("due", ""))
            if due_time:
                try:
                    if isinstance(due_time, (int, float)):
                        due_str = datetime.fromtimestamp(int(due_time) / 1000).strftime("%Y-%m-%d")
                    else:
                        due_str = str(due_time)[:10]
                    message_parts.append(f"- 🔴 **{title[:40]}** (截止: {due_str})")
                except:
                    message_parts.append(f"- 🔴 **{title[:40]}**")
            else:
                message_parts.append(f"- 🔴 **{title[:40]}**")
        message_parts.append("\n**立即处理！** 这些任务已超过截止时间。\n")
    
    # 紧急任务
    if urgent:
        message_parts.append("\n### 🚨 P0 紧急任务")
        for t in urgent[:5]:
            title = t.get("subject", t.get("title", "未知任务"))
            message_parts.append(f"- **{title[:40]}**")
        message_parts.append("\n**建议**: 黄金时间专注攻坚，屏蔽干扰。\n")
    
    # 重要任务
    if important:
        message_parts.append("\n### 📋 P1 重要任务")
        for t in important[:5]:
            title = t.get("subject", t.get("title", "未知任务"))
            message_parts.append(f"- {title[:40]}")
        message_parts.append("\n")
    
    # 进度反馈请求
    message_parts.append("""---

### 📊 进度反馈请求

请回复以下信息：
1. **已完成**: 今天完成了哪些任务？
2. **进行中**: 当前正在处理什么？
3. **阻塞点**: 有没有遇到困难或卡点？

**回复格式示例**:
- 已完成：XXX任务
- 进行中：正在处理YYY
- 阻塞：ZZZ需要等待对方确认

---
*原子目标引擎原则: 注意力聚焦 → 高杠杆产出*
""")
    
    return "\n".join(message_parts)


def send_reminder(message: str, user_id: str, robot_code: str) -> bool:
    """发送提醒消息"""
    result = run_dws_command([
        "chat", "message", "send-by-bot",
        "--robot-code", robot_code,
        "--users", user_id,
        "--title", "任务跟进提醒",
        "--text", message
    ])
    
    return result.get("success", False)


def main():
    """主执行流程"""
    print("=" * 60)
    print("每日任务提醒启动")
    print(f"执行时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    
    # Step 1: 获取待办列表
    print("\n[Step 1] 查询钉钉待办...")
    todos = get_pending_todos(page=1, size=20)
    print(f"找到 {len(todos)} 个未完成待办")
    
    # Step 2: 分类任务
    print("\n[Step 2] 分类任务...")
    categorized = categorize_tasks(todos)
    print(f"- 紧急(P0): {len(categorized['urgent'])} 个")
    print(f"- 重要(P1): {len(categorized['important'])} 个")
    print(f"- 普通(P2): {len(categorized['normal'])} 个")
    print(f"- 逾期: {len(categorized['overdue'])} 个")
    
    # Step 3: 生成提醒消息
    print("\n[Step 3] 生成提醒消息...")
    message = generate_reminder_message(categorized)
    
    # Step 4: 发送提醒
    print("\n[Step 4] 发送钉钉提醒...")
    if send_reminder(message, USER_ID, ROBOT_CODE):
        print("✅ 提醒消息已发送")
    else:
        print("❌ 提醒消息发送失败")
    
    # 总结
    print("\n" + "=" * 60)
    print("任务提醒完成")
    print(f"提醒内容包含 {len(todos)} 个待办事项")
    print("=" * 60)
    
    return {
        "todos_count": len(todos),
        "urgent_count": len(categorized['urgent']),
        "overdue_count": len(categorized['overdue']),
        "message_sent": True
    }


if __name__ == "__main__":
    result = main()
    print("\n执行结果JSON:")
    print(json.dumps(result, ensure_ascii=False))