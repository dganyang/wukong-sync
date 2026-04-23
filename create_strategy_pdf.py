#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
战略会议核心议题深度讨论材料（精简版）
大字体、颜色标注、适合投影
"""

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# 注册中文字体
try:
    pdfmetrics.registerFont(TTFont('STHeiti', '/System/Library/Fonts/STHeiti Light.ttc'))
    print("✓ 成功注册字体：/System/Library/Fonts/STHeiti Light.ttc")
except Exception as e:
    print(f"字体注册失败：{e}")

def create_pdf():
    doc = SimpleDocTemplate(
        "战略会议_核心议题深度讨论.pdf",
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )
    
    story = []
    styles = getSampleStyleSheet()
    
    # 自定义样式 - 大字体
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=32,
        textColor=colors.HexColor('#C00000'),  # 深红色
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='STHeiti'
    )
    
    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Heading2'],
        fontSize=24,
        textColor=colors.HexColor('#1F4E79'),  # 深蓝色
        spaceAfter=20,
        spaceBefore=20,
        fontName='STHeiti'
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading3'],
        fontSize=20,
        textColor=colors.HexColor('#2E75B6'),  # 蓝色
        spaceAfter=15,
        spaceBefore=15,
        fontName='STHeiti'
    )
    
    normal_style = ParagraphStyle(
        'CustomNormal',
        parent=styles['Normal'],
        fontSize=16,
        spaceAfter=12,
        fontName='STHeiti'
    )
    
    highlight_style = ParagraphStyle(
        'CustomHighlight',
        parent=styles['Normal'],
        fontSize=18,
        textColor=colors.HexColor('#C00000'),  # 红色
        spaceAfter=12,
        fontName='STHeiti'
    )
    
    question_style = ParagraphStyle(
        'CustomQuestion',
        parent=styles['Normal'],
        fontSize=16,
        textColor=colors.HexColor('#1F4E79'),  # 蓝色
        leftIndent=20,
        spaceAfter=10,
        fontName='STHeiti'
    )
    
    # ========== 封面 ==========
    story.append(Spacer(1, 100))
    story.append(Paragraph("乾润科技 2026 年战略会议", title_style))
    story.append(Spacer(1, 30))
    story.append(Paragraph("核心议题深度讨论", subtitle_style))
    story.append(Spacer(1, 50))
    
    story.append(Paragraph("⚠️ 重要提示", heading_style))
    story.append(Paragraph("今天的会议只聚焦 2 个核心问题", highlight_style))
    story.append(Paragraph("其他议题可另行安排专题会", normal_style))
    story.append(Spacer(1, 80))
    
    story.append(Paragraph("会议时间：2026年 4 月 3 日", normal_style))
    story.append(Paragraph("主持人：许洋", normal_style))
    story.append(Paragraph("形式：战略顾问引导 + 团队头脑风暴", normal_style))
    story.append(PageBreak())
    
    # ========== 第一页：背景与核心风险 ==========
    story.append(Paragraph("一、Q1 复盘：成绩背后的危机", subtitle_style))
    
    # Q1 数据表格
    q1_data = [
        ['指标', '目标', '实际', '达成率'],
        ['销售额', '157.5 万', '168.1 万', '✅ 106.7%'],
        ['保底目标', '136.5 万', '168.1 万', '✅ 123.2%']
    ]
    t = Table(q1_data, colWidths=[120, 100, 100, 100])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2E75B6')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'STHeiti'),
        ('FONTSIZE', (0, 0), (-1, -1), 14),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#D6EAF8')),
    ]))
    story.append(t)
    story.append(Spacer(1, 25))
    
    story.append(Paragraph("🔴 四大核心风险（按严重程度排序）", heading_style))
    
    risks = [
        "【🔴 严重】新客户增长不足 —— 长期经营风险，可能 Q3-Q4 业绩断崖",
        "【🔴 严重】去年客户流失严重 —— 存量市场萎缩，吃老本不可持续",
        "【🟡 中等】订单交付周期过长 —— 客户满意度下降，复购率降低",
        "【🟡 中等】成交积极性不高 —— 转化率偏低，错失机会"
    ]
    
    for risk in risks:
        story.append(Paragraph(risk, normal_style if "🟡" in risk else highlight_style))
    
    story.append(Spacer(1, 30))
    story.append(Paragraph("💡 战略洞察", heading_style))
    story.append(Paragraph("Q1 达标主要靠存量客户支撑，新增客户乏力。", normal_style))
    story.append(Paragraph("<b>Q2 是新客户拓展的生死战，不是遭遇战！</b>", highlight_style))
    story.append(PageBreak())
    
    # ========== 第二页：议题一 ==========
    story.append(Paragraph("议题一：新客户从哪里来？", subtitle_style))
    story.append(Paragraph("<b>建议时长：90 分钟（含头脑风暴）</b>", normal_style))
    story.append(Spacer(1, 20))
    
    story.append(Paragraph("📊 现状诊断", heading_style))
    story.append(Paragraph("• Q1 新增客户数量：<font color='red'><b>严重不足</b></font>（估计<10 个）", normal_style))
    story.append(Paragraph("• Q2 目标：月均新增≥30 个，AI 营销系统 6 月底上线", normal_style))
    story.append(Paragraph("• 差距：<font color='red'><b>巨大</b></font>，必须破局", normal_style))
    story.append(Spacer(1, 20))
    
    story.append(Paragraph("❓ 战略顾问深度提问", heading_style))
    
    questions_1 = [
        "<b>问题 1：获客渠道诊断</b><br/>• 目前 80% 的客户来自哪里？<br/>• 过去 3 个月，主动获取的新客户有几个？成交了几个？<br/>• 如果 AI 营销系统不上线，靠现有方式，Q2 能新增多少客户？",
        "<b>问题 2：投入决心</b><br/>• 新媒体运营需要持续投入内容创作，谁来负责？每天花多少时间？<br/>• 是否愿意为获客付费？（广告投放预算？展会费用？）<br/>• 如果 6 月底前 AI 系统没上线，谁承担责任？",
        "<b>问题 3：执行细节</b><br/>• 每日主动加人——加多少人？通过什么渠道？话术是什么？<br/>• 抖音/视频号发什么内容？（技术科普？案例展示？工厂日常？）<br/>• 线索来了之后，谁跟进？多久响应？转化率目标是多少？"
    ]
    
    for q in questions_1:
        story.append(Paragraph(q, question_style))
    
    story.append(Spacer(1, 25))
    story.append(Paragraph("🧠 团队头脑风暴（20 分钟）", heading_style))
    story.append(Paragraph("<b>分组讨论：</b>每组提出 3 个低成本获客方案，并评估可行性", normal_style))
    story.append(Spacer(1, 20))
    
    story.append(Paragraph("✅ 必须形成的决策", heading_style))
    decisions_1 = [
        "【 】Q2 新增客户目标分解到月/周（具体数字）",
        "【 】AI 营销系统负责人和上线时间（签字画押）",
        "【 】新媒体运营预算审批（金额+来源）",
        "【 】每日加人考核机制（数量 + 质量）"
    ]
    for d in decisions_1:
        story.append(Paragraph(d, normal_style))
    
    story.append(PageBreak())
    
    # ========== 第三页：议题二 ==========
    story.append(Paragraph("议题二：为什么留不住客户？", subtitle_style))
    story.append(Paragraph("<b>建议时长：90 分钟（含头脑风暴）</b>", normal_style))
    story.append(Spacer(1, 20))
    
    story.append(Paragraph("📊 现状诊断", heading_style))
    story.append(Paragraph("• 去年客户流失率：<font color='red'><b>严重</b></font>（需财务提供准确数据）", normal_style))
    story.append(Paragraph("• 流失客户中，A 类（优质）占比？B 类/C 类占比？", normal_style))
    story.append(Paragraph("• 影响：收入不稳定，获客成本浪费", normal_style))
    story.append(Spacer(1, 20))
    
    story.append(Paragraph("❓ 战略顾问深度提问", heading_style))
    
    questions_2 = [
        "<b>问题 1：流失真相</b><br/>• 去年流失了多少客户？流失率是多少？<br/>• 流失客户中，A 类（优质）占比多少？B 类/C 类占比多少？<br/>• 他们为什么不回来了？（价格？交付？质量？服务？）",
        "<b>问题 2：客户分级</b><br/>• 我们现在有没有客户分级管理？（A/B/C 类标准？）<br/>• A 类客户有没有差异化服务？（优先排产？专属客服？返利政策？）<br/>• C 类客户（低毛利、事多、回款慢）为什么还在合作？",
        "<b>问题 3：激活方案</b><br/>• 流失的 A 类客户，有没有挽回计划？谁去联系？<br/>• 老客户复购率是多少？如何提升到 70% 以上？<br/>• 要不要搞客户回访月？许总亲自打多少个电话？"
    ]
    
    for q in questions_2:
        story.append(Paragraph(q, question_style))
    
    story.append(Spacer(1, 25))
    story.append(Paragraph("🧠 团队头脑风暴（20 分钟）", heading_style))
    story.append(Paragraph("<b>工作坊：</b>现场制定客户分级标准（A/B/C 类），并列出前 10 大流失客户的召回方案", normal_style))
    story.append(Spacer(1, 20))
    
    story.append(Paragraph("✅ 必须形成的决策", heading_style))
    decisions_2 = [
        "【 】客户分级标准通过（A/B/C 类定义）",
        "【 】客户维护责任制（谁签单谁负责）",
        "【 】流失客户召回计划（名单 + 责任人 + 时间）",
        "【 】A 类客户差异化服务政策"
    ]
    for d in decisions_2:
        story.append(Paragraph(d, normal_style))
    
    story.append(PageBreak())
    
    # ========== 第四页：备选议题与行动计划 ==========
    story.append(Paragraph("备选议题（时间充裕时讨论）", subtitle_style))
    
    story.append(Paragraph("议题三：团队狼性文化（60 分钟）", heading_style))
    story.append(Paragraph("核心问题：是能力问题？意愿问题？还是钱没给到位？", normal_style))
    story.append(Paragraph("决策项：激励政策调整、销售竞赛方案、管理层支持措施", normal_style))
    story.append(Spacer(1, 20))
    
    story.append(Paragraph("📋 会后立即行动（本周内）", heading_style))
    actions = [
        ["事项", "负责人", "完成时间"],
        ["新媒体账号定位与内容规划", "待定", "4 月 4 日"],
        ["成交流程与话术定稿", "待定", "4 月 5 日"],
        ["客户分级台账建立", "待定", "4 月 6 日"],
        ["AI 营销系统方案确定", "待定", "4 月 6 日"]
    ]
    t = Table(actions, colWidths=[200, 120, 100])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2E75B6')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'STHeiti'),
        ('FONTSIZE', (0, 0), (-1, -1), 14),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#E8F4F8')),
    ]))
    story.append(t)
    story.append(Spacer(1, 30))
    
    story.append(Paragraph("💡 会议原则", heading_style))
    principles = [
        "• <b>少即是多</b>：一天彻底解决 2 个问题，胜过泛泛而谈 10 个",
        "• <b>决策导向</b>：每个议题必须形成明确决议（是/否/待定 + 负责人 + 时间）",
        "• <b>全员参与</b>：头脑风暴环节每人必须发言",
        "• <b>结果追踪</b>：会后 24 小时输出纪要，每周检查进度"
    ]
    for p in principles:
        story.append(Paragraph(p, normal_style))
    
    story.append(Spacer(1, 40))
    story.append(Paragraph("祝会议顺利！🚀", ParagraphStyle('Closing', parent=normal_style, alignment=TA_CENTER, fontSize=20, textColor=colors.HexColor('#C00000'))))
    
    # 构建 PDF
    doc.build(story)
    print("\n✅ PDF 文档已生成：战略会议_核心议题深度讨论.pdf")
    print("  页面大小：A4 (210mm × 297mm)")
    print("  特点：大字体、颜色标注重点、适合投影")

if __name__ == "__main__":
    create_pdf()
