#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
从近一个月的钉钉听记中提取待办事项并归类到公司事项总表
"""

import json
import subprocess
import re
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional

# 配置
BASE_ID = "NZQYprEoWoAbgB1GTqwdayzpJ1waOeDk"  # 公司事项总表
TABLE_ID = "JcmCLyS"  # 待办事项表
ONE_MONTH_AGO = datetime.now() - timedelta(days=30)

# 分类体系（5大类）
CATEGORIES = {
    "生产工艺优化": ["工艺", "CNC", "硅胶", "复模", "模具", "生产", "加工", "调试", "装配"],
    "营销工作": ["客户", "展会", "营销", "抖音", "获客", "报价", "销售", "市场"],
    "流程管理优化": ["流程", "系统", "AI", "自动化", "表格", "工具", "效率", "数字化"],
    "人事": ["招聘", "培训", "团队", "人员", "分工", "考核"],
    "管理杂事": ["会议", "行政", "财务", "采购", "其他"]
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
            print(f"错误: {result.stderr}")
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
    work_keywords = [
        "会议", "客户", "内部", "项目", "保时捷", "模具", "报价", 
        "生产", "开发", "设计", "展会", "营销", "战略", "复盘",
        "CNC", "硅胶", "复模", "车型", "仪表台", "翻转屏", "核价"
    ]
    exclude_keywords = ["家庭", "闲聊", "家长会", "讲座", "培训", "课堂", "授课"]
    
    recent_work_minutes = []
    for item in all_minutes:
        start_time_ms = item.get("startTime", 0)
        if start_time_ms:
            start_date = datetime.fromtimestamp(start_time_ms / 1000)
            if start_date < ONE_MONTH_AGO:
                continue
        
        title = item.get("title", "")
        
        # 排除非工作场景
        if any(kw in title for kw in exclude_keywords):
            continue
        
        # 保留工作相关或无法明确判断的
        if any(kw in title for kw in work_keywords) or not any(kw in title for kw in exclude_keywords):
            recent_work_minutes.append(item)
    
    print(f"✅ 获取到 {len(recent_work_minutes)} 个近一个月的工作听记\n")
    return recent_work_minutes

def get_todos_from_minutes(uuid: str) -> List[Dict]:
    """从听记中提取待办事项"""
    result = run_dws_command(["minutes", "get", "todos", "--id", uuid])
    if result and result.get("result"):
        todos = result["result"].get("todoItems", [])
        return todos
    return []

def get_summary_from_minutes(uuid: str) -> Optional[Dict]:
    """获取听记摘要"""
    result = run_dws_command(["minutes", "get", "summary", "--id", uuid])
    if result and result.get("result"):
        return result["result"]
    return None

def classify_todo(content: str, meeting_title: str) -> tuple:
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
    
    # 尝试提取小类（更细粒度的主题）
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
    
    return best_category, subcategory

def extract_executor_name(todo: Dict) -> Optional[str]:
    """从待办中提取执行人姓名"""
    executors = todo.get("executors", [])
    if executors and len(executors) > 0:
        return executors[0].get("name", "")
    return None

def add_todo_to_table(todo_content: str, executor_name: str, 
                      deadline: Optional[str], priority: str,
                      source_meeting: str, category: str, 
                      subcategory: str, related_project: str = "") -> bool:
    """将待办事项添加到公司事项总表"""
    
    # 构建记录数据
    record_data = {
        "fields": {
            "K2PqJyL": todo_content,  # 待办事项
            "tahRVUZ": [{"name": executor_name}] if executor_name else [],  # 负责人
            "JK8avK0": {"name": priority},  # 优先级
            "gD4Jh3Q": {"name": "待处理"},  # 状态
            "K6hlduu": source_meeting,  # 来源听记
            "jlo6nrg": {"name": category},  # 大类
            "8WF4yLf": subcategory,  # 小类
            "RaWF1qs": related_project,  # 关联项目
        }
    }
    
    # 如果有截止时间
    if deadline:
        record_data["fields"]["3LNGgOQ"] = deadline
    
    # 调用 API 添加记录
    result = run_dws_command([
        "aitable", "record", "create",
        "--base-id", BASE_ID,
        "--table-id", TABLE_ID,
        "--data", json.dumps(record_data, ensure_ascii=False)
    ])
    
    if result and result.get("status") == "success":
        return True
    else:
        print(f"  ⚠️ 添加失败: {todo_content[:50]}...")
        return False

def main():
    print("=" * 60)
    print("📋 近一个月听记待办事项提取与归类")
    print("=" * 60)
    print(f"时间范围: {ONE_MONTH_AGO.strftime('%Y-%m-%d')} 至今\n")
    
    # 1. 获取近一个月的听记
    minutes_list = get_recent_minutes()
    
    if not minutes_list:
        print("❌ 未找到近一个月的工作听记")
        return
    
    # 2. 逐个听记提取待办
    all_extracted_todos = []
    
    for i, minute_item in enumerate(minutes_list, 1):
        uuid = minute_item.get("uuid", "")
        title = minute_item.get("title", "无标题")
        start_time_ms = minute_item.get("startTime", 0)
        
        if start_time_ms:
            date_str = datetime.fromtimestamp(start_time_ms / 1000).strftime("%Y-%m-%d")
        else:
            date_str = "未知日期"
        
        print(f"[{i}/{len(minutes_list)}] 处理: {title} ({date_str})")
        
        # 提取待办
        todos = get_todos_from_minutes(uuid)
        
        if todos:
            print(f"  ✅ 提取到 {len(todos)} 项待办")
            for todo in todos:
                content = todo.get("content", "")
                if content:
                    executor = extract_executor_name(todo)
                    
                    # 分类
                    category, subcategory = classify_todo(content, title)
                    
                    # 确定优先级（默认中）
                    priority = "中"
                    if any(kw in content for kw in ["紧急", "立即", "今天", "尽快"]):
                        priority = "高"
                    elif any(kw in content for kw in ["后续", "有空", "考虑"]):
                        priority = "低"
                    
                    # 关联项目
                    related_project = ""
                    if "保时捷" in title or "保时捷" in content:
                        related_project = "保时捷911项目"
                    elif "劳斯莱斯" in title or "劳斯莱斯" in content:
                        related_project = "劳斯莱斯项目"
                    
                    all_extracted_todos.append({
                        "content": content,
                        "executor": executor,
                        "priority": priority,
                        "source": title,
                        "date": date_str,
                        "category": category,
                        "subcategory": subcategory,
                        "related_project": related_project
                    })
        else:
            print(f"  ℹ️  无待办事项")
    
    print(f"\n{'=' * 60}")
    print(f"📊 提取统计")
    print(f"{'=' * 60}")
    print(f"处理听记数: {len(minutes_list)}")
    print(f"提取待办数: {len(all_extracted_todos)}\n")
    
    if not all_extracted_todos:
        print("✅ 没有新的待办事项需要添加")
        return
    
    # 3. 按分类统计
    category_stats = {}
    for todo in all_extracted_todos:
        cat = todo["category"]
        category_stats[cat] = category_stats.get(cat, 0) + 1
    
    print("📂 分类统计:")
    for cat, count in sorted(category_stats.items(), key=lambda x: -x[1]):
        print(f"  • {cat}: {count} 项")
    print()
    
    # 4. 添加到表格（询问用户确认）
    print(f"即将向「公司事项总表」添加 {len(all_extracted_todos)} 条待办记录")
    confirm = input("是否继续？(y/n): ")
    
    if confirm.lower() != 'y':
        print("已取消操作")
        return
    
    success_count = 0
    for i, todo in enumerate(all_extracted_todos, 1):
        print(f"[{i}/{len(all_extracted_todos)}] 添加: {todo['content'][:60]}...")
        
        success = add_todo_to_table(
            todo_content=todo["content"],
            executor_name=todo["executor"] or "",
            deadline=None,  # 听记中的待办通常没有明确截止时间
            priority=todo["priority"],
            source_meeting=todo["source"],
            category=todo["category"],
            subcategory=todo["subcategory"],
            related_project=todo["related_project"]
        )
        
        if success:
            success_count += 1
    
    print(f"\n{'=' * 60}")
    print(f"✅ 完成！成功添加 {success_count}/{len(all_extracted_todos)} 条记录")
    print(f"{'=' * 60}")
    print(f"\n📋 查看表格: https://docs.dingtalk.com/i/nodes/{BASE_ID}")

if __name__ == "__main__":
    main()
