#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
乾润科技团队成员个人报告生成器
为每位成员生成：待办事项、工作总结、性格分析、工作优化建议
"""

import json
import subprocess
from datetime import datetime
from collections import defaultdict

# 身份映射配置
GLOBAL_SPEAKER_MAP = {
    "发言人 1": "许洋",
    "发言人 2": "郭鹏程",
    "发言人 3": "汪修超",
    "发言人 4": "黄海健",
    "发言人 5": "林伟峰",
    "许洋": "许洋",
    "洋哥": "许洋",
    "鹏程": "郭鹏程",
    "汪修超": "汪修超",
    "黄师傅": "黄海健",
    "伟峰": "林伟峰",
}

DOCUMENT_SPECIFIC_MAPS = {
    "展会筹备": {"发言人 4": "杨楠"},
    "覆膜行业": {"发言人 1": "汪修超", "发言人 3": "玲姐"},
    "报价策略": {"发言人 2": "亚婷"},
    "3-26 内部会议": {"发言人 1": "许洋", "发言人 2": "郭鹏程", "发言人 3": "汪修超", "发言人 4": "黄海健", "发言人 5": "林伟峰"},
}

# 需要排除的非工作会议（培训、课堂等）
EXCLUDE_MEETING_KEYWORDS = ["课堂授课", "培训", "视频课", "修仙", "文案"]


def run_dws_command(command):
    result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=60)
    if result.returncode == 0:
        try:
            return json.loads(result.stdout)
        except:
            return None
    return None


def map_speaker_name(original_speaker, meeting_title):
    # 先检查文档特定映射
    for doc_keyword, mapping in DOCUMENT_SPECIFIC_MAPS.items():
        if doc_keyword in meeting_title and original_speaker in mapping:
            return mapping[original_speaker]
    
    # 再检查全局映射
    if original_speaker in GLOBAL_SPEAKER_MAP:
        return GLOBAL_SPEAKER_MAP[original_speaker]
    
    return original_speaker


def analyze_content_style(texts):
    """分析发言风格特征"""
    if not texts:
        return {}
    
    style = {
        "决策型": 0,
        "技术型": 0,
        "协调型": 0,
        "执行型": 0,
        "思考型": 0,
    }
    
    for text in texts:
        text_lower = text.lower()
        
        # 决策型特征
        if any(kw in text for kw in ["决定", "确定", "必须", "一定要", "就这么定", "我来安排"]):
            style["决策型"] += 1
        
        # 技术型特征
        if any(kw in text for kw in ["技术", "工艺", "参数", "图纸", "模具", "材料", "结构", "设计"]):
            style["技术型"] += 1
        
        # 协调型特征
        if any(kw in text for kw in ["配合", "协调", "对接", "沟通", "跟", "和", "一起"]):
            style["协调型"] += 1
        
        # 执行型特征
        if any(kw in text for kw in ["做", "搞", "处理", "完成", "马上", "现在", "今天"]):
            style["执行型"] += 1
        
        # 思考型特征
        if any(kw in text for kw in ["我觉得", "可能", "也许", "考虑", "想想", "分析一下"]):
            style["思考型"] += 1
    
    # 找出主导风格
    dominant_style = max(style, key=style.get)
    if style[dominant_style] < 3:
        dominant_style = "综合型"
    
    return {
        "styles": style,
        "dominant": dominant_style,
        "total_analyzed": len(texts)
    }


def extract_personality_traits(texts, style_analysis):
    """基于发言内容推断性格特征"""
    if not texts:
        return []
    
    traits = []
    
    # 基于发言长度判断
    avg_length = sum(len(t) for t in texts) / len(texts)
    if avg_length > 100:
        traits.append("善于表达")
    elif avg_length < 30:
        traits.append("言简意赅")
    
    # 基于风格判断
    if style_analysis.get("dominant") == "决策型":
        traits.extend(["果断", "有领导力", "目标导向"])
    elif style_analysis.get("dominant") == "技术型":
        traits.extend(["严谨", "专注细节", "逻辑性强"])
    elif style_analysis.get("dominant") == "协调型":
        traits.extend(["善于沟通", "团队意识强", "情商高"])
    elif style_analysis.get("dominant") == "执行型":
        traits.extend(["行动力强", "效率高", "务实"])
    elif style_analysis.get("dominant") == "思考型":
        traits.extend(["深思熟虑", "谨慎", "善于分析"])
    
    # 基于关键词判断
    question_count = sum(1 for t in texts if "?" in t or "？" in t)
    if question_count > len(texts) * 0.3:
        traits.append("好奇心强")
    
    positive_words = sum(1 for t in texts if any(kw in t for kw in ["好", "可以", "没问题", "好的", "收到"]))
    if positive_words > len(texts) * 0.4:
        traits.append("积极配合")
    
    return list(set(traits))[:6]  # 去重并限制数量


def generate_work_summary(name, texts, meetings):
    """生成工作总结"""
    if not texts:
        return "暂无足够数据生成工作总结"
    
    # 提取关键工作内容
    work_topics = defaultdict(int)
    for text in texts:
        if any(kw in text for kw in ["项目", "产品", "客户", "订单"]):
            work_topics["业务讨论"] += 1
        if any(kw in text for kw in ["技术", "工艺", "图纸", "模具"]):
            work_topics["技术方案"] += 1
        if any(kw in text for kw in ["报价", "价格", "成本", "费用"]):
            work_topics["成本核算"] += 1
        if any(kw in text for kw in ["生产", "制作", "加工", "复模"]):
            work_topics["生产管理"] += 1
        if any(kw in text for kw in ["会议", "讨论", "沟通", "协调"]):
            work_topics["沟通协调"] += 1
    
    summary_parts = []
    
    # 参与度总结
    summary_parts.append(f"参与 {len(meetings)} 场重要会议，累计发言 {len(texts)} 次")
    
    # 主要工作领域
    if work_topics:
        top_topics = sorted(work_topics.items(), key=lambda x: x[1], reverse=True)[:3]
        topics_str = "、".join([t[0] for t in top_topics])
        summary_parts.append(f"主要聚焦于{topics_str}等工作领域")
    
    # 贡献度评价
    if len(texts) > 50:
        summary_parts.append("在团队讨论中表现活跃，是核心决策参与者")
    elif len(texts) > 20:
        summary_parts.append("积极参与团队讨论，在专业领域提供重要意见")
    else:
        summary_parts.append("适度参与团队讨论，关注相关工作进展")
    
    return "；".join(summary_parts) + "。"


def extract_todos_and_suggestions(texts):
    """提取待办事项和建议"""
    todos = []
    suggestions = []
    collaborations = []
    
    for text in texts:
        text = text.strip()
        if len(text) < 10:
            continue
        
        # 待办事项识别
        is_todo = any(kw in text for kw in ["要", "需要", "得", "必须", "记得"]) and \
                  any(v in text for v in ["做", "搞", "处理", "安排", "联系", "记录", "测试", "完成"])
        
        # 建议识别
        is_suggestion = any(kw in text for kw in ["可以", "应该", "最好", "建议", "不如"])
        
        # 协同事项识别
        is_collab = any(kw in text for kw in ["跟", "和", "对接", "配合", "协同", "一起"])
        
        if is_todo and not is_suggestion:
            todos.append(text)
        elif is_suggestion:
            suggestions.append(text)
        elif is_collab:
            collaborations.append(text)
    
    return todos[:10], suggestions[:5], collaborations[:5]


def generate_optimization_suggestions(name, style_analysis, personality_traits, todo_count):
    """生成工作优化建议"""
    suggestions = []
    
    dominant_style = style_analysis.get("dominant", "综合型")
    
    # 基于主导风格的建议
    if dominant_style == "决策型":
        suggestions.append("可进一步培养团队成员的自主决策能力，适当授权")
        suggestions.append("建议在重大决策前增加数据分析和风险评估环节")
    elif dominant_style == "技术型":
        suggestions.append("建议定期分享技术经验，帮助团队整体技术水平提升")
        suggestions.append("可加强与客户的技术沟通，将专业术语转化为易懂语言")
    elif dominant_style == "协调型":
        suggestions.append("继续发挥桥梁作用，促进跨部门协作效率")
        suggestions.append("建议建立更系统化的沟通机制，减少重复协调")
    elif dominant_style == "执行型":
        suggestions.append("建议在快速执行的同时，增加事前规划时间")
        suggestions.append("可建立任务优先级评估机制，确保重要不紧急事项不被忽略")
    elif dominant_style == "思考型":
        suggestions.append("建议在充分思考的基础上，适当加快决策节奏")
        suggestions.append("可将分析结论形成文档，便于团队知识沉淀")
    
    # 基于待办数量的建议
    if todo_count > 15:
        suggestions.append("当前待办事项较多，建议使用任务管理工具进行优先级排序")
        suggestions.append("考虑将部分任务分解或委托，避免工作过载")
    elif todo_count < 5:
        suggestions.append("可适当承担更多责任，主动参与跨部门项目")
    
    return suggestions[:4]


def analyze_minutes():
    data = run_dws_command("dws minutes list all --max 100 --format json")
    if not data or 'result' not in data:
        print("❌ 无法获取听记列表")
        return
    
    minutes_list = data['result']['itemList'][:10]
    print(f"\n共发现 {len(minutes_list)} 个听记\n")
    
    # 收集所有发言人数据
    all_speakers = defaultdict(lambda: {
        "original": "", 
        "count": 0, 
        "todos": [], 
        "suggestions": [], 
        "collaborations": [], 
        "meetings": set(), 
        "texts": []
    })
    
    for idx, minute in enumerate(minutes_list, 1):
        uuid = minute.get('uuid', '')
        title = minute.get('title', '')
        
        # 排除非工作会议（培训、课堂等）
        if any(kw in title for kw in EXCLUDE_MEETING_KEYWORDS):
            print(f"[{idx}/10] {title} - ⚠️ 跳过（非工作会议）")
            continue
        
        print(f"[{idx}/10] {title}")
        
        detail = run_dws_command(f"dws minutes get transcription --id {uuid} --format json")
        if not detail or 'result' not in detail:
            print(f"  ⚠️ 无法获取详细内容")
            continue
        
        paragraph_list = detail['result'].get('paragraphList', [])
        if not paragraph_list:
            print(f"  ⚠️ 没有发言数据")
            continue
        
        speaker_stats = defaultdict(lambda: {"count": 0, "texts": []})
        for para in paragraph_list:
            speaker_name = para.get('speakerDisplay', {}).get('nickName', '')
            paragraph_text = para.get('paragraph', '')
            if speaker_name and paragraph_text:
                speaker_stats[speaker_name]["count"] += 1
                speaker_stats[speaker_name]["texts"].append(paragraph_text)
        
        total = sum(s["count"] for s in speaker_stats.values())
        print(f"  ✓ {total}段发言，{len(speaker_stats)}人参与")
        
        for original_name, stats in speaker_stats.items():
            mapped_name = map_speaker_name(original_name, title)
            
            texts = stats["texts"]
            if mapped_name not in all_speakers:
                all_speakers[mapped_name] = {
                    "original": original_name, 
                    "count": 0, 
                    "todos": [], 
                    "suggestions": [], 
                    "collaborations": [], 
                    "meetings": set(), 
                    "texts": []
                }
            
            all_speakers[mapped_name]["count"] += len(texts)
            all_speakers[mapped_name]["meetings"].add(title)
            all_speakers[mapped_name]["texts"].extend(texts)
            
            if texts:
                todos, suggestions, collaborations = extract_todos_and_suggestions(texts)
                all_speakers[mapped_name]["todos"].extend(todos)
                all_speakers[mapped_name]["suggestions"].extend(suggestions)
                all_speakers[mapped_name]["collaborations"].extend(collaborations)
    
    # 为每个成员生成详细报告
    generate_member_reports(all_speakers)


def generate_member_reports(all_speakers):
    """为每个成员生成详细的个人报告"""
    
    sorted_speakers = sorted(all_speakers.items(), key=lambda x: x[1]["count"], reverse=True)
    
    # 创建总报告文件
    main_report = []
    main_report.append("# 📊 乾润科技团队成员个人报告")
    main_report.append("")
    main_report.append(f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    main_report.append("")
    main_report.append("---")
    main_report.append("")
    
    # 目录
    main_report.append("## 📑 目录")
    main_report.append("")
    for name, data in sorted_speakers:
        if data["count"] >= 3:  # 只显示发言次数>=3 的成员
            main_report.append(f"- [{name}](#{name.replace(' ', '-')})")
    main_report.append("")
    main_report.append("---")
    main_report.append("")
    
    # 为每个符合条件的成员生成详细报告
    individual_reports = {}
    
    for name, data in sorted_speakers:
        if data["count"] < 3:
            continue
        
        print(f"\n正在生成 {name} 的个人报告...")
        
        # 分析发言风格
        style_analysis = analyze_content_style(data["texts"])
        
        # 推断性格特征
        personality_traits = extract_personality_traits(data["texts"], style_analysis)
        
        # 生成工作总结
        work_summary = generate_work_summary(name, data["texts"], data["meetings"])
        
        # 提取待办事项
        todos = data["todos"]
        suggestions = data["suggestions"]
        collaborations = data["collaborations"]
        
        # 生成优化建议
        optimization_suggestions = generate_optimization_suggestions(
            name, style_analysis, personality_traits, len(todos)
        )
        
        # 构建个人报告
        report = []
        report.append(f"# 👤 {name} - 个人综合报告")
        report.append("")
        report.append(f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        report.append("")
        report.append("---")
        report.append("")
        
        # 基本信息
        report.append("## 📌 基本信息")
        report.append("")
        report.append(f"- **发言次数**: {data['count']} 次")
        report.append(f"- **参与会议**: {len(data['meetings'])} 场")
        report.append(f"- **会议列表**: {', '.join(list(data['meetings'])[:5])}")
        report.append("")
        
        # 性格分析
        report.append("## 🔍 性格分析")
        report.append("")
        if personality_traits:
            report.append(f"**性格特征**: {'、'.join(personality_traits)}")
            report.append("")
        if style_analysis.get("dominant"):
            report.append(f"**主导风格**: {style_analysis['dominant']}")
            report.append("")
            report.append("**风格分布**:")
            for style, count in style_analysis.get("styles", {}).items():
                if count > 0:
                    bar = "█" * min(count, 10)
                    report.append(f"- {style}: {bar} ({count})")
        report.append("")
        
        # 工作总结
        report.append("## 💼 工作总结")
        report.append("")
        report.append(work_summary)
        report.append("")
        
        # 待办事项
        report.append("## 📋 待办事项")
        report.append("")
        if todos:
            for i, todo in enumerate(todos[:10], 1):
                report.append(f"{i}. {todo}")
            if len(todos) > 10:
                report.append(f"\n... 还有 {len(todos) - 10} 项待办")
        else:
            report.append("暂无明确待办事项")
        report.append("")
        
        # 协同事项
        report.append("## 🤝 协同事项")
        report.append("")
        if collaborations:
            for i, collab in enumerate(collaborations[:5], 1):
                report.append(f"{i}. {collab}")
        else:
            report.append("暂无明确协同事项")
        report.append("")
        
        # 优化建议
        report.append("## 💡 工作优化建议")
        report.append("")
        if optimization_suggestions:
            for i, sug in enumerate(optimization_suggestions, 1):
                report.append(f"{i}. {sug}")
        else:
            report.append("暂无特别建议")
        report.append("")
        
        # 提出的建议
        report.append("## 💭 提出的建议")
        report.append("")
        if suggestions:
            for i, sug in enumerate(suggestions[:5], 1):
                report.append(f"{i}. {sug}")
        else:
            report.append("暂未提出明确建议")
        report.append("")
        
        report.append("---")
        report.append("")
        
        # 添加到总报告
        main_report.extend(report)
        
        # 保存个人单独报告
        individual_reports[name] = "\n".join(report)
    
    # 保存总报告
    main_report_path = "team_member_reports.md"
    with open(main_report_path, "w", encoding="utf-8") as f:
        f.write("\n".join(main_report))
    
    # 保存个人单独报告
    for name, content in individual_reports.items():
        safe_name = name.replace("/", "_").replace(" ", "_")
        individual_path = f"member_report_{safe_name}.md"
        with open(individual_path, "w", encoding="utf-8") as f:
            f.write(content)
    
    print(f"\n{'='*80}")
    print(f"✅ 分析完成！")
    print(f"{'='*80}\n")
    print(f"📄 总报告：{main_report_path}")
    print(f"📄 个人报告：已为 {len(individual_reports)} 位成员生成单独报告")
    print(f"\n生成的个人报告文件:")
    for name in individual_reports.keys():
        safe_name = name.replace("/", "_").replace(" ", "_")
        print(f"  - member_report_{safe_name}.md")


if __name__ == "__main__":
    print("="*80)
    print("乾润科技团队成员个人报告生成器")
    print("="*80)
    analyze_minutes()
