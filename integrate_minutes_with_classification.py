#!/usr/bin/env python3
"""
听记待办事项自动分类并录入AI表格
结合钉钉听记分析和公司事项分类系统
"""

import json
import sys
import os
from datetime import datetime

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from company_matter_classifier import CompanyMatterClassifier


def classify_and_insert_todo(todo_item: dict, classifier: CompanyMatterClassifier) -> dict:
    """
    对待办事项进行分类
    
    Args:
        todo_item: 待办事项字典，包含 'content', 'assignee' 等字段
        classifier: 分类器实例
        
    Returns:
        包含分类信息的待办事项目典
    """
    content = todo_item.get("content", "")
    
    # 自动分类
    category, subcategory, confidence = classifier.classify_matter(content)
    
    # 构建完整的事项记录
    classified_todo = {
        "事项名称": content,
        "大类": category,
        "小类": subcategory,
        "负责人": todo_item.get("assignee", ""),
        "状态": "待处理",
        "优先级": todo_item.get("priority", "中"),
        "截止时间": todo_item.get("deadline", ""),
        "来源听记": todo_item.get("source_minutes_url", ""),
        "分类置信度": f"{confidence:.0%}",
        "创建时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    return classified_todo


def process_minutes_todos(minutes_data: list, classifier: CompanyMatterClassifier) -> list:
    """
    批量处理听记中的待办事项
    
    Args:
        minutes_data: 听记数据列表，每个元素包含待办事项
        classifier: 分类器实例
        
    Returns:
        分类后的待办事项列表
    """
    classified_items = []
    
    for minutes in minutes_data:
        todos = minutes.get("todos", [])
        
        for todo in todos:
            classified = classify_and_insert_todo(todo, classifier)
            classified["来源听记"] = minutes.get("url", "")
            classified_items.append(classified)
    
    return classified_items


def generate_classification_summary(classified_items: list) -> str:
    """
    生成分类统计摘要
    
    Args:
        classified_items: 分类后的事项列表
        
    Returns:
        统计摘要文本
    """
    # 按大类统计
    category_stats = {}
    for item in classified_items:
        cat = item["大类"]
        if cat not in category_stats:
            category_stats[cat] = {"count": 0, "items": []}
        category_stats[cat]["count"] += 1
        category_stats[cat]["items"].append(item)
    
    summary = f"# 听记待办事项分类统计\n\n"
    summary += f"**统计时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    summary += f"**事项总数**: {len(classified_items)}\n\n"
    summary += "---\n\n"
    
    for category, stats in sorted(category_stats.items(), key=lambda x: x[1]["count"], reverse=True):
        percentage = (stats["count"] / len(classified_items)) * 100
        summary += f"## 📁 {category} ({stats['count']}项, {percentage:.1f}%)\n\n"
        
        # 按小类细分
        subcategory_stats = {}
        for item in stats["items"]:
            subcat = item["小类"]
            if subcat not in subcategory_stats:
                subcategory_stats[subcat] = 0
            subcategory_stats[subcat] += 1
        
        for subcat, count in sorted(subcategory_stats.items(), key=lambda x: x[1], reverse=True):
            summary += f"- **{subcat}**: {count}项\n"
        
        summary += "\n---\n\n"
    
    return summary


def main():
    """主函数 - 演示从听记提取待办并分类"""
    print("=" * 60)
    print("听记待办事项自动分类系统")
    print("=" * 60)
    
    classifier = CompanyMatterClassifier()
    
    # 模拟听记数据（实际使用时从钉钉听记API获取）
    sample_minutes_data = [
        {
            "title": "04-01 内部会议: 客户接待流程与账号运营优化",
            "url": "https://shanji.dingtalk.com/i/xxx",
            "todos": [
                {"content": "优化保时捷911模具CNC加工参数", "assignee": "黄师傅", "priority": "高"},
                {"content": "完善抖音账号周更内容计划", "assignee": "杨楠", "priority": "中"},
                {"content": "建立客户接待标准化SOP文档", "assignee": "许洋", "priority": "高"},
            ]
        },
        {
            "title": "03-30 内部会议: AI视频自动化流程搭建",
            "url": "https://shanji.dingtalk.com/i/yyy",
            "todos": [
                {"content": "招聘新的模具设计师", "assignee": "许洋", "priority": "高"},
                {"content": "采购办公室打印纸和文具", "assignee": "行政", "priority": "低"},
                {"content": "跟进Q2营销展会筹备工作", "assignee": "杨楠", "priority": "中"},
            ]
        }
    ]
    
    print("\n【步骤1】从听记提取待办事项...")
    total_todos = sum(len(m["todos"]) for m in sample_minutes_data)
    print(f"共提取 {total_todos} 个待办事项\n")
    
    print("【步骤2】自动分类中...\n")
    classified_items = process_minutes_todos(sample_minutes_data, classifier)
    
    # 展示分类结果
    for i, item in enumerate(classified_items, 1):
        print(f"{i}. {item['事项名称']}")
        print(f"   → {item['大类']} > {item['小类']} (置信度: {item['分类置信度']})")
        print(f"   → 负责人: {item['负责人']} | 优先级: {item['优先级']}")
        print()
    
    print("\n【步骤3】生成分类统计报告...\n")
    summary = generate_classification_summary(classified_items)
    print(summary)
    
    # 保存报告
    report_file = "/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/听记待办分类统计.md"
    with open(report_file, 'w', encoding='utf-8') as f:
        f.write(summary)
    
    print(f"✅ 分类统计报告已保存至: {report_file}")
    
    # 生成JSON数据供后续导入AI表格
    json_file = "/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/classified_todos.json"
    with open(json_file, 'w', encoding='utf-8') as f:
        json.dump(classified_items, f, ensure_ascii=False, indent=2)
    
    print(f"✅ 分类数据已保存至: {json_file}")
    print(f"\n💡 提示: 可使用钉钉AI表格的「导入」功能，将 {json_file} 中的数据批量导入")


if __name__ == "__main__":
    main()
