#!/usr/bin/env python3
"""
生成WPS文档 (.docx)
将预览文字内容转换为Word文档格式
"""

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE

def create_wps_document():
    # 创建文档
    doc = Document()
    
    # 设置默认字体
    style = doc.styles['Normal']
    style.font.name = '微软雅黑'
    style.font.size = Pt(11)
    
    # 标题
    title = doc.add_heading('📋 待录入任务预览', level=1)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # 分隔线
    doc.add_paragraph('_' * 50)
    
    # 任务1
    doc.add_heading('任务1：客户档案', level=2)
    
    table1 = doc.add_table(rows=8, cols=2)
    table1.style = 'Light Grid Accent 1'
    
    data1 = [
        ('目标名称', '腾龙智冷-方成客户跟进'),
        ('目标类型', '客户开发'),
        ('优先级', '高'),
        ('状态', '进行中'),
        ('开始日期', '2026-04-07'),
        ('结束日期', '2026-06-30'),
        ('备注', '联系人：方成 13418501704 fangcheng@cztl.cn\n公司：广东腾龙智冷科技有限公司\n职位：副总经理/研发部长\n地址：肇庆市高新技术开发区科技大街2号\n当前阶段：皮纹样件寄样'),
    ]
    
    for i, (key, value) in enumerate(data1):
        table1.rows[i].cells[0].text = key
        table1.rows[i].cells[1].text = value
        table1.rows[i].cells[0].paragraphs[0].runs[0].font.bold = True
    
    doc.add_paragraph()
    
    # 任务2
    doc.add_heading('任务2：寄样品待办', level=2)
    
    table2 = doc.add_table(rows=7, cols=2)
    table2.style = 'Light Grid Accent 1'
    
    data2 = [
        ('今日目标', '腾龙智冷-方成：皮纹样件寄样品'),
        ('日期', '2026-04-07'),
        ('完成状态', '待办'),
        ('优先级', '高'),
        ('任务类型', '客户跟进'),
        ('备注', '客户：广东腾龙智冷科技有限公司 方成 13418501704 fangcheng@cztl.cn\n地址：肇庆市高新技术开发区科技大街2号'),
    ]
    
    for i, (key, value) in enumerate(data2):
        table2.rows[i].cells[0].text = key
        table2.rows[i].cells[1].text = value
        table2.rows[i].cells[0].paragraphs[0].runs[0].font.bold = True
    
    doc.add_paragraph()
    
    # 任务3
    doc.add_heading('任务3：AI客户电话系统对接项目', level=2)
    
    table3 = doc.add_table(rows=7, cols=2)
    table3.style = 'Light Grid Accent 1'
    
    data3 = [
        ('目标名称', 'AI客户电话系统对接'),
        ('目标类型', '内部研发'),
        ('优先级', '高'),
        ('状态', '进行中'),
        ('开始日期', '2026-04-07'),
        ('结束日期', '2026-04-13（本周）'),
        ('备注', '参与人：许洋、玲姐\n目标：完成找客户目标\n本周完成'),
    ]
    
    for i, (key, value) in enumerate(data3):
        table3.rows[i].cells[0].text = key
        table3.rows[i].cells[1].text = value
        table3.rows[i].cells[0].paragraphs[0].runs[0].font.bold = True
    
    doc.add_paragraph()
    
    # 任务4
    doc.add_heading('任务4：AI客户电话系统对接待办', level=2)
    
    table4 = doc.add_table(rows=8, cols=2)
    table4.style = 'Light Grid Accent 1'
    
    data4 = [
        ('今日目标', 'AI客户电话系统对接-完成找客户目标'),
        ('日期', '2026-04-07'),
        ('完成状态', '进行中'),
        ('优先级', '高'),
        ('任务类型', '内部研发'),
        ('预计耗时', '8小时'),
        ('备注', '参与人：许洋、玲姐\n关联项目：AI客户电话系统对接\n本周完成'),
    ]
    
    for i, (key, value) in enumerate(data4):
        table4.rows[i].cells[0].text = key
        table4.rows[i].cells[1].text = value
        table4.rows[i].cells[0].paragraphs[0].runs[0].font.bold = True
    
    # 分隔线
    doc.add_paragraph()
    doc.add_paragraph('_' * 50)
    
    # 修改方式说明
    doc.add_heading('✅ 修改方式', level=2)
    
    doc.add_paragraph('方式1：直接回复我修改内容，例如：', style='List Number')
    p = doc.add_paragraph()
    p.add_run('  • "任务1结束日期改成2026-05-15"').font.color.rgb = RGBColor(0, 112, 192)
    p = doc.add_paragraph()
    p.add_run('  • "任务4预计耗时改成16小时"').font.color.rgb = RGBColor(0, 112, 192)
    p = doc.add_paragraph()
    p.add_run('  • "删除任务3"').font.color.rgb = RGBColor(0, 112, 192)
    
    doc.add_paragraph('方式2：截图圈出要改的地方发给我', style='List Number')
    doc.add_paragraph('方式3：直接回复「好的」确认全部录入', style='List Number')
    
    # 提示
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run('💡 提示：此文档可在WPS Office中打开编辑，修改后保存发给我即可。').font.color.rgb = RGBColor(255, 0, 0)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # 保存文档
    output_path = '/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/待录入任务预览.docx'
    doc.save(output_path)
    print(f'文档已保存至: {output_path}')
    return output_path

if __name__ == '__main__':
    create_wps_document()
