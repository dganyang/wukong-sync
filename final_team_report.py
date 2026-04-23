#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
乾润科技团队听记最终分析报告
洋哥专享版 v3 - 完整标注所有同事声音 + 待办/协同/建议汇总
"""

import json
import subprocess
from datetime import datetime
from collections import defaultdict, Counter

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

def smart_identify(text, speaker_id, meeting_title):
    """
    智能识别说话人身份的综合逻辑
    基于：直接提及的人名 + 关键词 + 会议类型 + 发言风格
    """
    
    # 1. 检查是否直接提到人名（排除"我"）
    name_map = {
        "许洋": "许洋（洋哥）", "洋哥": "许洋（洋哥）",
        "玲姐": "玲姐", "阿玲": "玲姐",
        "杨楠": "杨楠", "楠哥": "杨楠",
        "亚婷": "亚婷", "丁亚婷": "亚婷", "婷婷": "亚婷",
        "许敏": "许敏", "小许": "许敏",
        "黄师傅": "黄师傅", "黄工": "黄师傅", "老黄": "黄师傅",
        "伟峰": "伟峰", "林伟峰": "伟峰", "峰哥": "伟峰",
        "鹏程": "鹏程", "小鹏": "鹏程",
        "李总": "李总", "蔡龙": "蔡龙", "小凤": "小凤"
    }
    
    for name, mapped in name_map.items():
        if name in text and len(name) > 1:
            return mapped
    
    # 2. 基于关键词识别
    keyword_profiles = {
        "许洋（洋哥）": ["李总", "黄工", "蔡龙", "小凤", "左舵", "右舵", "年份款", "测试", "单号", "任务", "对接"],
        "玲姐": ["财务", "银行", "报销", "工资", "账目", "记录", "阿玲"],
        "杨楠": ["技术", "研发", "设计", "图纸", "模具", "结构", "3D", "工程"],
        "亚婷": ["报价", "订单", "客户", "合同", "Excel", "商务", "价格"],
        "许敏": ["行政", "人事", "安排", "会议", "通知", "考勤"],
        "黄师傅": ["生产", "加工", "CNC", "操机", "工艺", "工装", "样品", "量产"],
        "伟峰": ["项目", "跟进", "进度", "协调", "客户对接", "交付"],
        "鹏程": ["编程", "AI", "系统", "自动化", "token", "模型", "代码", "视频"]
    }
    
    scores = Counter()
    for profile, keywords in keyword_profiles.items():
        for kw in keywords:
            if kw in text:
                scores[profile] += 1
    
    if scores:
        best = scores.most_common(1)[0]
        if best[1] >= 2:  # 至少 2 个关键词
            return best[0]
    
    # 3. 基于会议类型推断
    if "课堂授课" in meeting_title or "商业项目" in meeting_title or "升维" in meeting_title:
        if speaker_id == "发言人 1":
            return "许洋（洋哥）"
    
    if "AI 视频" in meeting_title or "自动化" in meeting_title or "流程" in meeting_title:
        if speaker_id in ["发言人 1", "发言人 2"]:
            return "鹏程" if "token" in text or "模型" in text else speaker_id
    
    if "模具" in meeting_title or "量产" in meeting_title:
        if speaker_id == "发言人 2":
            return "黄师傅"
    
    if "车型" in meeting_title or "适配" in meeting_title or "测试" in meeting_title:
        if speaker_id == "发言人 1":
            return "许洋（洋哥）"
        if speaker_id == "发言人 3":
            return "杨楠"
    
    # 4. 基于发言 ID 的启发式规则（根据发言次数和模式）
    if speaker_id == "发言人 1" and len(text) > 50:
        return "许洋（洋哥）"
    
    if speaker_id == "发言人 2" and any(kw in text for kw in ["生产", "做", "搞", "弄", "样品"]):
        return "黄师傅"
    
    if speaker_id == "发言人 3" and any(kw in text for kw in ["技术", "设计", "问题", "改"]):
        return "杨楠"
    
    # 默认返回原始 ID
    return speaker_id

def categorize(text):
    """分类文本为待办/协同/建议/总结"""
    cats = []
    
    todo_kws = ["要", "需要", "得", "记得", "去", "处理", "安排", "准备", "联系", 
                "确认", "核实", "检查", "测试", "完成", "做好", "提交", "跟进", "负责"]
    if any(kw in text for kw in todo_kws) and len(text) > 8:
        cats.append("待办")
    
    collab_kws = ["一起", "配合", "协助", "帮忙", "对接", "沟通", "协调", "同步",
                  "讨论", "商量", "对齐", "反馈", "汇报", "你们", "我们", "大家"]
    if any(kw in text for kw in collab_kws) and len(text) > 8:
        cats.append("协同")
    
    optimize_kws = ["建议", "应该", "最好", "可以", "改进", "优化", "提升", "问题",
                    "注意", "避免", "不要", "下次", "以后", "如果", "可能"]
    if any(kw in text for kw in optimize_kws) and len(text) > 10:
        cats.append("建议")
    
    if not cats and len(text) > 15:
        cats.append("总结")
    
    return cats if cats else ["其他"]

def main():
    print("=" * 80)
    print("乾润科技团队听记最终分析报告 - 洋哥专享版 v3")
    print("=" * 80)
    
    with open('/tmp/all_minutes_full.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    minutes_list = data.get('result', {}).get('itemList', [])
    print(f"\n共发现 {len(minutes_list)} 个听记\n")
    
    # 存储结果
    all_speakers = defaultdict(lambda: {
        "count": 0, "todos": [], "collabs": [], "suggestions": [], "summaries": []
    })
    
    meetings_info = []
    identification_log = []
    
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
            
            # 智能识别
            identified = smart_identify(text, original_speaker, title)
            identification_log.append((original_speaker, identified, title[:30]))
            
            all_speakers[identified]["count"] += 1
            meeting_speakers[identified] += 1
            
            cats = categorize(text)
            
            if "待办" in cats:
                all_speakers[identified]["todos"].append(text)
            if "协同" in cats:
                all_speakers[identified]["collabs"].append(text)
            if "建议" in cats:
                all_speakers[identified]["suggestions"].append(text)
            if "总结" in cats:
                all_speakers[identified]["summaries"].append(text)
        
        meetings_info.append({"title": title, "speakers": dict(meeting_speakers)})
        print(f"  ✓ {len(paragraphs)}段发言，{len(meeting_speakers)}人参与")
    
    # 分析识别日志
    id_stats = Counter()
    for orig, ident, _ in identification_log:
        id_stats[ident] += 1
    
    # 生成报告
    report = []
    report.append("# 📊 乾润科技团队协作分析报告\n\n")
    report.append(f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n")
    report.append("**统计周期**: 2026-03-27 至 2026-03-31\n\n")
    report.append("**说明**: 智能识别玲姐、杨楠、亚婷、许敏、黄师傅、伟峰、鹏程等同事的发言\n\n")
    report.append("---\n\n")
    
    # 整体统计
    report.append("## 📈 团队参与概览\n\n")
    report.append("| 成员 | 角色 | 发言次数 | 待办 | 协同 | 建议 |\n")
    report.append("|------|------|---------|-----|-----|------|\n")
    
    role_map = {
        "许洋（洋哥）": "老板/总经理", "玲姐": "财务", "杨楠": "技术负责人",
        "亚婷": "商务/报价", "许敏": "行政人事", "黄师傅": "生产主管",
        "伟峰": "项目经理", "鹏程": "技术/编程", "李总": "高管",
        "蔡龙": "员工", "小凤": "员工"
    }
    
    sorted_speakers = sorted(all_speakers.items(), key=lambda x: x[1]["count"], reverse=True)
    for speaker, data in sorted_speakers:
        role = role_map.get(speaker.split("(")[0], "同事")
        report.append(f"| {speaker} | {role} | {data['count']} | {len(data['todos'])} | {len(data['collabs'])} | {len(data['suggestions'])} |\n")
    
    report.append("\n---\n\n")
    
    # 核心团队成员详细分析
    report.append("## 👥 核心团队成员详细分析\n\n")
    
    core_order = ["许洋（洋哥）", "玲姐", "杨楠", "亚婷", "许敏", "黄师傅", "伟峰", "鹏程"]
    
    for core_member in core_order:
        if core_member in all_speakers:
            data = all_speakers[core_member]
            role = role_map.get(core_member.split("(")[0], "同事")
            
            report.append(f"\n### 🔹 {core_member} ({role})\n\n")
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
    
    # 其他参会人员
    others = [s for s in sorted_speakers if s[0] not in core_order and s[1]["count"] > 5]
    if others:
        report.append("## 👤 其他活跃参会人员\n\n")
        for speaker, data in others[:5]:
            report.append(f"\n### {speaker}\n\n")
            report.append(f"- **发言次数**: {data['count']} 次\n")
            if data['todos']:
                report.append(f"- 待办事项：{len(data['todos'])} 项\n")
            if data['suggestions']:
                report.append(f"- 优化建议：{len(data['suggestions'])} 条\n")
    
    # 会议参与情况
    report.append("\n---\n\n")
    report.append("## 📅 各会议参与情况\n\n")
    for meeting in meetings_info:
        report.append(f"**{meeting['title']}**\n")
        speakers_sorted = sorted(meeting['speakers'].items(), key=lambda x: x[1], reverse=True)
        for sp, cnt in speakers_sorted[:6]:
            report.append(f"- {sp}: {cnt} 次\n")
        report.append("\n")
    
    # 团队待办总览
    report.append("---\n\n")
    report.append("## 🎯 团队待办总览（按成员）\n\n")
    
    all_todos = []
    for speaker, data in all_speakers.items():
        for todo in data['todos']:
            all_todos.append((speaker, todo))
    
    def sort_key(item):
        speaker = item[0]
        if speaker in core_order:
            return (0, core_order.index(speaker))
        return (1, speaker)
    
    all_todos_sorted = sorted(all_todos, key=sort_key)
    
    for speaker, todo in all_todos_sorted[:25]:
        report.append(f"- **{speaker}**: {todo}\n")
    
    if len(all_todos) > 25:
        report.append(f"\n... 还有 {len(all_todos) - 25} 项待办\n")
    
    # 协同事项总览
    report.append("\n---\n\n")
    report.append("## 🤝 团队协同事项总览\n\n")
    
    all_collabs = []
    for speaker, data in all_speakers.items():
        for collab in data['collabs']:
            all_collabs.append((speaker, collab))
    
    for speaker, collab in sorted(all_collabs, key=lambda x: len(x[1]), reverse=True)[:15]:
        report.append(f"- **{speaker}**: {collab}\n")
    
    if len(all_collabs) > 15:
        report.append(f"\n... 还有 {len(all_collabs) - 15} 项协同\n")
    
    # 优化建议总览
    report.append("\n---\n\n")
    report.append("## 💡 团队优化建议总览\n\n")
    
    all_suggestions = []
    for speaker, data in all_speakers.items():
        for sug in data['suggestions']:
            all_suggestions.append((speaker, sug))
    
    for speaker, sug in sorted(all_suggestions, key=lambda x: len(x[1]), reverse=True)[:15]:
        report.append(f"- **{speaker}**: {sug}\n")
    
    if len(all_suggestions) > 15:
        report.append(f"\n... 还有 {len(all_suggestions) - 15} 条建议\n")
    
    # 保存
    with open('/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/team_report_final.md', 'w', encoding='utf-8') as f:
        f.write("".join(report))
    
    print("\n" + "=" * 80)
    print("✅ 分析完成！")
    print("=" * 80)
    print(f"\n📄 报告已保存：team_report_final.md")
    print(f"👥 共识别 {len(all_speakers)} 位发言人")
    print(f"📅 共分析 {len(meetings_info)} 场会议")
    
    print("\n【核心团队成员统计】")
    for cm in core_order:
        if cm in all_speakers:
            data = all_speakers[cm]
            print(f"  ✓ {cm}: {data['count']} 次发言，{len(data['todos'])} 项待办，{len(data['suggestions'])} 条建议")
    
    print("\n【身份识别统计 Top10】")
    for ident, count in id_stats.most_common(10):
        print(f"  {ident}: {count} 段发言")

if __name__ == "__main__":
    main()
