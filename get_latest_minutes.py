#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
获取最后一篇听记并生成老板视角的总结和待办清单
"""

import json
import subprocess
from datetime import datetime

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
            print(f"JSON 解析失败：{result.stdout[:500]}")
            return None
    else:
        print(f"命令执行失败：{result.stderr[:500]}")
        return None

def get_latest_work_minutes():
    """获取最新的工作相关听记（排除培训、课程等）"""
    result = run_dws_command(["minutes", "list", "all", "--max", "20"])
    if result and result.get("result"):
        items = result["result"].get("itemList", [])
        
        # 排除关键词
        exclude_keywords = ["课堂", "授课", "培训", "讲座", "家庭", "闲聊", "家长会"]
        
        # 按开始时间排序
        items.sort(key=lambda x: x.get("startTime", 0), reverse=True)
        
        # 找到第一个工作相关的听记
        for item in items:
            title = item.get("title", "")
            # 检查是否包含排除关键词
            is_excluded = any(kw in title for kw in exclude_keywords)
            if not is_excluded:
                return item
        
        # 如果没有找到工作相关的，返回第一个
        return items[0] if items else None
    return None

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

def get_transcript(uuid):
    """获取听记转写文本"""
    result = run_dws_command(["minutes", "get", "transcription", "--id", uuid])
    if result and result.get("result"):
        return result["result"].get("sentences", [])
    return []

def parse_date(timestamp_ms):
    """解析时间戳为日期"""
    if timestamp_ms:
        return datetime.fromtimestamp(timestamp_ms / 1000).strftime("%Y-%m-%d %H:%M")
    return "未知日期"

def extract_speakers(transcript):
    """从转写文本中提取发言人信息"""
    speakers = {}
    for sentence in transcript:
        speaker = sentence.get("speaker", {})
        speaker_id = speaker.get("uid", "")
        speaker_name = speaker.get("name", "未知")
        if speaker_id and speaker_id not in speakers:
            speakers[speaker_id] = {
                "name": speaker_name,
                "content": []
            }
        # 收集发言内容
        content = sentence.get("text", "")
        if speaker_id and content:
            speakers[speaker_id]["content"].append(content)
    return speakers

def generate_boss_summary(minutes_item, summary, todos, transcript, speakers):
    """从老板角度生成总结和待办清单"""
    
    title = minutes_item.get("title", "无标题")
    date = parse_date(minutes_item.get("startTime"))
    duration = minutes_item.get("duration", 0) // 1000000  # 转换为秒
    participants = minutes_item.get("participants", [])
    
    report = f"# 听记分析报告：{title}\n\n"
    report += f"**会议时间**: {date}\n"
    report += f"**会议时长**: {duration} 秒\n"
    report += f"**参会人员**: {len(participants)} 人\n\n"
    
    # 一、老板视角的核心总结
    report += "## 一、核心总结（老板视角）\n\n"
    
    if summary:
        # 从老板角度提炼关键信息
        report += "### 1. 关键决策与结论\n\n"
        
        summary_text = str(summary)
        
        # 提取关键业务信息
        business_keywords = {
            "客户": "客户关系",
            "项目": "项目进展",
            "保时捷": "重点项目",
            "模具": "生产准备",
            "报价": "商务谈判",
            "展会": "市场推广",
            "营销": "获客策略",
            "CNC": "工艺方案",
            "硅胶": "生产工艺",
            "复模": "批量生产",
            "收入": "财务目标",
            "成本": "成本控制",
            "团队": "组织建设",
            "招聘": "人才引进"
        }
        
        for keyword, category in business_keywords.items():
            if keyword in summary_text:
                report += f"- **{category}**: 涉及\"{keyword}\"相关讨论\n"
        
        report += f"\n{summary_text}\n\n"
    else:
        report += "*暂无 AI 摘要，需人工回顾会议内容*\n\n"
    
    # 二、各发言人贡献要点
    report += "## 二、团队成员发言要点\n\n"
    
    if speakers:
        for speaker_id, speaker_info in speakers.items():
            name = speaker_info["name"]
            contents = speaker_info["content"]
            
            if len(contents) >= 2:  # 至少有 2 条发言才展示
                report += f"### {name}\n\n"
                
                # 提取关键发言（包含关键词的）
                key_points = []
                for content in contents[:10]:  # 限制每人最多 10 条
                    if len(content) > 10:  # 过滤太短的
                        key_points.append(content)
                
                if key_points:
                    for i, point in enumerate(key_points[:5], 1):  # 展示最多 5 条
                        report += f"{i}. {point}\n"
                    if len(key_points) > 5:
                        report += f"... 还有 {len(key_points) - 5} 条发言\n"
                report += "\n"
    else:
        report += "*无法识别发言人信息*\n\n"
    
    # 三、待办事项清单（按责任人分类）
    report += "## 三、待办事项清单\n\n"
    
    if todos:
        # 按责任人分组
        by_person = {}
        for todo in todos:
            content = todo.get("content", "")
            executors = todo.get("executors", [])
            deadline = todo.get("deadline", "")
            
            if executors:
                for executor in executors:
                    name = executor.get("name", "未指定")
                    if name not in by_person:
                        by_person[name] = []
                    by_person[name].append({
                        "content": content,
                        "deadline": deadline
                    })
            else:
                if "未指定" not in by_person:
                    by_person["未指定"] = []
                by_person["未指定"].append({
                    "content": content,
                    "deadline": deadline
                })
        
        # 输出每个责任人的待办
        for person, items in sorted(by_person.items(), key=lambda x: -len(x[1])):
            report += f"### {person}（{len(items)} 项待办）\n\n"
            
            for i, item in enumerate(items, 1):
                deadline_str = ""
                if item["deadline"]:
                    try:
                        deadline_dt = datetime.fromtimestamp(item["deadline"] / 1000)
                        deadline_str = deadline_dt.strftime("%m-%d")
                    except:
                        deadline_str = ""
                
                report += f"{i}. **{item['content']}**"
                if deadline_str:
                    report += f" `[{deadline_str} 前完成]`"
                report += "\n\n"
    else:
        report += "*暂未从听记中提取到结构化待办事项*\n\n"
    
    # 四、老板行动建议
    report += "## 四、老板行动建议\n\n"
    
    report += "基于本次会议内容，建议您关注以下事项：\n\n"
    
    # 根据内容给出建议
    action_items = []
    
    if summary:
        summary_text = str(summary).lower()
        
        if any(kw in summary_text for kw in ["客户", "接待", "跟进"]):
            action_items.append("📌 **客户管理**: 检查 CRM 系统，确保重要客户信息已录入并安排跟进")
        
        if any(kw in summary_text for kw in ["项目", "进度", "交付"]):
            action_items.append("📌 **项目管控**: 查看项目看板，确认关键节点是否按期推进")
        
        if any(kw in summary_text for kw in ["报价", "核价", "成本"]):
            action_items.append("📌 **商务决策**: 审核报价单，确认利润率符合公司标准")
        
        if any(kw in summary_text for kw in ["招聘", "团队", "人员"]):
            action_items.append("📌 **团队建设**: 跟进招聘进度，确保关键岗位人员到位")
        
        if any(kw in summary_text for kw in ["展会", "营销", "抖音"]):
            action_items.append("📌 **市场拓展**: 检查营销计划执行情况，确保获客目标达成")
        
        if any(kw in summary_text for kw in ["模具", " CNC", "工艺", "样品"]):
            action_items.append("📌 **生产质量**: 关注首样质量，确保符合客户标准后再量产")
    
    if not action_items:
        action_items.append("📌 **常规跟进**: 检查各部门待办事项执行进度")
    
    for action in action_items:
        report += f"{action}\n"
    
    report += "\n---\n\n"
    report += f"*报告生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M')}*\n"
    
    return report

def main():
    print("正在获取最新工作相关听记...")
    
    # 获取最新工作相关听记
    latest_minutes = get_latest_work_minutes()
    
    if not latest_minutes:
        print("❌ 未找到听记记录")
        return
    
    uuid = latest_minutes.get("uuid")
    title = latest_minutes.get("title", "无标题")
    print(f"找到最新听记：{title}")
    
    # 获取摘要
    print("正在获取 AI 摘要...")
    summary = get_summary(uuid)
    
    # 获取待办
    print("正在提取待办事项...")
    todos = get_todos(uuid)
    
    # 获取转写文本
    print("正在获取转写文本...")
    transcript = get_transcript(uuid)
    
    # 提取发言人
    speakers = extract_speakers(transcript) if transcript else {}
    
    # 生成报告
    print("正在生成分析报告...")
    report = generate_boss_summary(latest_minutes, summary, todos, transcript, speakers)
    
    # 保存报告
    output_path = "/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/latest_minutes_boss_report.md"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(report)
    
    print(f"\n✅ 分析报告已生成：{output_path}")
    print(f"\n统计信息:")
    print(f"- 听记标题：{title}")
    print(f"- 待办事项：{len(todos)} 项")
    print(f"- 发言人：{len(speakers)} 位")
    print(f"- 转写句子：{len(transcript)} 句")

if __name__ == "__main__":
    main()
