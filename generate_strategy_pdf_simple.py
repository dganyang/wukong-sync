#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
乾润科技战略会议材料 PDF 生成器（简化版）
"""

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.enums import TA_CENTER
import os

# 注册中文字体
font_path = "/System/Library/Fonts/STHeiti Light.ttc"
if os.path.exists(font_path):
    pdfmetrics.registerFont(TTFont('Chinese', font_path))
    print(f"成功注册字体：{font_path}")
else:
    print("字体注册失败，使用默认字体")

# 创建 PDF
doc = SimpleDocTemplate(
    "战略会议_核心议题深度讨论.pdf",
    pagesize=A4,
    rightMargin=2*cm,
    leftMargin=2*cm,
    topMargin=2*cm,
    bottomMargin=2*cm
)

story = []

# 样式定义
title_style = ParagraphStyle(
    'Title',
    parent=getSampleStyleSheet()['Heading1'],
    fontName='Chinese',
    fontSize=32,
    leading=40,
    alignment=TA_CENTER,
    textColor=colors.HexColor('#c41e3a'),
    spaceAfter=30
)

heading_style = ParagraphStyle(
    'Heading',
    parent=getSampleStyleSheet()['Heading2'],
    fontName='Chinese',
    fontSize=22,
    leading=30,
    textColor=colors.HexColor('#c41e3a'),
    spaceAfter=15,
    spaceBefore=15
)

subheading_style = ParagraphStyle(
    'SubHeading',
    parent=getSampleStyleSheet()['Heading3'],
    fontName='Chinese',
    fontSize=18,
    leading=24,
    textColor=colors.HexColor('#2980b9'),
    spaceAfter=12
)

normal_style = ParagraphStyle(
    'Normal',
    parent=getSampleStyleSheet()['Normal'],
    fontName='Chinese',
    fontSize=16,
    leading=22,
    textColor=colors.HexColor('#333333'),
    spaceAfter=10
)

highlight_style = ParagraphStyle(
    'Highlight',
    parent=getSampleStyleSheet()['Normal'],
    fontName='Chinese',
    fontSize=18,
    leading=26,
    textColor=colors.HexColor('#c41e3a'),
    backColor=colors.HexColor('#fff3cd'),
    spaceAfter=20,
    spaceBefore=20
)

# 封面
story.append(Spacer(1, 4*cm))
story.append(Paragraph("乾润科技战略研讨会", title_style))
story.append(Paragraph("聚焦核心问题 · 深度头脑风暴", 
    ParagraphStyle('Subtitle', parent=getSampleStyleSheet()['Heading2'], 
                   fontName='Chinese', fontSize=20, textColor=colors.HexColor('#2c3e50'), 
                   alignment=TA_CENTER, spaceAfter=50)))

# 会议信息
info_data = [
    ['会议时间：', '2026年 4 月 3 日'],
    ['主持人：', '许洋'],
    ['参会人员：', '项目部核心团队'],
    ['会议时长：', '3-4 小时（深度讨论）'],
]
info_table = Table(info_data, colWidths=[5*cm, 8*cm])
info_table.setStyle(TableStyle([
    ('FONTNAME', (0, 0), (-1, -1), 'Chinese'),
    ('FONTSIZE', (0, 0), (-1, -1), 16),
    ('TEXTCOLOR', (0, 0), (0, -1), colors.HexColor('#2c3e50')),
    ('ALIGN', (0, 0), (0, -1), 'RIGHT'),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
]))
story.append(info_table)
story.append(Spacer(1, 3*cm))

# 会议目标
story.append(Paragraph("🎯 会议目标", heading_style))
story.append(Paragraph("不是汇报成绩，而是解决真问题", normal_style))
story.append(Paragraph("不是泛泛而谈，而是形成可执行决策", normal_style))
story.append(Paragraph("不是领导讲话，而是全员头脑风暴", normal_style))
story.append(Spacer(1, 1*cm))

# Q1 复盘
story.append(Paragraph("📊 Q1 一句话复盘", heading_style))
q1_text = """<para fontName="Chinese" fontSize="18" color="#c41e3a">
业绩达标（168.1 万，达成率 106.7%），但靠吃老本；<br/>
Q2 若不突破新客户增长，下半年可能断崖。
</para>"""
story.append(Paragraph(q1_text, highlight_style))
story.append(Spacer(1, 2*cm))

# 分页
from reportlab.platypus import PageBreak
story.append(PageBreak())

# 核心议题一
story.append(Paragraph("🔴 核心议题一：新客户从哪里来？", heading_style))
story.append(Paragraph("建议讨论时间：90 分钟", normal_style))
story.append(Spacer(1, 0.5*cm))

story.append(Paragraph("战略顾问的深度提问", subheading_style))
story.append(Paragraph("问题 1：获客渠道诊断", subheading_style))
story.append(Paragraph("• 目前 80% 的客户来自哪里？", normal_style))
story.append(Paragraph("• 过去 3 个月，主动获取的新客户有几个？成交了几个？", normal_style))
story.append(Paragraph("• 如果 AI 营销系统不上线，靠现有方式，Q2 能新增多少客户？", normal_style))
story.append(Spacer(1, 0.5*cm))

story.append(Paragraph("问题 2：投入决心", subheading_style))
story.append(Paragraph("• 新媒体运营谁来负责？每天花多少时间？", normal_style))
story.append(Paragraph("• 是否愿意为获客付费？（广告投放预算？展会费用？）", normal_style))
story.append(Paragraph("• 如果 6 月底前 AI 系统没上线，谁承担责任？", normal_style))
story.append(Spacer(1, 0.5*cm))

story.append(Paragraph("问题 3：执行细节", subheading_style))
story.append(Paragraph("• 每日主动加人——加多少人？通过什么渠道？话术是什么？", normal_style))
story.append(Paragraph("• 抖音/视频号发什么内容？", normal_style))
story.append(Paragraph("• 线索来了之后，谁跟进？多久响应？转化率目标是多少？", normal_style))
story.append(Spacer(1, 1*cm))

story.append(Paragraph("💡 头脑风暴引导", subheading_style))
story.append(Paragraph("分组讨论（15 分钟）：A 组列出 5 个最低成本获客方式；B 组列出 5 个最高效获客方式；合并投票选出 TOP3 立即执行", normal_style))
story.append(Spacer(1, 0.5*cm))

story.append(Paragraph("✅ 决策清单", subheading_style))
decisions = [
    "Q2 新增客户目标：____个/月（建议≥30 个）",
    "AI 营销系统负责人：_______，上线截止日：___月___日",
    "新媒体运营负责人：_______，首条视频发布日：___月___日",
    "每日主动加人目标：____个/人/天",
    "获客预算审批：_______元"
]
for d in decisions:
    story.append(Paragraph(d, ParagraphStyle('Decision', parent=normal_style, textColor=colors.HexColor('#27ae60'), leftIndent=20)))

story.append(Spacer(1, 2*cm))
story.append(PageBreak())

# 核心议题二
story.append(Paragraph("🔴 核心议题二：为什么留不住客户？", heading_style))
story.append(Paragraph("建议讨论时间：90 分钟", normal_style))
story.append(Spacer(1, 0.5*cm))

story.append(Paragraph("战略顾问的深度提问", subheading_style))
story.append(Paragraph("问题 1：流失真相", subheading_style))
story.append(Paragraph("• 去年流失了多少客户？流失率是多少？", normal_style))
story.append(Paragraph("• 流失客户中，A 类（优质）占比多少？", normal_style))
story.append(Paragraph("• 他们为什么不回来了？（价格？交付？质量？服务？）", normal_style))
story.append(Spacer(1, 0.5*cm))

story.append(Paragraph("问题 2：客户分级", subheading_style))
story.append(Paragraph("• 我们现在有没有客户分级管理？（A/B/C 类标准？）", normal_style))
story.append(Paragraph("• A 类客户有没有差异化服务？（优先排产？专属客服？返利政策？）", normal_style))
story.append(Paragraph("• C 类客户为什么还在合作？", normal_style))
story.append(Spacer(1, 0.5*cm))

story.append(Paragraph("问题 3：激活方案", subheading_style))
story.append(Paragraph("• 流失的 A 类客户，有没有挽回计划？谁去联系？", normal_style))
story.append(Paragraph("• 老客户复购率是多少？如何提升到 70% 以上？", normal_style))
story.append(Paragraph("• 要不要搞客户回访月？许总亲自打多少个电话？", normal_style))
story.append(Spacer(1, 1*cm))

story.append(Paragraph("💡 头脑风暴引导", subheading_style))
story.append(Paragraph("数据分析（提前准备）：打印流失客户清单，现场投票哪些可以挽回、哪些应该放弃", normal_style))
story.append(Paragraph("客户分级工作坊（30 分钟）：第一步定义 A 类客户标准；第二步现有客户逐一归类；第三步制定 A 类客户服务清单（至少 5 项特权）", normal_style))
story.append(Spacer(1, 0.5*cm))

story.append(Paragraph("✅ 决策清单", subheading_style))
decisions_2 = [
    "客户分级标准通过（是/否）",
    "A 类客户名单：____个（现场统计）",
    "流失客户召回计划：负责人_______，目标挽回___个",
    "客户维护责任制：谁签单谁负责（是/否）",
    "C 类客户清理计划：淘汰___个，释放产能"
]
for d in decisions_2:
    story.append(Paragraph(d, ParagraphStyle('Decision', parent=normal_style, textColor=colors.HexColor('#27ae60'), leftIndent=20)))

story.append(Spacer(1, 2*cm))
story.append(PageBreak())

# 会议议程
story.append(Paragraph("⏰ 会议议程建议", heading_style))
agenda_data = [
    ['时间', '环节', '内容'],
    ['09:00-09:15', '开场', '许总说明会议目标和规则'],
    ['09:15-10:45', '议题一', '新客户从哪里来？（90 分钟）'],
    ['10:45-11:00', '休息', '茶歇'],
    ['11:00-12:30', '议题二', '为什么留不住客户？（90 分钟）'],
    ['12:30-14:00', '午餐', '休息'],
    ['14:00-15:00', '议题三', '如何让团队更有狼性？（可选）'],
    ['15:00-15:30', '总结', '形成决议清单，拍照留存']
]
agenda_table = Table(agenda_data, colWidths=[3*cm, 3*cm, 8*cm])
agenda_table.setStyle(TableStyle([
    ('FONTNAME', (0, 0), (-1, -1), 'Chinese'),
    ('FONTSIZE', (0, 0), (-1, -1), 13),
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2c3e50')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
    ('GRID', (0, 0), (-1, -1), 1, colors.grey),
    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f8f9fa')]),
    ('TOPPADDING', (0, 0), (-1, -1), 8),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
]))
story.append(agenda_table)
story.append(Spacer(1, 2*cm))

# 输出要求
story.append(Paragraph("📋 会议输出要求", heading_style))
output_text = """<para fontName="Chinese" fontSize="17" color="#c41e3a">
每个议题必须形成：<br/>
✅ 明确的决策（是/否/待定）<br/>
✅ 责任人（只能是一个人）<br/>
✅ 截止时间（具体到日期）<br/>
✅ 验收标准（如何算完成）<br/><br/>
禁止事项：<br/>
❌ 再研究研究 ❌ 回头再说 ❌ 大家一起负责 ❌ 尽快完成
</para>"""
story.append(Paragraph(output_text, highlight_style))
story.append(Spacer(1, 2*cm))

# 战略顾问提醒
story.append(Paragraph("💡 战略顾问的最后提醒", heading_style))
reminder_text = """<para fontName="Chinese" fontSize="18">
三个不要：<br/>
1. 不要用大环境不好当借口<br/>
2. 不要用大家都这样当理由<br/>
3. 不要用已经很好了当终点<br/><br/>
三个要：<br/>
1. 要敢于承认问题<br/>
2. 要敢于打破常规<br/>
3. 要敢于对自己下狠手<br/><br/>
记住：Q2 是新客户拓展的生死战，不是遭遇战。<br/>
赢了，全年 1000 万可期；输了，下半年可能断崖。
</para>"""
story.append(Paragraph(reminder_text, highlight_style))

# 页脚
story.append(Spacer(1, 2*cm))
story.append(Paragraph("会议材料版本：V2.0（战略顾问精简版） | 2026年 4 月 2 日", 
    ParagraphStyle('Footer', parent=normal_style, fontSize=11, textColor=colors.HexColor('#7f8c8d'), alignment=TA_CENTER)))

# 构建 PDF
doc.build(story)
print("\n✅ PDF 文档已生成：战略会议_核心议题深度讨论.pdf")
print("  页面大小：A4")
print("  特点：大字体、颜色标注重点")
