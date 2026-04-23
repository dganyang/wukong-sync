# -*- coding: utf-8 -*-
"""生成2026年4月9日明日工作计划"""

from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

def set_font(run, font_name='Microsoft YaHei', font_size=12, bold=False, color=None):
    """设置字体样式"""
    run.font.name = font_name
    run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)
    run.font.size = Pt(font_size)
    run.bold = bold
    if color:
        run.font.color.rgb = color

def add_heading(doc, text, level=1, font_size=16, color=RGBColor(0, 51, 102)):
    """添加标题"""
    p = doc.add_paragraph()
    run = p.add_run(text)
    set_font(run, font_size=font_size, bold=True, color=color)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    return p

def add_section_title(doc, text, color=RGBColor(255, 0, 0)):
    """添加章节标题（红色）"""
    p = doc.add_paragraph()
    run = p.add_run(f"【{text}】")
    set_font(run, font_size=14, bold=True, color=color)
    p.space_before = Pt(12)
    p.space_after = Pt(6)
    return p

def add_task(doc, title, details, coordinator=None, deadline=None, priority="normal"):
    """添加任务项"""
    # 任务标题
    p = doc.add_paragraph()
    if priority == "high":
        prefix = "🔴 "
        color = RGBColor(255, 0, 0)
    elif priority == "medium":
        prefix = "🟠 "
        color = RGBColor(255, 140, 0)
    else:
        prefix = "• "
        color = RGBColor(51, 51, 51)
    
    run = p.add_run(f"{prefix}{title}")
    set_font(run, font_size=12, bold=True, color=color)
    p.paragraph_format.left_indent = Inches(0.3)
    
    # 任务详情
    if details:
        for detail in details:
            p_detail = doc.add_paragraph()
            run_detail = p_detail.add_run(f"  {detail}")
            set_font(run_detail, font_size=11, color=RGBColor(102, 102, 102))
            p_detail.paragraph_format.left_indent = Inches(0.6)
    
    # 协同人员
    if coordinator:
        p_coord = doc.add_paragraph()
        run_coord = p_coord.add_run(f"  👥 协同人员：{coordinator}")
        set_font(run_coord, font_size=11, color=RGBColor(0, 102, 204), bold=True)
        p_coord.paragraph_format.left_indent = Inches(0.6)
    
    # 截止时间
    if deadline:
        p_deadline = doc.add_paragraph()
        run_deadline = p_deadline.add_run(f"  ⏰ 截止时间：{deadline}")
        set_font(run_deadline, font_size=11, color=RGBColor(204, 0, 0))
        p_deadline.paragraph_format.left_indent = Inches(0.6)
    
    doc.add_paragraph()  # 空行

def main():
    doc = Document()
    
    # 设置文档默认字体
    style = doc.styles['Normal']
    style.font.name = 'Microsoft YaHei'
    style._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft YaHei')
    style.font.size = Pt(11)
    
    # 标题
    title = doc.add_paragraph()
    title_run = title.add_run("乾润科技 - 2026年4月9日 明日工作计划")
    set_font(title_run, font_size=18, bold=True, color=RGBColor(0, 51, 102))
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.space_after = Pt(6)
    
    subtitle = doc.add_paragraph()
    subtitle_run = subtitle.add_run("编制时间：2026-04-08 22:45 | 编制人：哪吒")
    set_font(subtitle_run, font_size=10, color=RGBColor(128, 128, 128))
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle.space_after = Pt(12)
    
    # 分隔线
    doc.add_paragraph("_" * 60)
    
    # ==================== 郭鹏程部分 ====================
    add_section_title(doc, "郭鹏程（设计主管/报价评估）", RGBColor(255, 0, 0))
    
    add_task(
        doc,
        "钢模数据修改及模具厂技术对接",
        [
            "确认钢模数据精度，确保与原厂图纸一致",
            "与模具厂沟通明确交期和试模时间",
            "跟进模具厂对数据的评估反馈"
        ],
        coordinator="许洋",
        deadline="4月11日（本周六）",
        priority="high"
    )
    
    add_task(
        doc,
        "新项目3D图纸评审与DFM分析（如有）",
        [
            "检查邮箱/钉盘是否有新客户图纸",
            "进行3D模型分析（壁厚、拔模角、倒扣等）",
            "输出DFM报告或报价评估"
        ],
        deadline="收到图纸后24小时内",
        priority="medium"
    )
    
    add_task(
        doc,
        "自动报价系统V1.0开发推进",
        [
            "整理现有报价流程的关键节点",
            "准备报价规则文档（材料、工艺、后处理费用）"
        ],
        deadline="持续推进中",
        priority="normal"
    )
    
    # ==================== 林伟峰部分 ====================
    add_section_title(doc, "林伟峰（项目/客户跟进/复购）", RGBColor(255, 140, 0))
    
    add_task(
        doc,
        "腾龙智冷-方成：皮纹样件寄送跟进",
        [
            "确认样品是否已寄出",
            "发送快递单号给客户",
            "跟进客户签收情况"
        ],
        deadline="4月9日（今日必做）",
        priority="high"
    )
    
    add_task(
        doc,
        "第3版菱形造型高度图纸完成并打印",
        [
            "完成图纸修改",
            "打印图纸并确认外观修改方案"
        ],
        deadline="4月9日",
        priority="high"
    )
    
    add_task(
        doc,
        "面具治具制作",
        [
            "完成一款面具治具",
            "剩余一款继续推进"
        ],
        deadline="本周内完工",
        priority="medium"
    )
    
    add_task(
        doc,
        "宝马Mini车灯贴片并安排发货",
        [
            "完成车灯贴片工作",
            "联系快递安排发货"
        ],
        deadline="4月9日",
        priority="medium"
    )
    
    add_task(
        doc,
        "911门板喇叭方案确认",
        [
            "与客户确认最终方案"
        ],
        deadline="4月9日",
        priority="medium"
    )
    
    add_task(
        doc,
        "911仪表外观工作推进",
        [
            "继续推进外观设计和修改"
        ],
        deadline="本周内完成",
        priority="normal"
    )
    
    add_task(
        doc,
        "4款车灯第一版数据客户验证",
        [
            "与客户沟通验证数据可行性"
        ],
        deadline="本周内",
        priority="normal"
    )
    
    add_task(
        doc,
        "CLS老款门饰板外观确认",
        [
            "与客户确认最终外观方案"
        ],
        deadline="本周内",
        priority="normal"
    )
    
    add_task(
        doc,
        "来客麦汽（广州迅腾）客户跟进",
        [
            "保存联系人电话：18666454360",
            "备注客户信息到客户表",
            "制定后续跟进计划"
        ],
        deadline="持续推进",
        priority="normal"
    )
    
    # ==================== 丁亚婷部分 ====================
    add_section_title(doc, "丁亚婷（外协/报价）", RGBColor(0, 102, 204))
    
    add_task(
        doc,
        "AI电话系统开通资料准备",
        [
            "收集营业执照扫描件",
            "收集法人身份证扫描件",
            "准备话术模板"
        ],
        coordinator="许洋",
        deadline="4月9日（紧急）",
        priority="high"
    )
    
    add_task(
        doc,
        "外协供应商对接",
        [
            "跟进在制外协订单进度",
            "确认今日到货计划",
            "处理外协质量问题反馈"
        ],
        deadline="每日例行",
        priority="medium"
    )
    
    add_task(
        doc,
        "报价支持工作",
        [
            "响应业务部报价需求",
            "更新报价单模板",
            "维护供应商价格表"
        ],
        deadline="每日例行",
        priority="normal"
    )
    
    # ==================== 许洋部分 ====================
    add_section_title(doc, "许洋（CEO/大客户/Clawbot）", RGBColor(128, 0, 128))
    
    add_task(
        doc,
        "AI电话系统资料审核与提交",
        [
            "审核丁亚婷准备的资料",
            "发送至合作方微信群",
            "跟进系统开通进度"
        ],
        coordinator="丁亚婷、玲姐",
        deadline="4月9日",
        priority="high"
    )
    
    add_task(
        doc,
        "钢模数据对接确认",
        [
            "与郭鹏程确认数据准确性",
            "与模具厂沟通交期和试模时间"
        ],
        coordinator="郭鹏程",
        deadline="4月11日前",
        priority="high"
    )
    
    add_task(
        doc,
        "成都盈卡宋总项目商务攻坚",
        [
            "跟进样品物流状态",
            "与技术团队确认收到样品后的评估计划",
            "根据朋友圈动态制定私信沟通策略"
        ],
        coordinator="丁亚婷（商务方案）",
        deadline="持续推进",
        priority="medium"
    )
    
    add_task(
        doc,
        "日本陈小姐来访准备",
        [
            "确认来访具体时间（4月底或5月初）",
            "准备接待方案和产品展示"
        ],
        deadline="提前一周准备",
        priority="normal"
    )
    
    # ==================== 协同事项汇总 ====================
    doc.add_paragraph("_" * 60)
    add_section_title(doc, "📌 关键协同事项汇总", RGBColor(255, 0, 0))
    
    collab_p = doc.add_paragraph()
    collab_run = collab_p.add_run(
        "以下事项需要多人配合完成，请相关负责人主动沟通对齐："
    )
    set_font(collab_run, font_size=12, bold=True, color=RGBColor(255, 0, 0))
    collab_p.space_before = Pt(12)
    
    collab_items = [
        ("钢模数据对接", "郭鹏程 + 许洋", "4月11日前完成数据确认和模具厂沟通"),
        ("AI电话系统开通", "许洋 + 丁亚婷 + 玲姐", "4月9日完成资料准备并提交"),
        ("成都盈卡项目", "许洋（样品跟进）+ 丁亚婷（商务方案）", "收到样品后启动技术评估和商务谈判"),
    ]
    
    for item_name, people, note in collab_items:
        p = doc.add_paragraph()
        run_name = p.add_run(f"• {item_name}：")
        set_font(run_name, font_size=11, bold=True, color=RGBColor(0, 51, 102))
        run_people = p.add_run(f"{people}")
        set_font(run_people, font_size=11, bold=True, color=RGBColor(255, 0, 0))
        run_note = p.add_run(f" — {note}")
        set_font(run_note, font_size=11, color=RGBColor(102, 102, 102))
        p.paragraph_format.left_indent = Inches(0.5)
    
    # ==================== 注意事项 ====================
    doc.add_paragraph("_" * 60)
    add_section_title(doc, "⚠️ 明日注意事项", RGBColor(255, 140, 0))
    
    notes = [
        "郭鹏程的钢模数据任务是本周最紧急事项，务必在4月11日前完成",
        "林伟峰的腾龙智冷样品寄送需在今日确认发出，避免延误客户进度",
        "AI电话系统资料准备是本周核心目标，许洋、丁亚婷需紧密配合",
        "所有任务完成后请在钉钉待办中标记完成，方便晚间复盘汇总",
    ]
    
    for note in notes:
        p = doc.add_paragraph()
        run = p.add_run(f"• {note}")
        set_font(run, font_size=11, color=RGBColor(102, 102, 102))
        p.paragraph_format.left_indent = Inches(0.3)
    
    # 页脚
    doc.add_paragraph("\n" + "=" * 60)
    footer = doc.add_paragraph()
    footer_run = footer.add_run(
        "说明：本计划由AI助手自动生成，请各负责人确认后执行。\n"
        "如有疑问或需调整，请及时与许洋沟通。"
    )
    set_font(footer_run, font_size=9, color=RGBColor(128, 128, 128))
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # 保存文档
    output_path = "/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/2026-04-09_全公司工作计划.docx"
    doc.save(output_path)
    print(f"✅ 明日工作计划已生成：{output_path}")

if __name__ == "__main__":
    main()
