#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
乾润科技团队听记智能身份识别 + 分析报告
洋哥专享版 v2 - 智能识别玲姐、杨楠、亚婷、许敏、黄师傅、伟峰、鹏程等同事
"""

import json
import subprocess
from datetime import datetime
from collections import defaultdict

# 团队成员及其特征词
TEAM_PROFILES = {
    "许洋（洋哥）": {
        "names": ["许洋", "洋哥", "我"],
        "keywords": ["李总", "黄工", "蔡龙", "小凤", "左舵", "右舵", "年份款", "测试", "单号"],
        "role": "老板/总经理"
    },
    "玲姐": {
        "names": ["玲姐", "玲"],
        "keywords": ["财务", "银行", "报销", "工资", "账目"],
        "role": "财务"
    },
    "杨楠": {
        "names": ["杨楠", "楠哥"],
        "keywords": ["技术", "研发", "设计", "图纸", "模具", "结构"],
        "role": "技术负责人"
    },
    "亚婷": {
        "names": ["亚婷", "丁亚婷", "婷婷"],
        "keywords": ["报价", "订单", "客户", "合同", "Excel"],
        "role": "商务/报价"
    },
    "许敏": {
        "names": ["许敏", "小许"],
        "keywords": ["行政", "人事", "安排", "会议", "通知"],
        "role": "行政人事"
    },
    "黄师傅": {
        "names": ["黄师傅", "黄工", "老黄"],
        "keywords": ["生产", "加工", "CNC", "操机", "工艺", "工装"],
        "role": "生产主管/师傅"
    },
    "伟峰": {
        "names": ["伟峰", "林伟峰", "峰哥"],
        "keywords": ["项目", "跟进", "进度", "协调", "客户对接"],
        "role": "项目经理"
    },
    "鹏程": {
        "names": ["鹏程", "小鹏"],
        "keywords": ["编程", "AI", "系统", "自动化", "token", "模型"],
        "role": "技术/编程"
    }
}

def run_shell(cmd):
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=120)
    return result.stdout.strip()

def get_transcription(minutes_id):
    cmd = f'dws minutes get transcription --id "{minutes_id}" --format json'
    output = run_shell(cmd)
    if output:
        try:
            return json.loads(output)
        except:
            pass
    return None

def identify_speaker_by_content(text, speaker_id):
    """根据发言内容智能识别说话人身份"""
    
    # 首先检查是否直接提到人名
    for profile_name, profile in TEAM_PROFILES.items():
        for name_var in profile["names"]:
            if name_var in text and name_var != "我":
                return profile_name
    
    # 检查关键词匹配
    scores = defaultdict(int)
    for profile_name, profile in TEAM_PROFILES.items():
        for kw in profile["keywords"]:
            if kw in text:
                scores[profile_name] += 1
    
    if scores:
        best_match = max(scores.items(), key=lambda x: x[1])
        if best_match[1] >= 2:  # 至少 2 个关键词匹配
            return best_match[0]
    
    # 无法识别则返回原始 ID
    return speaker_id

def categorize(text):
    """分类文本"""
    categories = []
    
    todo_kws = ["要", "需要", "得", "记得", "去", "处理", "安排", "准备", "联系", 
                "确认", "核实", "检查", "测试", "完成", "做好", "提交", "跟进", "负责"]
    if any(kw in text for kw in todo_kws) and len(text) > 8:
        categories.append("待办")
    
    collab_kws = ["一起", "配合", "协助", "帮忙", "对接", "沟通", "协调", "同步",
                  "讨论", "商量", "对齐", "反馈", "汇报", "你们", "我们", "大家"]
    if any(kw in text for kw in collab_kws) and len(text) > 8:
        categories.append("协同")
    
    optimize_kws = ["建议", "应该", "最好", "可以", "改进", "优化", "提升", "问题",
                    "注意", "避免", "不要", "下次", "以后", "如果", "可能"]
    if any(kw in text for kw in optimize_kws) and len(text) > 10:
        categories.append("建议")
    
    if not categories and len(text) > 15:
        categories.append("总结")
    
    return categories if categories else ["其他"]

def main():
    print("=" * 80)
    print("乾润科技团队听记智能分析 v2 - 洋哥专享版")
    print("=" * 80)
    
    with open('/tmp/all_minutes_full.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    minutes_list = data.get('result', {}).get('itemList', [])
    print(f"\n共发现 {len(minutes_list)} 个听记\n")
    
    # 存储结果 - 使用智能识别后的身份
    all_speakers = defaultdict(lambda: {
        "count": 0, "todos": [], "collabs": [], "suggestions": [], "summaries": [],
        "original_ids": set()
    })
    
    meetings_info = []
    
    # 逐个处理
    for idx, m in enumerate(minutes_list, 1):
        title = m.get('title', '未知')
        mid = m.get('uuid', '')
        
        print(f"[{idx}/{len(minutes_list)}] {title}")
        
        trans = get_transcription(mid)
        if not trans:
            print("  ⚠ 无法获取")
            continue
        
        paragraphs = trans.get('result', {}).get('paragraphList', [])
        meeting_speakers = defaultdict(int)
        
        for p in paragraphs:
            original_speaker = p.get('nickName', '未知')
            text = p.get('paragraph', '').strip()
            
            if not text:
                continue
            
            # 智能识别身份
            identified_speaker = identify_speaker_by_content(text, original_speaker)
            
            all_speakers[identified_speaker]["count"] += 1
            all_speakers[identified_speaker]["original_ids"].add(original_speaker)
            meeting_speakers[identified_speaker] += 1
            
            cats = categorize(text)
            
            if "待办" in cats:
                all_speakers[identified_speaker]["todos"].append(text)
            if "协同" in cats:
                all_speakers[identified_speaker]["collabs"].append(text)
            if "建议" in cats:
                all_speakers[identified_speaker]["suggestions"].append(text)
            if "总结" in cats:
                all_speakers[identified_speaker]["summaries"].append(text)
        
        meetings_info.append({"title": title, "speakers": dict(meeting_speakers)})
        print(f"  ✓ {len(paragraphs)}段发言，识别出 {len(meeting_speakers)} 位同事")
    
    # 生成报告
    report = []
    report.append("# 📊 乾润科技团队协作分析报告（智能识别版）\n\n")
    report.append(f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n")
    report.append("**说明**: 基于发言内容智能识别说话人身份，提取待办/协同/建议\n\n")
    report.append("---\n\n")
    
    # 统计概览
    report.append("## 📈 团队发言统计\n\n")
    report.append("| 成员 | 角色 | 发言次数 | 待办 | 协同 | 建议 |\n")
    report.append("|------|------|---------|-----|-----|------|\n")
    
    sorted_speakers = sorted(all_speakers.items(), key=lambda x: x[1]["count"], reverse=True)
    for speaker, data in sorted_speakers:
        role = TEAM_PROFILES.get(speaker, {}).get("role", "未知")
        report.append(f"| {speaker} | {role} | {data['count']} | {len(data['todos'])} | {len(data['collabs'])} | {len(data['suggestions'])} |\n")
    
    report.append("\n---\n\n")
    
    # 详细分析 - 优先显示洋哥提到的核心团队成员
    key_members_order = ["许洋（洋哥）", "玲姐", "杨楠", "亚婷", "许敏", "黄师傅", "伟峰", "鹏程"]
    
    report.append("## 👥 核心团队成员详细分析\n\n")
    
    # 按预定顺序显示核心成员
    for key_member in key_members_order:
        if key_member in all_speakers:
            data = all_speakers[key_member]
            role = TEAM_PROFILES[key_member]["role"]
            
            report.append(f"\n### 🔹 {key_member} ({role})\n\n")
            report.append(f"- **发言次数**: {data['count']} 次\n")
            
            if data['todos']:
                report.append(f"\n**📋 待办事项** ({len(data['todos'])}项):\n\n")
                for i, t in enumerate(data['todos'][:5], 1):
                    report.append(f"{i}. {t}\n\n")
                if len(data['todos']) > 5:
                    report.append(f"... 还有 {len(data['todos'])-5} 项\n\n")
            
            if data['suggestions']:
                report.append(f"\n**💡 优化建议** ({len(data['suggestions'])}项):\n\n")
                for i, s in enumerate(data['suggestions'][:5], 1):
                    report.append(f"{i}. {s}\n\n")
                if len(data['suggestions']) > 5:
                    report.append(f"... 还有 {len(data['suggestions'])-5} 条\n\n")
            
            if data['collabs']:
                report.append(f"\n**🤝 协同事项** ({len(data['collabs'])}项):\n\n")
                for i, c in enumerate(data['collabs'][:3], 1):
                    report.append(f"{i}. {c}\n\n")
            
            report.append("---\n\n")
    
    # 其他发言人
    other_speakers = [s for s in sorted_speakers if s[0] not in key_members_order]
    if other_speakers:
        report.append("## 👤 其他参会人员\n\n")
        for speaker, data in other_speakers:
            report.append(f"\n### {speaker}\n\n")
            report.append(f"- **发言次数**: {data['count']} 次\n")
            if data['todos']:
                report.append(f"**待办**: {len(data['todos'])} 项\n")
            if data['suggestions']:
                report.append(f"**建议**: {len(data['suggestions'])} 条\n")
    
    # 会议参与
    report.append("\n---\n\n")
    report.append("## 📅 各会议参与情况\n\n")
    for meeting in meetings_info:
        report.append(f"**{meeting['title']}**\n")
        speakers_sorted = sorted(meeting['speakers'].items(), key=lambda x: x[1], reverse=True)
        for sp, cnt in speakers_sorted[:6]:
            report.append(f"- {sp}: {cnt} 次\n")
        report.append("\n")
    
    # 总待办 - 按优先级排序
    report.append("---\n\n")
    report.append("## 🎯 团队待办汇总（所有人）\n\n")
    
    all_todos = []
    for speaker, data in all_speakers.items():
        for todo in data['todos']:
            all_todos.append((speaker, todo))
    
    # 按发言人重要性排序
    def sort_key(item):
        speaker = item[0]
        if speaker in key_members_order:
            return (0, key_members_order.index(speaker))
        return (1, speaker)
    
    all_todos_sorted = sorted(all_todos, key=sort_key)
    
    for speaker, todo in all_todos_sorted[:20]:
        report.append(f"- **{speaker}**: {todo}\n")
    
    if len(all_todos) > 20:
        report.append(f"\n... 还有 {len(all_todos) - 20} 项待办\n")
    
    # 保存
    with open('/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/team_report_smart_v2.md', 'w', encoding='utf-8') as f:
        f.write("".join(report))
    
    print("\n" + "=" * 80)
    print("✅ 分析完成！")
    print("=" * 80)
    print(f"\n📄 报告已保存：team_report_smart_v2.md")
    print(f"👥 共识别 {len(all_speakers)} 位发言人")
    print(f"📅 共分析 {len(meetings_info)} 场会议")
    
    print("\n【核心团队成员识别结果】")
    for km in key_members_order:
        if km in all_speakers:
            data = all_speakers[km]
            print(f"  ✓ {km}: {data['count']} 次发言，{len(data['todos'])} 项待办，{len(data['suggestions'])} 条建议")
    
    print("\n【未识别身份的发言人】")
    for speaker, data in other_speakers:
        orig_ids = ", ".join(data['original_ids'])
        print(f"  ? {speaker} (原始 ID: {orig_ids})")

if __name__ == "__main__":
    main()
