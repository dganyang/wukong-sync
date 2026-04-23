#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
从听记AI摘要中智能提取任务型内容并归类到公司事项总表
"""

import json
import subprocess
import re
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional, Tuple

# 配置
BASE_ID = "NZQYprEoWoAbgB1GTqwdayzpJ1waOeDk"  # 公司事项总表
TABLE_ID = "JcmCLyS"  # 待办事项表
ONE_MONTH_AGO = datetime.now() - timedelta(days=30)

# 分类体系（5大类）
CATEGORIES = {
    "生产工艺优化": ["工艺", "CNC", "硅胶", "复模", "模具", "生产", "加工", "调试", "装配", "左舵", "仪表台", "翻转屏", "烧焊", "涂油墨"],
    "营销工作": ["客户", "展会", "营销", "抖音", "获客", "报价", "销售", "市场", "直播", "私域", "账号"],
    "流程管理优化": ["流程", "系统", "AI", "自动化", "表格", "工具", "效率", "数字化", "SOP", "规范", "追溯"],
    "人事": ["招聘", "培训", "团队", "人员", "分工", "考核", "协作"],
    "管理杂事": ["会议", "行政", "财务", "采购", "其他", "中餐", "餐饮"]
}

def run_dws_command(args: List[str]) -> Optional[Any]:
    """执行 dws 命令并返回 JSON 结果"""
    cmd = ["dws"] + args + ["--format", "json"]
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=60
        )
        if result.returncode == 0:
            return json.loads(result.stdout)
        else:
            print(f"命令执行失败: {' '.join(cmd)}")
            print(f"错误: {result.stderr[:200]}")
            return None
    except Exception as e:
        print(f"执行命令出错: {e}")
        return None

def get_recent_minutes() -> List[Dict]:
    """获取近一个月的听记列表"""
    print("🎙️ 正在获取听记列表...")
    all_minutes = []
    offset = None
    
    while True:
        args = ["minutes", "list", "all", "--max", "100"]
        if offset:
            args.extend(["--offset", str(offset)])
        
        result = run_dws_command(args)
        if not result or not result.get("result"):
            break
        
        items = result["result"].get("itemList", [])
        all_minutes.extend(items)
        
        if not result["result"].get("hasMore"):
            break
        
        offset = result["result"].get("offset")
    
    # 筛选近一个月的工作相关听记
    exclude_keywords = ["家庭", "闲聊", "家长会", "讲座", "课堂", "授课"]
    
    recent_work_minutes = []
    for item in all_minutes:
        start_time_ms = item.get("startTime", 0)
        if start_time_ms:
            start_date = datetime.fromtimestamp(start_time_ms / 1000)
            if start_date < ONE_MONTH_AGO:
                continue
        
        title = item.get("title", "")
        
        # 排除明显非工作场景
        if any(kw in title for kw in exclude_keywords):
            continue
        
        recent_work_minutes.append(item)
    
    print(f"✅ 获取到 {len(recent_work_minutes)} 个近一个月的工作听记\n")
    return recent_work_minutes

def get_summary_from_minutes(uuid: str) -> Optional[str]:
    """获取听记摘要文本"""
    result = run_dws_command(["minutes", "get", "summary", "--id", uuid])
    if result and result.get("result"):
        summary_data = result["result"]
        # 尝试提取fullSummary字段
        if isinstance(summary_data, dict):
            full_summary = summary_data.get("fullSummary", "")
            if full_summary:
                return full_summary
            # 如果没有fullSummary，返回整个dict的字符串表示
            return str(summary_data)
        return str(summary_data)
    return None

def extract_tasks_from_summary(summary_text: str, meeting_title: str) -> List[Dict]:
    """从摘要文本中提取任务型内容"""
    tasks = []
    
    if not summary_text:
        return tasks
    
    # 清理文本
    clean_text = re.sub(r'!\[.*?\]\(.*?\)', '', summary_text)  # 移除图片标记
    clean_text = re.sub(r'>\s*', '', clean_text)  # 移除引用标记
    
    # 查找任务模式
    task_patterns = [
        r'(?:需|需要|要|必须|应|建议|计划|安排|准备|跟进|处理|解决|完成|优化|建立|完善|招聘|采购)(?:要)?[\s:：]*([^\n。]{5,50})',
        r'(?:明确|确认|确定|决定)[\s:：]*([^\n。]{5,50})',
        r'([^\n。]{5,50})(?:需|需要|要|必须|应)',
    ]
    
    for pattern in task_patterns:
        matches = re.finditer(pattern, clean_text)
        for match in matches:
            task_text = match.group(1).strip()
            # 过滤掉太短或无意义的
            if len(task_text) >= 5 and not any(stop in task_text for stop in ["本次", "围绕", "展开", "讨论", "涉及"]):
                tasks.append({
                    "content": task_text,
                    "source": "摘要提取"
                })
    
    # 去重（基于相似度）
    unique_tasks = []
    seen_contents = set()
    for task in tasks:
        content_key = task["content"][:30]
        if content_key not in seen_contents:
            seen_contents.add(content_key)
            unique_tasks.append(task)
    
    return unique_tasks[:5]  # 每个听记最多提取5个任务

def classify_todo(content: str, meeting_title: str) -> Tuple[str, str]:
    """对待办事项进行分类"""
    text = content + " " + meeting_title
    
    # 遍历分类关键词，找到最匹配的大类
    best_category = "管理杂事"
    max_matches = 0
    
    for category, keywords in CATEGORIES.items():
        matches = sum(1 for kw in keywords if kw in text)
        if matches > max_matches:
            max_matches = matches
            best_category = category
    
    # 尝试提取小类
    subcategory = ""
    if "保时捷" in text or "911" in text:
        subcategory = "保时捷项目"
    elif "仪表台" in text or "翻转屏" in text:
        subcategory = "仪表台开发"
    elif "模具" in text:
        subcategory = "模具开发"
    elif "CNC" in text or "数控" in text:
        subcategory = "CNC加工"
    elif "展会" in text:
        subcategory = "展会筹备"
    elif "客户" in text and ("接待" in text or "跟进" in text):
        subcategory = "客户接待"
    elif "报价" in text or "核价" in text:
        subcategory = "报价管理"
    elif "AI" in text or "自动化" in text:
        subcategory = "AI系统"
    elif "招聘" in text:
        subcategory = "人员招聘"
    elif "抖音" in text or "直播" in text:
        subcategory = "新媒体运营"
    elif "电路" in text or "测试" in text:
        subcategory = "技术测试"
    elif "装配" in text or "调试" in text:
        subcategory = "装配调试"
    
    return best_category, subcategory

def determine_priority(content: str, category: str) -> str:
    """确定优先级"""
    if any(kw in content for kw in ["紧急", "立即", "今天", "尽快", "必须", "首样"]):
        return "高"
    elif any(kw in content for kw in ["后续", "有空", "考虑", "规划"]):
        return "低"
    else:
        # 根据类别默认优先级
        if category in ["生产工艺优化", "营销工作"]:
            return "中"
        else:
            return "中"

def add_todo_to_table(todo_content: str, executor_name: str, 
                      deadline: Optional[str], priority: str,
                      source_meeting: str, category: str, 
                      subcategory: str, related_project: str = "") -> bool:
    """将待办事项添加到公司事项总表"""
    
    # 构建记录数据（使用 cells 而非 fields）
    cells = {
        "K2PqJyL": todo_content,  # 待办事项 (text)
        "JK8avK0": priority,  # 优先级 (singleSelect)
        "gD4Jh3Q": "待处理",  # 状态 (singleSelect)
        "K6hlduu": source_meeting,  # 来源听记 (text)
        "jlo6nrg": category,  # 大类 (singleSelect)
        "8WF4yLf": subcategory,  # 小类 (text)
        "RaWF1qs": related_project,  # 关联项目 (text)
    }
    
    # 如果有负责人
    if executor_name:
        cells["tahRVUZ"] = [{"name": executor_name}]  # user类型
    
    # 如果有截止时间
    if deadline:
        cells["3LNGgOQ"] = deadline  # date类型
    
    record_data = {"cells": cells}
    
    # 调用 API 添加记录
    result = run_dws_command([
        "aitable", "record", "create",
        "--base-id", BASE_ID,
        "--table-id", TABLE_ID,
        "--records", json.dumps([record_data], ensure_ascii=False)
    ])
    
    if result and result.get("status") == "success":
        return True
    else:
        print(f"  ⚠️ 添加失败: {todo_content[:50]}...")
        if result:
            print(f"     错误: {result.get('error', {})}")
        return False

def main():
    print("=" * 70)
    print("📋 从听记AI摘要中智能提取待办事项并归类")
    print("=" * 70)
    print(f"时间范围: {ONE_MONTH_AGO.strftime('%Y-%m-%d')} 至今\n")
    
    # 1. 获取近一个月的听记
    minutes_list = get_recent_minutes()
    
    if not minutes_list:
        print("❌ 未找到近一个月的工作听记")
        return
    
    # 2. 逐个听记提取任务
    all_extracted_tasks = []
    
    for i, minute_item in enumerate(minutes_list, 1):
        uuid = minute_item.get("uuid", "")
        title = minute_item.get("title", "无标题")
        start_time_ms = minute_item.get("startTime", 0)
        
        if start_time_ms:
            date_str = datetime.fromtimestamp(start_time_ms / 1000).strftime("%Y-%m-%d")
        else:
            date_str = "未知日期"
        
        print(f"[{i}/{len(minutes_list)}] 分析: {title} ({date_str})")
        
        # 获取摘要
        summary = get_summary_from_minutes(uuid)
        
        if summary:
            # 从摘要中提取任务
            tasks = extract_tasks_from_summary(summary, title)
            
            if tasks:
                print(f"  ✅ 提取到 {len(tasks)} 项任务")
                for task in tasks:
                    content = task["content"]
                    
                    # 分类
                    category, subcategory = classify_todo(content, title)
                    
                    # 确定优先级
                    priority = determine_priority(content, category)
                    
                    # 关联项目
                    related_project = ""
                    if "保时捷" in title or "保时捷" in content:
                        related_project = "保时捷911项目"
                    elif "劳斯莱斯" in title or "劳斯莱斯" in content:
                        related_project = "劳斯莱斯项目"
                    
                    all_extracted_tasks.append({
                        "content": content,
                        "priority": priority,
                        "source": title,
                        "date": date_str,
                        "category": category,
                        "subcategory": subcategory,
                        "related_project": related_project
                    })
            else:
                print(f"  ℹ️  未提取到任务型内容")
        else:
            print(f"  ℹ️  无AI摘要")
    
    print(f"\n{'=' * 70}")
    print(f"📊 提取统计")
    print(f"{'=' * 70}")
    print(f"处理听记数: {len(minutes_list)}")
    print(f"提取任务数: {len(all_extracted_tasks)}\n")
    
    if not all_extracted_tasks:
        print("✅ 没有提取到新的待办事项")
        print("\n💡 提示：这些听记可能本身不包含明确的任务型内容，")
        print("   或者任务已在会议中口头分配但未形成结构化记录。")
        return
    
    # 3. 按分类统计
    category_stats = {}
    for task in all_extracted_tasks:
        cat = task["category"]
        category_stats[cat] = category_stats.get(cat, 0) + 1
    
    print("📂 分类统计:")
    for cat, count in sorted(category_stats.items(), key=lambda x: -x[1]):
        print(f"  • {cat}: {count} 项")
    print()
    
    # 展示提取的任务预览
    print("📝 提取的任务预览（前10项）:")
    for i, task in enumerate(all_extracted_tasks[:10], 1):
        print(f"  {i}. [{task['category']}] {task['content'][:60]}")
        if task['subcategory']:
            print(f"     小类: {task['subcategory']} | 优先级: {task['priority']}")
    if len(all_extracted_tasks) > 10:
        print(f"  ... 还有 {len(all_extracted_tasks) - 10} 项\n")
    
    # 4. 询问是否添加到表格
    print(f"\n即将向「公司事项总表」添加 {len(all_extracted_tasks)} 条待办记录")
    confirm = input("是否继续？(y/n): ")
    
    if confirm.lower() != 'y':
        print("已取消操作")
        return
    
    # 5. 添加到表格
    success_count = 0
    fail_count = 0
    
    for i, task in enumerate(all_extracted_tasks, 1):
        print(f"[{i}/{len(all_extracted_tasks)}] 添加: {task['content'][:60]}...")
        
        success = add_todo_to_table(
            todo_content=task["content"],
            executor_name="",  # 从摘要提取的任务通常没有明确负责人
            deadline=None,
            priority=task["priority"],
            source_meeting=task["source"],
            category=task["category"],
            subcategory=task["subcategory"],
            related_project=task["related_project"]
        )
        
        if success:
            success_count += 1
        else:
            fail_count += 1
    
    print(f"\n{'=' * 70}")
    print(f"✅ 完成！")
    print(f"{'=' * 70}")
    print(f"成功添加: {success_count} 条")
    if fail_count > 0:
        print(f"添加失败: {fail_count} 条")
    print(f"\n📋 查看表格: https://docs.dingtalk.com/i/nodes/{BASE_ID}")

if __name__ == "__main__":
    main()
