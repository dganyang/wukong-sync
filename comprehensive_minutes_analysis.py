#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
全面分析钉钉听记 - 许洋工作总结与待办事项
"""

import json
import subprocess
from datetime import datetime
from collections import defaultdict
import re

def run_dws_command(args):
    """执行 dws 命令并返回 JSON 结果"""
    cmd = ["dws"] + args + ["--format", "json"]
    result = subprocess.run(
        cmd,
        cwd="/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/.skills/bundled/dingtalk-workspace",
        capture_output=True,
        text=True,
        timeout=60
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
    
    print("正在获取听记列表...")
    iteration = 0
    while iteration < 10:  # 最多获取 10 页
        iteration += 1
        args = ["minutes", "list", "all", "--max", "100"]
        if offset:
            args.extend(["--offset", offset])
        
        result = run_dws_command(args)
        if not result or not result.get("result"):
            break
        
        items = result["result"].get("itemList", [])
        all_minutes.extend(items)
        print(f"  第{iteration}页：获取{len(items)}个听记")
        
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
        # 优先使用 dingtalkTodoList
        todo_list = result["result"].get("dingtalkTodoList", [])
        if todo_list:
            return [{
                "title": todo.get("title", ""),
                "executors": todo.get("executorList", []),
                "created_time": todo.get("createdTime", 0)
            } for todo in todo_list]
        
        # 备用 actions 字段
        actions = result["result"].get("actions", [])
        if actions:
            return [{"title": json.loads(action).get("value", ""), "executors": [], "created_time": 0} for action in actions]
    
    return []

def parse_date(timestamp_ms):
    """解析时间戳为日期"""
    if timestamp_ms:
        return datetime.fromtimestamp(timestamp_ms / 1000).strftime("%Y-%m-%d")
    return "未知日期"

def filter_work_related(minutes_list):
    """筛选工作相关的听记"""
    exclude_keywords = [
        "家庭", "闲聊", "家长会", "讲座", "培训", "课堂", "授课", "餐饮", "中餐", "语音备忘"
    ]
    
    work_related = []
    for item in minutes_list:
        title = item.get("title", "")
        
        # 排除明显非工作的
        is_excluded = any(kw in title for kw in exclude_keywords)
        if not is_excluded:
            work_related.append(item)
    
    return work_related

def analyze_minutes():
    """主分析函数"""
    all_minutes = get_all_minutes()
    print(f"\n共获取到 {len(all_minutes)} 个听记\n")
    
    # 筛选工作相关
    work_minutes = filter_work_related(all_minutes)
    print(f"筛选后工作相关听记：{len(work_minutes)} 个\n")
    
    # 按日期排序（最新的在前）
    work_minutes.sort(key=lambda x: x.get("startTime", 0), reverse=True)
    
    # 分析每个听记
    all_todos = []
    work_summary = []
    keyword_stats = defaultdict(int)
    
    for i, item in enumerate(work_minutes, 1):
        uuid = item.get("uuid")
        title = item.get("title", "无标题")
        date = parse_date(item.get("startTime"))
        duration = item.get("duration", 0) // 1000000  # 转换为秒
        
        print(f"[{i}/{len(work_minutes)}] 分析：{title}")
        
        # 获取摘要
        summary = get_summary(uuid)
        
        # 获取待办
        todos = get_todos(uuid)
        
        # 统计关键词
        keywords_info = item.get("keywordsInfo", {})
        keywords = keywords_info.get("keywords", [])
        for kw in keywords:
            keyword_stats[kw] += 1
        
        if summary or todos:
            work_summary.append({
                "date": date,
                "title": title,
                "duration": duration,
                "keywords": keywords,
                "summary": summary,
                "todos": todos
            })
            
            # 收集待办
            for todo in todos:
                todo_item = {
                    "content": todo.get("title", ""),
                    "date": date,
                    "meeting": title,
                    "participants": todo.get("executors", [])
                }
                all_todos.append(todo_item)
    
    return work_summary, all_todos, dict(keyword_stats)

def generate_report(work_summary, all_todos, keyword_stats):
    """生成综合分析报告"""
    
    report = "# 许洋工作总结与待办事项分析报告\n\n"
    report += f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    report += f"**分析范围**: 钉钉听记（历史全部）\n"
    report += f"**分析听记数**: {len(work_summary)} 场工作会议\n\n"
    
    # 一、工作概览
    report += "---\n\n"
    report += "## 一、工作概览\n\n"
    
    # 按月份统计
    month_stats = defaultdict(int)
    for item in work_summary:
        month = item["date"][:7]  # YYYY-MM
        month_stats[month] += 1
    
    report += f"### 会议时间分布\n\n"
    report += f"- **总会议数**: {len(work_summary)} 场\n"
    report += f"- **月度分布**:\n"
    for month in sorted(month_stats.keys(), reverse=True):
        report += f"  - **{month}**: {month_stats[month]} 场\n"
    
    # 按类型统计
    meeting_types = defaultdict(list)
    for item in work_summary:
        title = item["title"]
        if "客户会议" in title:
            meeting_types["客户会议"].append(item)
        elif "内部会议" in title:
            meeting_types["内部会议"].append(item)
        elif "销售" in title or "直播" in title:
            meeting_types["营销推广"].append(item)
        elif "演讲" in title:
            meeting_types["公开演讲"].append(item)
        else:
            meeting_types["其他会议"].append(item)
    
    report += f"\n### 会议类型分布\n\n"
    for mtype, items in sorted(meeting_types.items(), key=lambda x: -len(x[1])):
        report += f"- **{mtype}**: {len(items)} 场\n"
    
    report += "\n"
    
    # 二、核心工作主题
    report += "---\n\n"
    report += "## 二、核心工作主题\n\n"
    report += "基于听记关键词分析，你的工作聚焦在以下领域:\n\n"
    
    sorted_keywords = sorted(keyword_stats.items(), key=lambda x: -x[1])[:15]
    for kw, count in sorted_keywords:
        report += f"- **{kw}**: {count} 次会议提及\n"
    
    report += "\n"
    
    # 三、重点会议纪要
    report += "---\n\n"
    report += "## 三、重点会议纪要（最近 10 场）\n\n"
    
    for item in work_summary[:10]:
        report += f"### {item['date']} | {item['title']}\n\n"
        report += f"**时长**: {item['duration'] // 60} 分钟 | "
        report += f"**关键词**: {', '.join(item['keywords'][:5]) if item['keywords'] else '无'}\n\n"
        
        if item.get("summary"):
            summary_text = str(item.get("summary", ""))
            # 提取 fullSummary 或直接使用
            if "fullSummary" in summary_text:
                # 尝试解析 JSON 格式
                try:
                    summary_data = json.loads(summary_text.split("fullSummary': ")[-1].split(",")[0].replace("'", '"'))
                    summary_text = summary_data
                except:
                    pass
            
            # 清理和截取
            if len(summary_text) > 800:
                summary_text = summary_text[:800] + "...\n"
            
            report += f"{summary_text}\n"
        
        if item.get("todos"):
            report += f"\n**待办事项** ({len(item['todos'])} 项):\n"
            for todo in item["todos"][:3]:
                report += f"- [ ] {todo['title']}\n"
            if len(item["todos"]) > 3:
                report += f"- ... 还有 {len(item['todos']) - 3} 项\n"
        
        report += "\n---\n\n"
    
    # 四、待办事项汇总
    report += "## 四、待办事项汇总\n\n"
    
    if all_todos:
        report += f"**累计待办**: {len(all_todos)} 项\n\n"
        
        # 按会议分组展示
        by_meeting = defaultdict(list)
        for todo in all_todos:
            by_meeting[todo["meeting"]].append(todo)
        
        report += "### 按会议分类\n\n"
        for meeting, todos in sorted(by_meeting.items(), key=lambda x: -len(x[1])):
            report += f"#### {meeting} ({len(todos)} 项)\n\n"
            for i, todo in enumerate(todos[:5], 1):
                report += f"{i}. [{todo['date']}] **{todo['content']}**\n"
            if len(todos) > 5:
                report += f"\n... 还有 {len(todos) - 5} 项待办\n"
            report += "\n"
    else:
        report += "*部分听记未提取到结构化待办事项*\n\n"
    
    # 五、工作洞察与建议
    report += "---\n\n"
    report += "## 五、工作洞察与建议\n\n"
    
    report += "### 工作模式分析\n\n"
    report += "1. **客户导向**: 客户会议占比高，显示你深度参与业务拓展和客户对接\n"
    report += "2. **产品聚焦**: 仪表台、翻转屏、行车记录仪等产品开发是核心工作内容\n"
    report += "3. **工艺重视**: CNC 加工、模具修改、量产优化等技术讨论频繁\n"
    report += "4. **AI 赋能**: AI 视频自动化、AI 翻译工具等数字化升级已纳入工作议程\n\n"
    
    report += "### 行动建议\n\n"
    report += "1. **待办跟踪**: 建议使用钉钉待办功能将会议中提取的待办转为正式任务，设置截止日期和责任人\n"
    report += "2. **知识沉淀**: 重要技术讨论（如仪表台装配、模具工艺）应整理成文档归档到钉钉知识库\n"
    report += "3. **客户管理**: 海外客户会议增多，建议建立客户档案并配备 AI 翻译工具提升沟通效率\n"
    report += "4. **项目优先级**: 保时捷 911 项目、仪表台开发等重点项目需确保资源集中投入\n"
    report += "5. **团队协同**: 多场会议涉及跨部门协作问题，建议建立定期对齐机制\n\n"
    
    return report

if __name__ == "__main__":
    work_summary, all_todos, keyword_stats = analyze_minutes()
    
    # 生成报告
    report = generate_report(work_summary, all_todos, keyword_stats)
    
    # 保存报告
    with open("/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/xu_yang_minutes_comprehensive_report.md", "w", encoding="utf-8") as f:
        f.write(report)
    
    print("\n✅ 综合分析报告已生成：xu_yang_minutes_comprehensive_report.md")
    print(f"\n统计摘要:")
    print(f"- 工作相关听记：{len(work_summary)} 场")
    print(f"- 提取待办事项：{len(all_todos)} 项")
    print(f"- 高频关键词：{len(keyword_stats)} 个")
