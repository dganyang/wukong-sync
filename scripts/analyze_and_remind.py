#!/usr/bin/env python3
"""
分析待办数据并发送提醒消息
"""

import subprocess
import json
from datetime import datetime
from collections import Counter

# 配置常量
USER_ID = "manager7986"  # 许洋的钉钉用户ID
ROBOT_CODE = "dingdwqpkdvyay8zon6w"  # 乾润AI头子机器人

def run_dws_command(args: list) -> dict:
    """执行dws命令并返回JSON结果"""
    cmd = ["dws"] + args + ["--format", "json"]
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        if result.returncode != 0:
            return {"success": False, "error": result.stderr}
        return json.loads(result.stdout)
    except subprocess.TimeoutExpired:
        return {"success": False, "error": "命令超时"}
    except json.JSONDecodeError:
        return {"success": False, "error": "JSON解析失败"}

def analyze_todos():
    """分析待办数据"""
    # 查询待办列表
    result = run_dws_command([
        "todo", "task", "list",
        "--page", "1",
        "--size", "50",
        "--status", "false"
    ])
    
    if not result.get("result"):
        print("无法获取待办数据")
        return None
    
    todos = result.get("result", {}).get("todoCards", [])
    
    # 当前时间
    now = datetime.now()
    now_ts = int(now.timestamp() * 1000)
    
    # 分类统计
    overdue_tasks = []  # 逾期任务
    p0_urgent = []      # P0紧急 (priority >= 40)
    p1_important = []   # P1重要 (priority >= 30)
    p2_normal = []      # P2普通 (priority < 30)
    
    # 按类型统计
    type_counter = Counter()
    
    for task in todos:
        subject = task.get("subject", "未知任务")
        priority = task.get("priority", 20)
        due_time = task.get("dueTime", 0)
        task_id = task.get("taskId", "")
        
        # 提取任务类型
        if "物料采购单" in subject:
            type_counter["物料采购单"] += 1
        elif "外发加工单" in subject:
            type_counter["外发加工单"] += 1
        elif "供应商对账" in subject:
            type_counter["供应商对账"] += 1
        elif "钉盘" in subject:
            type_counter["钉盘优化"] += 1
        else:
            type_counter["其他"] += 1
        
        # 判断是否逾期
        is_overdue = due_time < now_ts
        
        task_info = {
            "subject": subject,
            "priority": priority,
            "dueTime": due_time,
            "taskId": task_id,
            "is_overdue": is_overdue
        }
        
        if is_overdue:
            overdue_tasks.append(task_info)
        else:
            # 按优先级分类
            if priority >= 40:
                p0_urgent.append(task_info)
            elif priority >= 30:
                p1_important.append(task_info)
            else:
                p2_normal.append(task_info)
    
    return {
        "total": len(todos),
        "overdue": overdue_tasks,
        "p0_urgent": p0_urgent,
        "p1_important": p1_important,
        "p2_normal": p2_normal,
        "type_stats": dict(type_counter)
    }

def generate_reminder_message(analysis: dict) -> str:
    """生成提醒消息"""
    now = datetime.now()
    time_str = now.strftime("%H:%M")
    
    message_parts = [f"## 📋 任务跟进提醒 ({time_str})"]
    
    # 总览
    total = analysis["total"]
    overdue_count = len(analysis["overdue"])
    message_parts.append(f"\n**待办总览**: 共 {total} 个未完成待办")
    
    # 逾期任务警告（P0级别）
    if overdue_count > 0:
        message_parts.append("\n\n### 🔴 P0 紧急警告 - 逾期任务")
        message_parts.append(f"\n**发现 {overdue_count} 个逾期任务，需立即处理！**")
        
        # 按类型分组展示逾期任务
        overdue_types = Counter()
        for task in analysis["overdue"]:
            subject = task["subject"]
            if "物料采购单" in subject:
                overdue_types["物料采购单"] += 1
            elif "外发加工单" in subject:
                overdue_types["外发加工单"] += 1
            elif "供应商对账" in subject:
                overdue_types["供应商对账"] += 1
            else:
                overdue_types["其他"] += 1
        
        message_parts.append("\n逾期任务分布：")
        for type_name, count in overdue_types.most_common():
            message_parts.append(f"- **{type_name}**: {count} 个")
        
        message_parts.append("\n\n⚠️ **建议**: 这些审批流程已超过截止时间，请优先处理以避免影响生产进度。")
    
    # P1重要任务
    p1_count = len(analysis["p1_important"])
    if p1_count > 0:
        message_parts.append("\n\n### 🟡 P1 重要任务")
        for task in analysis["p1_important"][:5]:
            message_parts.append(f"\n- {task['subject']}")
        if p1_count > 5:
            message_parts.append(f"\n- ... 还有 {p1_count - 5} 个重要任务")
    
    # P2普通任务
    p2_count = len(analysis["p2_normal"])
    if p2_count > 0:
        message_parts.append("\n\n### 🟢 P2 普通任务")
        for task in analysis["p2_normal"][:3]:
            message_parts.append(f"\n- {task['subject']}")
        if p2_count > 3:
            message_parts.append(f"\n- ... 还有 {p2_count - 3} 个普通任务")
    
    # 任务类型统计
    type_stats = analysis["type_stats"]
    message_parts.append("\n\n### 📊 待办类型分布")
    for type_name, count in sorted(type_stats.items(), key=lambda x: -x[1]):
        message_parts.append(f"\n- {type_name}: {count} 个")
    
    # 进度反馈请求
    message_parts.append("\n\n---")
    message_parts.append("\n\n### 📝 进度反馈请求")
    message_parts.append("\n\n请回复以下信息：")
    message_parts.append("\n1. **已完成**: 今天完成了哪些任务？")
    message_parts.append("\n2. **进行中**: 当前正在处理什么？")
    message_parts.append("\n3. **阻塞点**: 有没有遇到困难或卡点？")
    message_parts.append("\n\n**回复格式示例**:")
    message_parts.append("\n```")
    message_parts.append("\n已完成：XXX审批已通过")
    message_parts.append("\n进行中：正在处理YYY采购单")
    message_parts.append("\n阻塞：ZZZ需要等待供应商确认")
    message_parts.append("\n```")
    message_parts.append("\n\n---")
    message_parts.append("\n\n*原子目标引擎原则: 注意力聚焦 → 高杠杆产出*")
    
    return "".join(message_parts)

def send_reminder(message: str) -> dict:
    """发送提醒消息"""
    result = run_dws_command([
        "chat", "message", "send-by-bot",
        "--robot-code", ROBOT_CODE,
        "--users", USER_ID,
        "--title", "任务跟进提醒",
        "--text", message
    ])
    
    return result

def main():
    """主执行流程"""
    print("=" * 60)
    print("每日任务提醒分析")
    print(f"执行时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    
    # Step 1: 分析待办数据
    print("\n[Step 1] 分析待办数据...")
    analysis = analyze_todos()
    
    if not analysis:
        print("分析失败")
        return
    
    print(f"总待办数: {analysis['total']}")
    print(f"逾期任务: {len(analysis['overdue'])} 个")
    print(f"P0紧急: {len(analysis['p0_urgent'])} 个")
    print(f"P1重要: {len(analysis['p1_important'])} 个")
    print(f"P2普通: {len(analysis['p2_normal'])} 个")
    print(f"\n类型分布:")
    for type_name, count in analysis["type_stats"].items():
        print(f"  - {type_name}: {count}")
    
    # Step 2: 生成提醒消息
    print("\n[Step 2] 生成提醒消息...")
    message = generate_reminder_message(analysis)
    print(f"消息长度: {len(message)} 字符")
    
    # Step 3: 发送提醒
    print("\n[Step 3] 发送钉钉提醒...")
    result = send_reminder(message)
    
    if result.get("success"):
        process_key = result.get("result", {}).get("processQueryKey", "")
        print(f"✅ 提醒消息已发送")
        print(f"processQueryKey: {process_key}")
    else:
        print(f"❌ 发送失败: {result.get('error', '未知错误')}")
    
    # 总结
    print("\n" + "=" * 60)
    print("任务提醒完成")
    print("=" * 60)
    
    return {
        "total": analysis["total"],
        "overdue": len(analysis["overdue"]),
        "p1": len(analysis["p1_important"]),
        "p2": len(analysis["p2_normal"]),
        "message_sent": result.get("success", False),
        "process_key": result.get("result", {}).get("processQueryKey", "")
    }

if __name__ == "__main__":
    result = main()
    print("\n执行结果JSON:")
    print(json.dumps(result, ensure_ascii=False, indent=2))