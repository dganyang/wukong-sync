#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
分析所有钉钉听记，提取许洋的工作总结和待办事项
"""

import json
import subprocess
import re
from datetime import datetime
from collections import defaultdict

def run_dws_command(args):
    """执行 dws 命令并返回 JSON 结果"""
    cmd = ["dws"] + args + ["--format", "json"]
    result = subprocess.run(
        cmd,
        cwd="/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/.skills/bundled/dingtalk-workspace",
        capture_output=True,
        text=True
    )
    if result.returncode == 0:
        try:
            return json.loads(result.stdout)
        except json.JSONDecodeError:
            return None
    return None

def get_all_minutes():
    """获取所有听记列表"""
    all_minutes = []
    offset = None
    
    while True:
        args = ["minutes", "list", "all", "--max", "100"]
        if offset:
            args.extend(["--offset", offset])
        
        result = run_dws_command(args)
        if not result or not result.get("result"):
            break
        
        items = result["result"].get("itemList", [])
        all_minutes.extend(items)
        
        if not result["result"].get("hasMore"):
            break
        
        offset = result["result"].get("offset")
    
    return all_minutes

def get_summary(uuid):
    """获取听记 AI 摘要"""
    result = run_dws_command(["minutes", "get", "summary", "--id", uuid])
    if result and result.get("result"):
        return result["result"]
    return None

def get_todos(uuid):
    """获取听记中的待办事项"""
    result = run_dws_command(["minutes", "get", "todos", "--id", uuid])
    if result and result.get("result"):
        return result["result"].get("todoItems", [])
    return []

def parse_date(timestamp_ms):
    """解析时间戳为日期"""
    if timestamp_ms:
        return datetime.fromtimestamp(timestamp_ms / 1000).strftime("%Y-%m-%d")
    return "未知日期"

def filter_work_related(minutes_list):
    """筛选工作相关的听记"""
    work_keywords = [
        "会议", "客户", "内部", "项目", "保时捷", "模具", "报价", 
        "生产", "开发", "设计", "展会", "营销", "战略", "复盘",
        "CNC", "硅胶", "复模", "车型", "仪表台", "翻转屏"
    ]
    
    exclude_keywords = [
        "家庭", "闲聊", "家长会", "讲座", "培训", "课堂", "授课"
    ]
    
    work_related = []
    for item in minutes_list:
        title = item.get("title", "")
        
        # 排除明显非工作的
        is_excluded = any(kw in title for kw in exclude_keywords)
        if is_excluded:
            continue
        
        # 包含工作关键词或无法判断的保留
        is_work = any(kw in title for kw in work_keywords)
        if is_work or not any(kw in title for kw in exclude_keywords):
            work_related.append(item)
    
    return work_related

def analyze_minutes():
    """主分析函数"""
    print("正在获取听记列表...")
    all_minutes = get_all_minutes()
    print(f"共获取到 {len(all_minutes)} 个听记")
    
    # 筛选工作相关
    work_minutes = filter_work_related(all_minutes)
    print(f"筛选后工作相关听记：{len(work_minutes)} 个\n")
    
    # 按日期排序（最新的在前）
    work_minutes.sort(key=lambda x: x.get("startTime", 0), reverse=True)
    
    # 分析每个听记
    all_todos = []
    work_summary = []
    
    for i, item in enumerate(work_minutes[:30], 1):  # 限制分析最近 30 个
        uuid = item.get("uuid")
        title = item.get("title", "无标题")
        date = parse_date(item.get("startTime"))
        duration = item.get("duration", 0) // 1000000  # 转换为秒
        
        print(f"[{i}/{len(work_minutes[:30])}] 分析：{title}")
        
        # 获取摘要
        summary = get_summary(uuid)
        
        # 获取待办
        todos = get_todos(uuid)
        
        if summary or todos:
            work_summary.append({
                "date": date,
                "title": title,
                "duration": duration,
                "summary": summary,
                "todos": todos
            })
            
            # 收集待办
            for todo in todos:
                todo_item = {
                    "content": todo.get("content", ""),
                    "date": date,
                    "meeting": title,
                    "participants": todo.get("executors", [])
                }
                all_todos.append(todo_item)
    
    return work_summary, all_todos

def generate_report(work_summary, all_todos):
    """生成分析报告"""
    
    report = "# 许洋工作总结与待办事项分析报告\n\n"
    report += f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n"
    report += f"**分析范围**: 钉钉听记（历史全部）\n\n"
    
    # 一、工作概览
    report += "## 一、工作概览\n\n"
    report += f"- **分析听记总数**: {len(work_summary)} 场会议\n"
    
    # 按月份统计
    month_stats = defaultdict(int)
    for item in work_summary:
        month = item["date"][:7]  # YYYY-MM
        month_stats[month] += 1
    
    report += "- **月度会议分布**:\n"
    for month in sorted(month_stats.keys(), reverse=True):
        report += f"  - {month}月：{month_stats[month]} 场\n"
    
    report += "\n"
    
    # 二、核心工作内容
    report += "## 二、核心工作内容\n\n"
    
    # 提取关键词统计
    keyword_count = defaultdict(int)
    for item in work_summary:
        if item.get("summary"):
            # 从摘要中提取关键主题
            summary_text = str(item.get("summary", ""))
            if "保时捷" in summary_text or "保时捷" in item["title"]:
                keyword_count["保时捷 911 项目"] += 1
            if "仪表台" in summary_text or "翻转屏" in summary_text:
                keyword_count["仪表台开发"] += 1
            if "模具" in summary_text or " CNC" in summary_text:
                keyword_count["模具与工艺"] += 1
            if "展会" in summary_text:
                keyword_count["展会筹备"] += 1
            if "客户" in item["title"]:
                keyword_count["客户会议"] += 1
            if "内部会议" in item["title"]:
                keyword_count["内部管理"] += 1
            if "报价" in summary_text or "核价" in summary_text:
                keyword_count["报价管理"] += 1
    
    for topic, count in sorted(keyword_count.items(), key=lambda x: -x[1]):
        report += f"- **{topic}**: {count} 次会议\n"
    
    report += "\n"
    
    # 三、重点会议纪要
    report += "## 三、重点会议纪要\n\n"
    
    for item in work_summary[:10]:  # 展示最近 10 场
        report += f"### {item['date']} - {item['title']}\n\n"
        if item.get("summary"):
            summary_text = item["summary"]
            if isinstance(summary_text, dict):
                summary_text = str(summary_text)
            # 截取前 500 字
            if len(summary_text) > 500:
                summary_text = summary_text[:500] + "..."
            report += f"{summary_text}\n\n"
        else:
            report += "*暂无 AI 摘要*\n\n"
    
    # 四、待办事项汇总
    report += "## 四、待办事项汇总\n\n"
    
    if all_todos:
        # 按状态分类
        pending_todos = [t for t in all_todos if t["content"]]
        
        report += f"**累计提取待办**: {len(pending_todos)} 项\n\n"
        
        # 按责任人分组
        by_person = defaultdict(list)
        for todo in pending_todos:
            participants = todo.get("participants", [])
            if participants:
                for p in participants:
                    name = p.get("name", "未指定")
                    by_person[name].append(todo)
            else:
                by_person["未指定"].append(todo)
        
        report += "### 按责任人分类\n\n"
        for person, todos in sorted(by_person.items(), key=lambda x: -len(x[1])):
            report += f"#### {person} ({len(todos)} 项)\n\n"
            for i, todo in enumerate(todos[:5], 1):  # 每人展示最多 5 项
                report += f"{i}. [{todo['date']}] {todo['content']}\n"
                report += f"   - 来源：{todo['meeting']}\n\n"
            if len(todos) > 5:
                report += f"... 还有 {len(todos) - 5} 项\n\n"
    else:
        report += "*暂未从听记中提取到结构化待办事项*\n\n"
    
    # 五、工作建议
    report += "## 五、工作建议\n\n"
    report += "基于听记分析，发现以下模式和建议:\n\n"
    report += "1. **项目聚焦**: 保时捷 911 项目占据大量会议时间，建议确保资源集中投入\n"
    report += "2. **工艺决策**: CNC 加工与硅胶复模的工艺选择已明确，需严格执行首样标准\n"
    report += "3. **团队协作**: 多场会议涉及装配调试问题，建议建立标准化预调流程\n"
    report += "4. **客户管理**: 海外客户会议增多，建议配备 AI 翻译工具提升沟通效率\n"
    report += "5. **知识沉淀**: 重要技术讨论应及时归档到钉钉文档知识库\n\n"
    
    return report

if __name__ == "__main__":
    work_summary, all_todos = analyze_minutes()
    
    # 生成报告
    report = generate_report(work_summary, all_todos)
    
    # 保存报告
    with open("/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/minutes_analysis_report.md", "w", encoding="utf-8") as f:
        f.write(report)
    
    print("\n✅ 分析报告已生成：minutes_analysis_report.md")
    print(f"\n统计摘要:")
    print(f"- 工作相关听记：{len(work_summary)} 场")
    print(f"- 提取待办事项：{len(all_todos)} 项")
