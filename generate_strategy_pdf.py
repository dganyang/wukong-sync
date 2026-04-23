#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
乾润科技战略会议材料 PDF 生成器（视觉优化版）
特点：大字体、颜色标注、专业排版
"""

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm, inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.enums import TA_CENTER, TA_LEFT
import os

# 注册中文字体
font_paths = [
    "/System/Library/Fonts/STHeiti Light.ttc",
    "/System/Library/Fonts/STHeiti Medium.ttc",
    "/System/Library/Fonts/PingFang.ttc",
]

registered_font = None
for font_path in font_paths:
    if os.path.exists(font_path):
        try:
            pdfmetrics.registerFont(TTFont('Chinese', font_path))
            registered_font = 'Chinese'
            print(f"✓ 成功注册字体：{font_path}")
            break
        except Exception as e:
            continue

if not registered_font:
    # 尝试使用系统黑体
    try:
        pdfmetrics.registerFont(TTFont('Chinese', '/System/Library/Fonts/Supplemental/Songti.ttc'))
        registered_font = 'Chinese'
        print(f"✓ 备用字体注册成功")
    except:
        print("⚠️ 字体注册失败，可能影响中文显示")
        registered_font = 'Helvetica'

# 创建 PDF 文档
doc = SimpleDocTemplate(
    "战略会议_核心议题深度讨论.pdf",
    pagesize=A4,
    rightMargin=1.5*cm,
    leftMargin=1.5*cm,
    topMargin=1.5*cm,
    bottomMargin=1.5*cm
)

# 存储所有元素
story = []

# 定义样式
title_style = ParagraphStyle(
    'CustomTitle',
    parent=getSampleStyleSheet()['Heading1'],
    fontName=registered_font,
    fontSize=28,
    leading=36,
    alignment=TA_CENTER,
    textColor=colors.HexColor('#1a1a1a'),
    spaceAfter=30,
    spaceBefore=20
)

subtitle_style = ParagraphStyle(
    'CustomSubtitle',
    parent=getSampleStyleSheet()['Heading2'],
    fontName=registered_font,
    fontSize=20,
    leading=28,
    textColor=colors.HexColor('#c41e3a'),  # 红色
    alignment=TA_CENTER,
    spaceAfter=20,
    spaceBefore=15
)

heading_style = ParagraphStyle(
    'CustomHeading',
    parent=getSampleStyleSheet()['Heading3'],
    fontName=registered_font,
    fontSize=18,
    leading=24,
    textColor=colors.HexColor('#2c3e50'),
    spaceAfter=15,
    spaceBefore=15,
    borderPadding=10,
    borderWidth=2,
    borderColor=colors.HexColor('#c41e3a'),
    backColor=colors.HexColor('#f8f9fa')
)

question_style = ParagraphStyle(
    'Question',
    parent=getSampleStyleSheet()['Normal'],
    fontName=registered_font,
    fontSize=16,
    leading=24,
    textColor=colors.HexColor('#2980b9'),  # 蓝色问题
    spaceAfter=12,
    spaceBefore=12,
    leftIndent=20
)

normal_style = ParagraphStyle(
    'CustomNormal',
    parent=getSampleStyleSheet()['Normal'],
    fontName=registered_font,
    fontSize=14,
    leading=20,
    textColor=colors.HexColor('#333333'),
    spaceAfter=10
)

highlight_style = ParagraphStyle(
    'Highlight',
    parent=getSampleStyleSheet()['Normal'],
    fontName=registered_font,
    fontSize=16,
    leading=24,
    textColor=colors.HexColor('#c41e3a'),  # 红色重点
    backColor=colors.HexColor('#fff3cd'),  # 黄色背景
    spaceAfter=15,
    spaceBefore=15,
    borderPadding=15,
    borderWidth=1,
    borderColor=colors.HexColor('#c41e3a')
)

decision_style = ParagraphStyle(
    'Decision',
    parent=getSampleStyleSheet()['Normal'],
    fontName=registered_font,
    fontSize=15,
    leading=22,
    textColor=colors.HexColor('#27ae60'),  # 绿色决策
    spaceAfter=12,
    leftIndent=30
)

# ========== 封面页 ==========
story.append(Spacer(1, 3*cm))

title_text = """<para align="center" fontName="{}" fontSize="36" color="#c41e3a" spaceAfter="30">
<b>乾润科技战略研讨会</b>
</para>""".format(registered_font)
story.append(Paragraph(title_text, title_style))

subtitle_text = """<para align="center" fontName="{}" fontSize="24" color="#2c3e50" spaceAfter="50">
聚焦核心问题 · 深度头脑风暴
</para>""".format(registered_font)
story.append(Paragraph(subtitle_text, subtitle_style))

story.append(Spacer(1, 2*cm))

info_data = [
    ['会议时间：', '2026年 4 月 3 日'],
    ['主持人：', '许洋'],
    ['参会人员：', '项目部核心团队'],
    ['会议时长：', '3-4 小时（深度讨论）'],
]
info_table = Table(info_data, colWidths=[4*cm, 8*cm])
info_table.setStyle(TableStyle([
    ('FONTNAME', (0, 0), (-1, -1), registered_font),
    ('FONTSIZE', (0, 0), (-1, -1), 16),
    ('TEXTCOLOR', (0, 0), (0, -1), colors.HexColor('#2c3e50')),
    ('TEXTCOLOR', (1, 0), (1, -1), colors.HexColor('#1a1a1a')),
    ('ALIGN', (0, 0), (0, -1), 'RIGHT'),
    ('ALIGN', (1, 0), (1, -1), 'LEFT'),
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 15),
]))
story.append(info_table)

story.append(Spacer(1, 3*cm))

# ========== 会议目标 ==========
story.append(Paragraph("<b>🎯 会议目标</b>", heading_style))

goal_text = """<para fontName="{}" fontSize="16" leading="24">
<b style="color="#c41e3a">不是</b>汇报成绩，<b style="color="#c41e3a">而是</b>解决真问题<br/>
<b style="color="#c41e3a">不是</b>泛泛而谈，<b style="color="#c41e3a">而是</b>形成可执行决策<br/>
<b style="color="#c41e3a">不是</b>领导讲话，<b style="color="#c41e3a">而是</b>全员头脑风暴
</para>""".format(registered_font)
story.append(Paragraph(goal_text, normal_style))

story.append(Spacer(1, 1*cm))

# Q1 复盘
highlight_q1 = """<para fontName="{}" fontSize="18" leading="26" align="center">
<b style="color="#c41e3a">Q1 一句话复盘：</b><br/>
业绩达标（168.1 万，达成率 106.7%），但靠"吃老本"；<br/>
<b style="color="#c41e3a; font-size:20">Q2 若不突破新客户增长，下半年可能断崖。</b>
</para>""".format(registered_font)
story.append(Paragraph(highlight_q1, highlight_style))

story.append(PageBreak())

# ========== 核心议题一 ==========
story.append(Paragraph("<b>🔴 核心议题一：新客户从哪里来？</b>", heading_style))
story.append(Paragraph("<i>建议讨论时间：90 分钟</i>", normal_style))

story.append(Paragraph("<b>战略顾问的深度提问</b>", heading_style))

questions_1 = [
    "<b>问题 1：获客渠道诊断</b><br/>• 目前 80% 的客户来自哪里？<br/>• 过去 3 个月，主动获取的新客户有几个？成交了几个？<br/>• 如果 AI 营销系统不上线，靠现有方式，Q2 能新增多少客户？",
    "<b>问题 2：投入决心</b><br/>• 新媒体运营需要持续投入内容创作，谁来负责？每天花多少时间？<br/>• 是否愿意为获客付费？（广告投放预算？展会费用？）<br/>• 如果 6 月底前 AI 系统没上线，谁承担责任？",
    "<b>问题 3：执行细节</b><br/>• 每日主动加人——加多少人？通过什么渠道？话术是什么？<br/>• 抖音/视频号发什么内容？（技术科普？案例展示？工厂日常？）<br/>• 线索来了之后，谁跟进？多久响应？转化率目标是多少？"
]

for q in questions_1:
    story.append(Paragraph(q.format(registered_font), question_style))

story.append(Spacer(1, 0.5*cm))

story.append(Paragraph("<b>💡 头脑风暴引导</b>", heading_style))

brainstorm_1 = """<para fontName="{}" fontSize="15" leading="22">
<b style="color:#2980b9">分组讨论（15 分钟）：</b><br/>
A 组：列出 5 个最低成本的获客方式<br/>
B 组：列出 5 个最高效的获客方式<br/>
合并投票，选出 TOP3 立即执行
</para>""".format(registered_font)
story.append(Paragraph(brainstorm_1, normal_style))

story.append(Spacer(1, 0.5*cm))

decisions_1 = [
    "Q2 新增客户目标：____个/月（建议≥30 个）",
    "AI 营销系统负责人：_______，上线截止日：___月___日",
    "新媒体运营负责人：_______，首条视频发布日：___月___日",
    "每日主动加人目标：____个/人/天",
    "获客预算审批：_______元（广告/展会/内容制作）"
]

story.append(Paragraph("<b>✅ 决策清单</b>", heading_style))
for d in decisions_1:
    story.append(Paragraph(d, decision_style))

story.append(PageBreak())

# ========== 核心议题二 ==========
story.append(Paragraph("<b>🔴 核心议题二：为什么留不住客户？</b>", heading_style))
story.append(Paragraph("<i>建议讨论时间：90 分钟</i>", normal_style))

story.append(Paragraph("<b>战略顾问的深度提问</b>", heading_style))

questions_2 = [
    "<b>问题 1：流失真相</b><br/>• 去年流失了多少客户？流失率是多少？<br/>• 流失客户中，A 类（优质）占比多少？B 类/C 类占比多少？<br/>• 他们为什么不回来了？（价格？交付？质量？服务？）",
    "<b>问题 2：客户分级</b><br/>• 我们现在有没有客户分级管理？（A/B/C 类标准？）<br/>• A 类客户有没有差异化服务？（优先排产？专属客服？返利政策？）<br/>• C 类客户（低毛利、事多、回款慢）为什么还在合作？",
    "<b>问题 3：激活方案</b><br/>• 流失的 A 类客户，有没有挽回计划？谁去联系？<br/>• 老客户复购率是多少？如何提升到 70% 以上？<br/>• 要不要搞客户回访月？许总亲自打多少个电话？"
]

for q in questions_2:
    story.append(Paragraph(q.format(registered_font), question_style))

story.append(Spacer(1, 0.5*cm))

story.append(Paragraph("<b>💡 头脑风暴引导</b>", heading_style))

brainstorm_2 = """<para fontName="{}" fontSize="15" leading="22">
<b style="color:#2980b9">数据分析（提前准备）：</b><br/>
打印流失客户清单（名称、最后下单时间、累计金额、推测流失原因）<br/>
现场投票：哪些是可以挽回的？哪些应该放弃？<br/><br/>
<b style="color:#2980b9">客户分级工作坊（30 分钟）：</b><br/>
第一步：定义 A 类客户标准（参考：毛利≥35%、首付≥50%、回款≤35 天、年采购≥30 万）<br/>
第二步：现有客户逐一归类（A/B/C）<br/>
第三步：制定 A 类客户服务清单（至少 5 项特权）
</para>""".format(registered_font)
story.append(Paragraph(brainstorm_2, normal_style))

story.append(Spacer(1, 0.5*cm))

decisions_2 = [
    "客户分级标准通过（是/否）",
    "A 类客户名单：____个（现场统计）",
    "流失客户召回计划：负责人_______，目标挽回___个",
    "客户维护责任制：谁签单谁负责（是/否）",
    "C 类客户清理计划：淘汰___个，释放产能"
]

story.append(Paragraph("<b>✅ 决策清单</b>", heading_style))
for d in decisions_2:
    story.append(Paragraph(d, decision_style))

story.append(PageBreak())

# ========== 备选议题三 ==========
story.append(Paragraph("<b>🟡 备选议题三：如何让团队更有狼性？</b>", heading_style))
story.append(Paragraph("<i>建议讨论时间：60 分钟（如超时则延后到周例会）</i>", normal_style))

story.append(Paragraph("<b>战略顾问的深度提问</b>", heading_style))

questions_3 = [
    "<b>问题 1：激励有效性</b><br/>• 现有的提成制度，销售觉得有吸引力吗？<br/>• 新客户开拓奖（50-100 元/个）够不够？要不要提高到 200-500 元？<br/>• 年度超额利润分享（30%-50%），大家清楚规则吗？",
    "<b>问题 2：能力 vs 意愿</b><br/>• 成交积极性不高，是因为不会卖（能力）？还是不想卖（意愿）？<br/>• 如果是能力问题，要不要搞话术培训和角色扮演？<br/>• 如果是意愿问题，是不是钱没给到位？还是氛围太安逸？",
    "<b>问题 3：管理层支持</b><br/>• 销售需要领导提供什么支持？（样品？报价快速响应？技术支持？）<br/>• 许总你每周花多少时间和销售一起见客户？<br/>• 有没有陪访机制？管理层下一线？"
]

for q in questions_3:
    story.append(Paragraph(q.format(registered_font), question_style))

story.append(Spacer(1, 0.5*cm))

decisions_3 = [
    "调整新客户开拓奖：_______元/个（建议 200 元起）",
    "销售竞赛方案：_______（月度 PK？季度冠军奖？）",
    "话术培训计划：___月___日前完成第一轮演练",
    "管理层陪访制度：许总每月陪访___次"
]

story.append(Paragraph("<b>✅ 决策清单</b>", heading_style))
for d in decisions_3:
    story.append(Paragraph(d, decision_style))

story.append(PageBreak())

# ========== 会议议程 ==========
story.append(Paragraph("<b>⏰ 会议议程建议</b>", heading_style))

agenda_data = [
    ['时间', '环节', '内容'],
    ['09:00-09:15', '开场', '许总说明会议目标和规则'],
    ['09:15-10:45', '议题一', '新客户从哪里来？（90 分钟）'],
    ['10:45-11:00', '休息', '茶歇'],
    ['11:00-12:30', '议题二', '为什么留不住客户？（90 分钟）'],
    ['12:30-14:00', '午餐', '休息'],
    ['14:00-15:00', '议题三', '如何让团队更有狼性？（60 分钟，可选）'],
    ['15:00-15:30', '总结', '形成决议清单，拍照留存']
]

agenda_table = Table(agenda_data, colWidths=[3*cm, 3*cm, 9*cm])
agenda_table.setStyle(TableStyle([
    ('FONTNAME', (0, 0), (-1, -1), registered_font),
    ('FONTSIZE', (0, 0), (-1, -1), 13),
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2c3e50')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ('GRID', (0, 0), (-1, -1), 1, colors.grey),
    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f8f9fa')]),
    ('TOPPADDING', (0, 0), (-1, -1), 10),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
]))
story.append(agenda_table)

story.append(Spacer(1, 1*cm))

# ========== 会议输出要求 ==========
output_box = """<para fontName="{}" fontSize="16" leading="24">
<b style="color:#c41e3a; font-size:18">每个议题必须形成：</b><br/>
✅ 明确的决策（是/否/待定）<br/>
✅ 责任人（只能是一个人）<br/>
✅ 截止时间（具体到日期）<br/>
✅ 验收标准（如何算完成）<br/><br/>
<b style="color:#c41e3a; font-size:18">禁止事项：</b><br/>
❌ "再研究研究"<br/>
❌ "回头再说"<br/>
❌ "大家一起负责"<br/>
❌ "尽快完成"
</para>""".format(registered_font)
story.append(Paragraph(output_box, highlight_style))

story.append(PageBreak())

# ========== 战略顾问提醒 ==========
story.append(Paragraph("<b>💡 战略顾问的最后提醒</b>", heading_style))

reminder_text = """<para fontName="{}" fontSize="17" leading="26">
<b style="color:#c41e3a; font-size:20">三个不要：</b><br/>
1. 不要用"大环境不好"当借口<br/>
2. 不要用"大家都这样"当理由<br/>
3. 不要用"已经很好了"当终点<br/><br/>
<b style="color:#27ae60; font-size:20">三个要：</b><br/>
1. 要敢于承认问题<br/>
2. 要敢于打破常规<br/>
3. 要敢于对自己下狠手<br/><br/>
<b style="color:#c41e3a; font-size:20">记住：</b><br/>
Q2 是新客户拓展的<b style="color:#c41e3a">生死战</b>，不是<b style="color:#c41e30">遭遇战</b>。<br/>
赢了，全年 1000 万可期；输了，下半年可能断崖。
</para>""".format(registered_font)
story.append(Paragraph(reminder_text, highlight_style))

story.append(Spacer(1, 2*cm))

footer_text = """<para align="center" fontName="{}" fontSize="12" color="#7f8c8d">
会议材料版本：V2.0（战略顾问精简版） | 生成时间：2026年 4 月 2 日<br/>
核心理念：少即是多，深度胜于广度
</para>""".format(registered_font)
story.append(Paragraph(footer_text, normal_style))

# 构建 PDF
doc.build(story)
print("\n✅ PDF 文档已生成：战略会议_核心议题深度讨论.pdf")
print(f"  页面大小：A4 (210mm × 297mm)")
print(f"  中文字体：{registered_font}")
print(f"  特点：大字体（标题 28-36pt，正文 14-18pt）、颜色标注、专业排版")
