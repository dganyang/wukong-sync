#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
将战略会议材料 Markdown 文档转换为 PDF
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm, inch
from reportlab.lib.colors import HexColor, black, darkblue, darkred
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import markdown2
import re

def register_chinese_fonts():
    """注册中文字体"""
    # 使用系统自带的中文字体
    font_paths = [
        "/System/Library/Fonts/PingFang.ttc",
        "/System/Library/Fonts/STHeiti Light.ttc",
        "/System/Library/Fonts/Supplemental/PingFang.ttc",
    ]
    
    try:
        # 尝试注册苹方字体
        pdfmetrics.registerFont(TTFont('PingFang', '/System/Library/Fonts/Supplemental/PingFang.ttc'))
        pdfmetrics.registerFont(TTFont('PingFang-Bold', '/System/Library/Fonts/Supplemental/PingFang.ttc'))
        return True
    except Exception as e:
        print(f"字体注册失败：{e}")
        return False

def parse_markdown_to_elements(content):
    """解析 Markdown 内容为结构化元素"""
    elements = []
    styles = getSampleStyleSheet()
    
    # 定义自定义样式
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=darkblue,
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='PingFang-Bold' if 'PingFang-Bold' in pdfmetrics.getRegisteredFontNames() else 'Helvetica-Bold'
    )
    
    heading1_style = ParagraphStyle(
        'CustomH1',
        parent=styles['Heading1'],
        fontSize=18,
        textColor=darkblue,
        spaceAfter=20,
        spaceBefore=30,
        fontName='PingFang-Bold' if 'PingFang-Bold' in pdfmetrics.getRegisteredFontNames() else 'Helvetica-Bold'
    )
    
    heading2_style = ParagraphStyle(
        'CustomH2',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=darkred,
        spaceAfter=15,
        spaceBefore=20,
        fontName='PingFang-Bold' if 'PingFang-Bold' in pdfmetrics.getRegisteredFontNames() else 'Helvetica-Bold'
    )
    
    normal_style = ParagraphStyle(
        'CustomNormal',
        parent=styles['Normal'],
        fontSize=11,
        leading=16,
        fontName='PingFang' if 'PingFang' in pdfmetrics.getRegisteredFontNames() else 'Helvetica'
    )
    
    # 按行处理内容
    lines = content.split('\n')
    i = 0
    
    while i < len(lines):
        line = lines[i].strip()
        
        # 标题处理
        if line.startswith('# '):
            title_text = line[2:].strip()
            elements.append(Paragraph(title_text, title_style))
            elements.append(Spacer(1, 0.3*cm))
        
        elif line.startswith('## '):
            h2_text = line[3:].strip()
            elements.append(Paragraph(h2_text, heading1_style))
            elements.append(Spacer(1, 0.2*cm))
        
        elif line.startswith('### '):
            h3_text = line[4:].strip()
            elements.append(Paragraph(h3_text, heading2_style))
            elements.append(Spacer(1, 0.15*cm))
        
        elif line.startswith('#### '):
            h4_text = line[5:].strip()
            elements.append(Paragraph(h4_text, heading2_style))
            elements.append(Spacer(1, 0.1*cm))
        
        # 列表项处理
        elif line.startswith('- ') or line.startswith('* '):
            list_text = line[2:].strip()
            # 移除 emoji
            list_text = re.sub(r'[🔴🟡🟢✅❌💡📊🎯]', '', list_text)
            elements.append(Paragraph(f"• {list_text}", normal_style))
        
        # 表格处理（简化版）
        elif '|' in line and line.count('|') >= 2:
            # 检测到表格，收集所有表格行
            table_data = []
            while i < len(lines) and '|' in lines[i]:
                row_line = lines[i].strip()
                if not row_line.startswith('|---'):
                    cells = [cell.strip() for cell in row_line.split('|')]
                    cells = [c for c in cells if c]  # 移除空单元格
                    if cells:
                        table_data.append(cells)
                i += 1
            
            if table_data:
                # 创建表格
                table = Table(table_data, colWidths=[4*cm, 6*cm, 6*cm])
                table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), darkblue),
                    ('TEXTCOLOR', (0, 0), (-1, 0), black),
                    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, -1), 10),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                    ('GRID', (0, 0), (-1, -1), 1, black),
                    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [HexColor('#FFFFFF'), HexColor('#F5F5F5')]),
                ]))
                elements.append(table)
                elements.append(Spacer(1, 0.3*cm))
            continue
        
        # 普通段落处理
        elif line and not line.startswith('>') and not line.startswith('```'):
            # 移除 emoji
            clean_line = re.sub(r'[🔴🟡🟢✅❌💡📊🎯]', '', line)
            elements.append(Paragraph(clean_line, normal_style))
        
        # 分隔符
        elif line.startswith('---'):
            elements.append(Spacer(1, 0.5*cm))
        
        i += 1
    
    return elements

def create_pdf(input_md, output_pdf):
    """创建 PDF 文档"""
    # 读取 Markdown 文件
    with open(input_md, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 创建 PDF 文档
    doc = SimpleDocTemplate(
        output_pdf,
        pagesize=A4,
        rightMargin=2*cm,
        leftMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )
    
    # 解析内容
    elements = parse_markdown_to_elements(content)
    
    # 构建 PDF
    doc.build(elements)
    print(f"PDF 已生成：{output_pdf}")

if __name__ == '__main__':
    input_file = '战略会议材料_Q1 复盘与 Q2 计划.md'
    output_file = '战略会议材料_Q1 复盘与 Q2 计划.pdf'
    
    # 注册字体
    register_chinese_fonts()
    
    # 生成 PDF
    create_pdf(input_file, output_file)
