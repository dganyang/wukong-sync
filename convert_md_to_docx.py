#!/usr/bin/env python3
"""将 Markdown 文档转换为 Word 格式"""

import subprocess
import sys

# 安装 python-docx
try:
    from docx import Document
    from docx.shared import Pt, Inches, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml.ns import qn
except ImportError:
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'python-docx', '-q'])
    from docx import Document
    from docx.shared import Pt, Inches, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml.ns import qn

# 读取 MD 文件
md_file = '/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/2026-04-11_原子目标全景_明日作战版.md'
with open(md_file, 'r', encoding='utf-8') as f:
    content = f.read()

# 创建 Word 文档
doc = Document()

# 设置默认字体
style = doc.styles['Normal']
style.font.name = '微软雅黑'
style._element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')
style.font.size = Pt(11)

# 设置标题
title = doc.add_heading('乾润科技 - 2026年4月11日 原子目标全景', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
for run in title.runs:
    run.font.name = '微软雅黑'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')

# 添加副标题
subtitle = doc.add_paragraph('明日作战版')
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph('编制时间：2026-04-10 22:34')
doc.add_paragraph('编制人：哪吒')
doc.add_paragraph('核心理念：以终为始 → 原子拆解 → 注意力聚焦 → 复利闭环')

# 解析并添加内容
lines = content.split('\n')
in_table = False
table_data = []

for line in lines:
    line_stripped = line.strip()
    
    # 跳过空行和分隔线
    if not line_stripped or line_stripped == '---':
        continue
    
    # 处理标题
    if line_stripped.startswith('## '):
        if in_table and table_data:
            # 先处理表格
            try:
                table = doc.add_table(rows=len(table_data), cols=len(table_data[0]))
                table.style = 'Table Grid'
                for i, row_data in enumerate(table_data):
                    for j, cell_text in enumerate(row_data):
                        cell = table.rows[i].cells[j]
                        cell.text = cell_text.strip()
                        for paragraph in cell.paragraphs:
                            for run in paragraph.runs:
                                run.font.size = Pt(10)
                doc.add_paragraph()
            except:
                pass
            table_data = []
            in_table = False
        h = doc.add_heading(line_stripped.replace('## ', '').replace('🎯', '').replace('📊', '').replace('🔍', '').replace('🔴', '').replace('⚠️', '').replace('💡', '').replace('📝', '').replace('🚀', '').replace('🕐', '').replace('🔄', '').strip(), level=1)
        for run in h.runs:
            run.font.name = '微软雅黑'
            run._element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')
    elif line_stripped.startswith('### '):
        h = doc.add_heading(line_stripped.replace('### ', '').replace('北极星指标', '').replace('Q2季度目标', '').replace('今日完成事项', '').replace('今日未完成事项', '').replace('P0级原子事项', '').replace('P1级原子事项', '').replace('P2级原子事项', '').replace('红色严重阻塞点', '').replace('黄色中等阻塞点', '').replace('许洋明日时间分配', '').replace('团队协同时间分配', '').replace('明日事项对年度目标的影响', '').replace('本周事项对年度目标的影响', '').replace('风险1', '').replace('风险2', '').replace('风险3', '').replace('明日复利点', '').replace('本周复利点', '').replace('明日协同', '').strip(), level=2)
        for run in h.runs:
            run.font.name = '微软雅黑'
            run._element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')
    elif line_stripped.startswith('#### '):
        h = doc.add_heading(line_stripped.replace('#### ', '').strip(), level=3)
        for run in h.runs:
            run.font.name = '微软雅黑'
            run._element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')
    # 处理表格
    elif line_stripped.startswith('|'):
        in_table = True
        # 解析表格行
        cells = [c.strip() for c in line_stripped.split('|') if c.strip()]
        # 跳过表格分隔行
        if not all(c.replace('-', '').replace(':', '') == '' for c in cells):
            table_data.append(cells)
    else:
        # 如果之前在表格中，现在不是表格行了，输出表格
        if in_table and table_data and not line_stripped.startswith('|'):
            try:
                if len(table_data) > 1:
                    table = doc.add_table(rows=len(table_data), cols=len(table_data[0]))
                    table.style = 'Table Grid'
                    for i, row_data in enumerate(table_data):
                        for j, cell_text in enumerate(row_data):
                            if j < len(table.rows[i].cells):
                                cell = table.rows[i].cells[j]
                                # 清理 markdown 格式
                                clean_text = cell_text.replace('**', '').replace('*', '').replace('`', '').replace('🔴', '[严重]').replace('🟢', '[正常]').replace('🟡', '[注意]').replace('✅', '[完成]').replace('█', '|').replace('░', '.')
                                cell.text = clean_text
                                for paragraph in cell.paragraphs:
                                    for run in paragraph.runs:
                                        run.font.size = Pt(10)
                                        run.font.name = '微软雅黑'
                                        run._element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')
                    doc.add_paragraph()
            except:
                pass
            table_data = []
            in_table = False
        
        # 处理列表
        if line_stripped.startswith('- ') or line_stripped.startswith('* '):
            clean_text = line_stripped.replace('- ', '').replace('* ', '').replace('**', '').replace('*', '').replace('`', '')
            p = doc.add_paragraph(clean_text, style='List Bullet')
            for run in p.runs:
                run.font.name = '微软雅黑'
                run._element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')
        elif line_stripped and any(line_stripped.startswith(f'{i}. ') for i in range(1, 30)):
            clean_text = line_stripped.replace('**', '').replace('*', '').replace('`', '')
            p = doc.add_paragraph(clean_text, style='List Number')
            for run in p.runs:
                run.font.name = '微软雅黑'
                run._element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')
        # 普通文本
        elif line_stripped and not line_stripped.startswith('#'):
            clean_text = line_stripped.replace('**', '').replace('*', '').replace('`', '')
            p = doc.add_paragraph(clean_text)
            for run in p.runs:
                run.font.name = '微软雅黑'
                run._element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')

# 处理最后的表格
if in_table and table_data:
    try:
        if len(table_data) > 1:
            table = doc.add_table(rows=len(table_data), cols=len(table_data[0]))
            table.style = 'Table Grid'
            for i, row_data in enumerate(table_data):
                for j, cell_text in enumerate(row_data):
                    if j < len(table.rows[i].cells):
                        cell = table.rows[i].cells[j]
                        clean_text = cell_text.replace('**', '').replace('*', '').replace('`', '').replace('🔴', '[严重]').replace('🟢', '[正常]').replace('🟡', '[注意]').replace('✅', '[完成]').replace('█', '|').replace('░', '.')
                        cell.text = clean_text
                        for paragraph in cell.paragraphs:
                            for run in paragraph.runs:
                                run.font.size = Pt(10)
                                run.font.name = '微软雅黑'
                                run._element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')
    except:
        pass

# 保存
output_file = '/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/2026-04-11_原子目标全景_明日作战版.docx'
doc.save(output_file)
print(f'Word 文档已生成：{output_file}')