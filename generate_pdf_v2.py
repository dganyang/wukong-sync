#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
将战略会议材料 Markdown 文档转换为 PDF（优化版 - 支持中文）
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor, black, darkblue, darkred
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os

def find_chinese_font():
    """查找可用的中文字体"""
    # macOS 常见中文字体路径
    font_candidates = [
        "/System/Library/Fonts/PingFang.ttc",
        "/Library/Fonts/PingFang.ttc",
        "/System/Library/Fonts/STHeiti Light.ttc",
        "/System/Library/Fonts/Supplemental/Songti.ttc",
        "/Library/Fonts/AppleLiSung.ttf",
    ]
    
    for font_path in font_candidates:
        if os.path.exists(font_path):
            return font_path
    
    return None

def create_pdf(input_md, output_pdf):
    """创建 PDF 文档"""
    
    # 尝试注册中文字体
    font_path = find_chinese_font()
    use_chinese_font = False
    
    if font_path:
        try:
            pdfmetrics.registerFont(TTFont('ChineseFont', font_path))
            print(f"成功注册字体：{font_path}")
            use_chinese_font = True
        except Exception as e:
            print(f"字体注册失败：{e}")
    
    # 读取 Markdown 文件
    with open(input_md, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 创建 PDF 文档
    doc = SimpleDocTemplate(
        output_pdf,
        pagesize=A4,
        rightMargin=2*cm,
        leftMargin=2*cm,
        topMargin=2.5*cm,
        bottomMargin=2*cm
    )
    
    elements = []
    styles = getSampleStyleSheet()
    
    # 定义样式
    font_name = 'ChineseFont' if use_chinese_font else 'Helvetica'
    bold_font = 'ChineseFont' if use_chinese_font else 'Helvetica-Bold'
    
    title_style = ParagraphStyle(
        'Title',
        parent=styles['Heading1'],
        fontSize=22,
        textColor=darkblue,
        spaceAfter=1*cm,
        alignment=TA_CENTER,
        fontName=bold_font,
        leading=30
    )
    
    h1_style = ParagraphStyle(
        'H1',
        parent=styles['Heading1'],
        fontSize=16,
        textColor=darkblue,
        spaceAfter=0.5*cm,
        spaceBefore=0.8*cm,
        fontName=bold_font
    )
    
    h2_style = ParagraphStyle(
        'H2',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=darkred,
        spaceAfter=0.4*cm,
        spaceBefore=0.6*cm,
        fontName=bold_font
    )
    
    normal_style = ParagraphStyle(
        'Normal',
        parent=styles['Normal'],
        fontSize=11,
        leading=18,
        fontName=font_name,
        spaceAfter=0.3*cm
    )
    
    # 处理内容
    lines = content.split('\n')
    
    for line in lines:
        line = line.strip()
        
        # 跳过空行和标记
        if not line or line.startswith('[') or line.startswith('```'):
            continue
        
        # 标题
        if line.startswith('# '):
            text = line[2:].replace('#', '').strip()
            elements.append(Paragraph(text, title_style))
            elements.append(Spacer(1, 0.5*cm))
        
        elif line.startswith('## '):
            text = line[3:].strip()
            elements.append(Paragraph(text, h1_style))
            elements.append(Spacer(1, 0.3*cm))
        
        elif line.startswith('### '):
            text = line[4:].strip()
            elements.append(Paragraph(text, h2_style))
            elements.append(Spacer(1, 0.2*cm))
        
        elif line.startswith('#### '):
            text = line[5:].strip()
            elements.append(Paragraph(f"• {text}", normal_style))
        
        # 列表项
        elif line.startswith('- ') or line.startswith('* '):
            text = line[2:].strip()
            # 清理 emoji
            import re
            text = re.sub(r'[🔴🟡🟢✅❌💡📊🎯📈]', '', text).strip()
            elements.append(Paragraph(f"  • {text}", normal_style))
        
        # 普通段落
        elif line and len(line) > 2:
            import re
            clean_line = re.sub(r'[🔴🟡🟢✅❌💡📊🎯📈]', '', line).strip()
            # 避免重复添加
            if clean_line and not clean_line.startswith('|'):
                elements.append(Paragraph(clean_line, normal_style))
        
        # 表格简化处理
        elif '|' in line:
            cells = [c.strip() for c in line.split('|') if c.strip()]
            if len(cells) >= 2 and not all(c.startswith('-') for c in cells):
                # 简单的表格数据
                table_data = [cells]
                table = Table(table_data, colWidths=[5*cm, 5*cm, 5*cm])
                table.setStyle(TableStyle([
                    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                    ('FONTNAME', (0, 0), (-1, -1), font_name),
                    ('FONTSIZE', (0, 0), (-1, -1), 10),
                    ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
                    ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#CCCCCC')),
                ]))
                elements.append(table)
                elements.append(Spacer(1, 0.2*cm))
    
    # 构建 PDF
    doc.build(elements)
    print(f"\n✓ PDF 文档已生成：{output_pdf}")
    print(f"  页面大小：A4 (210mm × 297mm)")
    print(f"  中文字体：{'已启用' if use_chinese_font else '未启用（使用默认字体）'}")

if __name__ == '__main__':
    input_file = '战略会议材料_Q1 复盘与 Q2 计划.md'
    output_file = '战略会议材料_Q1 复盘与 Q2 计划.pdf'
    
    if not os.path.exists(input_file):
        print(f"错误：找不到文件 {input_file}")
        exit(1)
    
    create_pdf(input_file, output_file)
