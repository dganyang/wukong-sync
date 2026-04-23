#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成林伟峰本周工作计划Word文档"""

from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

def create_weekly_plan():
    """创建林伟峰本周工作计划文档"""
    
    # 创建文档
    doc = Document()
    
    # 设置中文字体
    style = doc.styles['Normal']
    style.font.name = '微软雅黑'
    style.element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')
    style.font.size = Pt(11)
    
    # 标题
    title = doc.add_heading('林伟峰 - 本周工作计划（2026年4月8日-4月14日）', level=1)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # 基本信息
    info_para = doc.add_paragraph()
    info_para.add_run('📅 周期：2026-04-08 至 2026-04-14\n').font.size = Pt(10)
    info_para.add_run('👤 负责人：林伟峰（项目/客户跟进/复购）').font.size = Pt(10)
    
    doc.add_paragraph('-' * 80)
    
    # 紧急重要部分
    section1 = doc.add_heading('🔴 紧急重要（本周必完成）', level=2)
    for run in section1.runs:
        run.font.color.rgb = RGBColor(255, 0, 0)
    
    # 任务1
    task1 = doc.add_heading('1. 菱形造型图纸输出与确认', level=3)
    p = doc.add_paragraph()
    p.add_run('截止时间：').bold = True
    p.add_run('2026-04-08（今日）\n')
    p.add_run('优先级：').bold = True
    p.add_run('高\n')
    p.add_run('任务内容：\n')
    p.add_run('□ 输出3版菱形造型高度图纸\n')
    p.add_run('□ 打印图纸进行外观确认\n')
    p.add_run('□ 根据反馈修改外观')
    
    # 任务2
    task2 = doc.add_heading('2. 面具治具完工', level=3)
    p = doc.add_paragraph()
    p.add_run('截止时间：').bold = True
    p.add_run('2026-04-14（本周内）\n')
    p.add_run('优先级：').bold = True
    p.add_run('高\n')
    p.add_run('任务内容：\n')
    p.add_run('□ 4月8日完工一款面具治具\n')
    p.add_run('□ 剩余一款在本周内完工\n')
    p.add_run('□ 验收治具质量')
    
    # 任务3
    task3 = doc.add_heading('3. 宝马Mini车灯贴片发货', level=3)
    p = doc.add_paragraph()
    p.add_run('截止时间：').bold = True
    p.add_run('2026-04-14（本周内）\n')
    p.add_run('优先级：').bold = True
    p.add_run('高\n')
    p.add_run('任务内容：\n')
    p.add_run('□ 完成宝马Mini车灯贴片工作\n')
    p.add_run('□ 检查贴片质量\n')
    p.add_run('□ 安排发货并跟踪物流')
    
    doc.add_paragraph('-' * 80)
    
    # 高优先级部分
    section2 = doc.add_heading('🟠 高优先级（本周推进）', level=2)
    for run in section2.runs:
        run.font.color.rgb = RGBColor(255, 165, 0)
    
    # 任务4
    task4 = doc.add_heading('4. 911门板喇叭方案确认', level=3)
    p = doc.add_paragraph()
    p.add_run('截止时间：').bold = True
    p.add_run('2026-04-14（本周内）\n')
    p.add_run('优先级：').bold = True
    p.add_run('中高\n')
    p.add_run('任务内容：\n')
    p.add_run('□ 与技术团队讨论喇叭方案\n')
    p.add_run('□ 确认最终技术方案\n')
    p.add_run('□ 记录方案细节到项目文档')
    
    # 任务5
    task5 = doc.add_heading('5. 911仪表外观完工', level=3)
    p = doc.add_paragraph()
    p.add_run('截止时间：').bold = True
    p.add_run('2026-04-14（本周内）\n')
    p.add_run('优先级：').bold = True
    p.add_run('中高\n')
    p.add_run('任务内容：\n')
    p.add_run('□ 跟进911仪表外观制作进度\n')
    p.add_run('□ 确保本周内完工\n')
    p.add_run('□ 验收外观质量')
    
    # 任务6
    task6 = doc.add_heading('6. 车灯数据验证（4款）', level=3)
    p = doc.add_paragraph()
    p.add_run('截止时间：').bold = True
    p.add_run('2026-04-14（本周内）\n')
    p.add_run('优先级：').bold = True
    p.add_run('中高\n')
    p.add_run('任务内容：\n')
    p.add_run('□ 与客户沟通验证4款车灯的第一版数据\n')
    p.add_run('□ 收集客户反馈意见\n')
    p.add_run('□ 整理验证结果并更新设计')
    
    # 任务7
    task7 = doc.add_heading('7. CLS老款门饰板外观确认', level=3)
    p = doc.add_paragraph()
    p.add_run('截止时间：').bold = True
    p.add_run('2026-04-14（本周内）\n')
    p.add_run('优先级：').bold = True
    p.add_run('中高\n')
    p.add_run('任务内容：\n')
    p.add_run('□ 与客户确认CLS老款门饰板外观\n')
    p.add_run('□ 记录客户确认意见\n')
    p.add_run('□ 如有修改，及时反馈给设计团队')
    
    doc.add_paragraph('-' * 80)
    
    # 持续跟进事项
    section3 = doc.add_heading('🟡 持续跟进事项', level=2)
    for run in section3.runs:
        run.font.color.rgb = RGBColor(255, 255, 0)
    
    # 任务8
    task8 = doc.add_heading('8. 腾龙智冷-方成：皮纹样件寄样品', level=3)
    p = doc.add_paragraph()
    p.add_run('关联项目：').bold = True
    p.add_run('广东腾龙智冷科技有限公司\n')
    p.add_run('客户信息：\n')
    p.add_run('联系人：方成（副总经理/研发部长）\n')
    p.add_run('手机：13418501704\n')
    p.add_run('邮箱：fangcheng@cztl.cn\n')
    p.add_run('地址：肇庆市高新技术开发区科技大街2号\n')
    p.add_run('任务内容：\n')
    p.add_run('□ 确认皮纹样件库存/生产状态\n')
    p.add_run('□ 准备样品包装和寄送\n')
    p.add_run('□ 联系快递发货\n')
    p.add_run('□ 发送快递单号给客户')
    
    # 任务9
    task9 = doc.add_heading('9. AI客户电话系统对接', level=3)
    p = doc.add_paragraph()
    p.add_run('关联项目：').bold = True
    p.add_run('AI找客户\n')
    p.add_run('参与人员：许洋、玲姐\n')
    p.add_run('截止时间：2026-04-30\n')
    p.add_run('本周目标：本周完成找客户目标\n')
    p.add_run('任务内容：\n')
    p.add_run('□ 在供应商群内提交关键词及企业优势产品资料\n')
    p.add_run('□ 跟进AI电话系统资料准备进度\n')
    p.add_run('□ 发送AI电话系统资料至合作方微信群')
    
    doc.add_paragraph('-' * 80)
    
    # 本周完成确认
    section4 = doc.add_heading('✅ 本周完成确认', level=2)
    for run in section4.runs:
        run.font.color.rgb = RGBColor(0, 128, 0)
    
    p = doc.add_paragraph()
    p.add_run('请在每项任务完成后勾选：\n\n')
    p.add_run('□ 菱形造型图纸已输出并确认\n')
    p.add_run('□ 面具治具两款均已完工\n')
    p.add_run('□ 宝马Mini车灯贴片已发货\n')
    p.add_run('□ 911门板喇叭方案已确认\n')
    p.add_run('□ 911仪表外观已完工\n')
    p.add_run('□ 4款车灯数据已与客户验证\n')
    p.add_run('□ CLS老款门饰板外观已确认\n')
    p.add_run('□ 腾龙智冷样品已寄出\n')
    p.add_run('□ AI电话系统资料已提交')
    
    doc.add_paragraph('\n' + '-' * 80)
    
    # 底部说明
    footer = doc.add_paragraph()
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer.add_run('周末复盘：请在本周日下班前勾选完成项，方便汇总周报').font.size = Pt(10)
    footer.add_run('\n').font.size = Pt(10)
    footer.add_run('生成时间：2026-04-08').font.size = Pt(9)
    
    # 保存文档
    output_path = '/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/2026-04-08_林伟峰本周计划.docx'
    doc.save(output_path)
    print(f'文档已生成：{output_path}')

if __name__ == '__main__':
    create_weekly_plan()
