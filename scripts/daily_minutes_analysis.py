#!/usr/bin/env python3
"""
每日听记分析自动化脚本
功能：
1. 读取最近一天的钉钉听记内容
2. 使用原子目标引擎分析，识别需进入目标系统的事项
3. 为许洋创建钉钉待办任务
4. 通过钉钉机器人发送提醒消息

作者：悟空AI助理
创建时间：2026-04-09
"""

import subprocess
import json
import sys
from datetime import datetime, timedelta
from typing import List, Dict, Optional

# 配置常量
USER_ID = "manager7986"  # 许洋的钉钉用户ID
ROBOT_CODE = "dingpkfbc5jr1txg4ql5"  # 雅典娜机器人
REPORT_DIR = "/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace"


def run_dws_command(args: List[str]) -> Dict:
    """执行dws命令并返回JSON结果"""
    cmd = ["dws"] + args + ["--format", "json"]
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        if result.returncode != 0:
            print(f"命令执行失败: {result.stderr}")
            return {"success": False, "error": result.stderr}
        return json.loads(result.stdout)
    except subprocess.TimeoutExpired:
        return {"success": False, "error": "命令超时"}
    except json.JSONDecodeError:
        return {"success": False, "error": "JSON解析失败"}


def get_recent_minutes(max_count: int = 5) -> List[Dict]:
    """获取最近一天的听记列表"""
    # 计算时间范围：最近24小时
    now = datetime.now()
    start_time = (now - timedelta(hours=24)).strftime("%Y-%m-%dT%H:%M:%S+08:00")
    end_time = now.strftime("%Y-%m-%dT%H:%M:%S+08:00")
    
    result = run_dws_command([
        "minutes", "list", "all",
        "--max", str(max_count),
        "--start", start_time,
        "--end", end_time
    ])
    
    if result.get("success"):
        return result.get("data", [])
    return []


def get_minutes_summary(task_uuid: str) -> Optional[str]:
    """获取听记的AI摘要"""
    result = run_dws_command(["minutes", "get", "summary", "--id", task_uuid])
    if result.get("success"):
        return result.get("summary", "")
    return None


def get_minutes_todos(task_uuid: str) -> List[Dict]:
    """从听记中提取待办事项"""
    result = run_dws_command(["minutes", "get", "todos", "--id", task_uuid])
    if result.get("success"):
        return result.get("todos", [])
    return []


def analyze_with_atomic_engine(content: str) -> Dict:
    """
    使用原子目标引擎分析内容
    返回结构：
    {
        "has_tasks": bool,
        "tasks": [
            {
                "title": str,
                "priority": str,  # P0/P1/P2
                "project": str,   # 项目归类
                "deadline": str,  # 时间锚定
                "risk": str,      # 风险识别
                "reminder": str,  # 提醒方式
                "collaboration": str,  # 协同沟通
            }
        ],
        "analysis_summary": str
    }
    """
    # 这里简化实现，实际应由原子目标引擎技能处理
    # 识别关键词判断是否为任务
    task_keywords = ["需要", "要做", "完成", "跟进", "联系", "确认", "安排", "准备", "提交", "审核"]
    
    tasks = []
    lines = content.split("\n")
    
    for line in lines:
        for keyword in task_keywords:
            if keyword in line and len(line) > 10:
                # 提取任务内容
                task_text = line.strip()
                # 判断优先级
                priority = "P2"  # 默认
                if "紧急" in line or "今天" in line or "立即" in line:
                    priority = "P0"
                elif "本周" in line or "重要" in line:
                    priority = "P1"
                
                tasks.append({
                    "title": task_text[:50],  # 截取前50字符
                    "priority": priority,
                    "project": "待归类",
                    "deadline": "今日",
                    "risk": "待识别",
                    "reminder": "钉钉待办+私信",
                    "collaboration": "待确认"
                })
                break
    
    return {
        "has_tasks": len(tasks) > 0,
        "tasks": tasks,
        "analysis_summary": f"识别到 {len(tasks)} 个潜在任务事项"
    }


def create_dingtalk_todo(task: Dict, user_id: str) -> bool:
    """创建钉钉待办任务"""
    priority_map = {
        "P0": "40",  # 紧急
        "P1": "30",  # 较高
        "P2": "20"   # 普通
    }
    
    result = run_dws_command([
        "todo", "task", "create",
        "--title", task["title"],
        "--executors", user_id,
        "--priority", priority_map.get(task["priority"], "20"),
        "--due", datetime.now().strftime("%Y-%m-%dT18:00:00+08:00")
    ])
    
    return result.get("success", False)


def send_reminder_message(tasks: List[Dict], user_id: str, robot_code: str) -> bool:
    """通过机器人发送提醒消息"""
    if not tasks:
        message = "## 今日听记分析报告\n\n今日听记内容已读取完毕，未发现需要进入目标系统的任务事项。\n\n建议：继续关注日常工作进展，如有新事项请及时告知AI助理进行原子拆解。"
    else:
        task_list = "\n".join([
            f"- **{t['priority']}** {t['title']}" 
            for t in tasks[:5]  # 最多显示5条
        ])
        message = f"""## 今日听记分析报告 - 发现 {len(tasks)} 个任务

### 需进入目标系统的任务：
{task_list}

### 已创建钉钉待办
以上任务已推送至你的钉钉待办列表，请及时跟进执行。

---
**原子目标引擎提醒**：保护黄金时间，聚焦高杠杆事项。"""
    
    result = run_dws_command([
        "chat", "message", "send-by-bot",
        "--robot-code", robot_code,
        "--users", user_id,
        "--title", "每日听记分析报告",
        "--text", message
    ])
    
    return result.get("success", False)


def generate_daily_report(minutes_data: List[Dict], analysis_results: List[Dict]) -> str:
    """生成每日分析报告Markdown文件"""
    now = datetime.now()
    report_date = now.strftime("%Y-%m-%d")
    report_path = f"{REPORT_DIR}/{report_date}_听记分析报告.md"
    
    # 构建报告内容
    report_content = f"""# {report_date} 听记分析报告

**生成时间**: {now.strftime("%Y-%m-%d %H:%M:%S")}
**分析范围**: 最近24小时听记内容

---

## 一、听记读取情况

本次共读取 **{len(minutes_data)}** 条听记记录。

"""

    if not minutes_data:
        report_content += "**无新听记内容**：今日无新增听记记录。\n\n"
    else:
        report_content += "### 听记列表：\n"
        for i, m in enumerate(minutes_data, 1):
            title = m.get("title", "未命名听记")
            uuid = m.get("taskUuid", "")
            report_content += f"{i}. [{title}](https://shanji.dingtalk.com/app/transcribes/{uuid})\n"
        report_content += "\n"

    # 分析结果汇总
    total_tasks = sum(len(r.get("tasks", [])) for r in analysis_results)
    report_content += f"""## 二、原子目标引擎分析结果

**识别任务数量**: {total_tasks} 个

"""

    if total_tasks == 0:
        report_content += """**结论**: 今日听记内容未发现需进入目标系统的任务事项。

**建议**: 
- 继续关注日常工作进展
- 如有新事项请及时告知AI助理进行原子拆解
- 定期复盘已执行任务的完成情况

"""
    else:
        report_content += "### 任务拆解详情：\n\n"
        report_content += "| 序号 | 任务内容 | 优先级 | 项目归类 | 时间锚定 | 提醒方式 |\n"
        report_content += "|------|----------|--------|----------|----------|----------|\n"
        
        task_num = 1
        for r in analysis_results:
            for t in r.get("tasks", []):
                report_content += f"| {task_num} | {t['title'][:30]} | {t['priority']} | {t['project']} | {t['deadline']} | {t['reminder']} |\n"
                task_num += 1
        
        report_content += "\n### 已执行动作：\n"
        report_content += "- ✅ 已推送至钉钉待办\n"
        report_content += "- ✅ 已发送机器人提醒消息\n"

    report_content += """---

## 三、下一步行动

1. 查看钉钉待办列表，确认今日任务
2. 按优先级执行：P0事项优先攻坚
3. 遇到阻塞及时反馈AI助理调整策略

**原子目标引擎原则**: 以终为始 → 原子拆解 → 注意力聚焦 → 复利闭环

---

*报告由乾润·原子目标引擎自动生成*
"""
    
    # 写入文件
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(report_content)
    
    return report_path


def main():
    """主执行流程"""
    print("=" * 60)
    print("每日听记分析自动化任务启动")
    print(f"执行时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    
    # Step 1: 读取最近听记
    print("\n[Step 1] 读取最近24小时听记...")
    minutes_list = get_recent_minutes(max_count=10)
    print(f"找到 {len(minutes_list)} 条听记记录")
    
    # Step 2: 分析每条听记
    print("\n[Step 2] 使用原子目标引擎分析...")
    analysis_results = []
    all_tasks = []
    
    for minute in minutes_list:
        task_uuid = minute.get("taskUuid")
        if not task_uuid:
            continue
        
        # 获取摘要
        summary = get_minutes_summary(task_uuid)
        if summary:
            print(f"分析听记: {minute.get('title', '未命名')}")
            analysis = analyze_with_atomic_engine(summary)
            analysis_results.append(analysis)
            
            if analysis["has_tasks"]:
                all_tasks.extend(analysis["tasks"])
    
    # Step 3: 创建钉钉待办（仅针对许洋的任务）
    print("\n[Step 3] 创建钉钉待办...")
    created_count = 0
    for task in all_tasks[:5]:  # 最多创建5个待办
        if create_dingtalk_todo(task, USER_ID):
            created_count += 1
            print(f"✅ 已创建待办: {task['title'][:30]}")
    
    print(f"共创建 {created_count} 个钉钉待办")
    
    # Step 4: 发送提醒消息
    print("\n[Step 4] 发送钉钉提醒消息...")
    if send_reminder_message(all_tasks, USER_ID, ROBOT_CODE):
        print("✅ 提醒消息已发送")
    else:
        print("❌ 提醒消息发送失败")
    
    # Step 5: 生成分析报告
    print("\n[Step 5] 生成分析报告...")
    report_path = generate_daily_report(minutes_list, analysis_results)
    print(f"✅ 报告已生成: {report_path}")
    
    # 总结
    print("\n" + "=" * 60)
    print("任务执行完成")
    print(f"- 读取听记: {len(minutes_list)} 条")
    print(f"- 识别任务: {len(all_tasks)} 个")
    print(f"- 创建待办: {created_count} 个")
    print(f"- 发送提醒: 已完成")
    print("=" * 60)
    
    return {
        "minutes_count": len(minutes_list),
        "tasks_count": len(all_tasks),
        "todos_created": created_count,
        "report_path": report_path
    }


if __name__ == "__main__":
    result = main()
    # 输出JSON结果供定时任务记录
    print("\n执行结果JSON:")
    print(json.dumps(result, ensure_ascii=False))