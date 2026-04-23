from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

# 创建文档
doc = Document()

# 标题
title = doc.add_heading('乾润科技 - 2026年4月9日 全公司工作计划', level=1)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

# 基本信息
doc.add_paragraph('日期：2026年4月9日（周四）')
doc.add_paragraph('编制：哪吒')
doc.add_paragraph('状态：待确认')
doc.add_paragraph()

# 分隔线
doc.add_paragraph('-' * 50)
doc.add_paragraph()

# 一、今日核心目标
doc.add_heading('一、今日核心目标', level=2)
core_goals = [
    'AI获客系统：完成资料准备并推进系统开通',
    '客户跟进：腾龙智冷样品寄送反馈、新客资料整理',
    '项目推进：钢模数据对接确认、账号内容清理'
]
for goal in core_goals:
    p = doc.add_paragraph(goal, style='List Bullet')

doc.add_paragraph()
doc.add_paragraph('-' * 50)
doc.add_paragraph()

# 二、按人分工计划
doc.add_heading('二、按人分工计划', level=2)
doc.add_paragraph()

# 郭鹏程
doc.add_heading('【郭鹏程】', level=3)
guo_tasks = [
    {
        'title': '1. 钢模数据修改及模具厂技术对接',
        'details': [
            '截止时间：4月11日',
            '关联项目：宾利飞驰13后款升级项目',
            '今日行动：',
            '  a) 确认钢模数据精度与原厂图纸一致性',
            '  b) 与模具厂沟通明确交期和试模时间',
            '备注：数据已发给模具厂评估初步成本，非最终数据'
        ]
    },
    {
        'title': '2. 新客户图纸处理',
        'details': [
            '今日行动：',
            '  a) 检查邮箱/钉盘是否有新客户图纸',
            '  b) 如有新图纸，进行3D模型分析（壁厚、拔模角、倒扣等）',
            '  c) 输出DFM报告或报价评估'
        ]
    },
    {
        'title': '3. 自动报价系统V1.0开发',
        'details': [
            '今日行动：',
            '  a) 整理现有报价流程的关键节点',
            '  b) 准备报价规则文档（材料、工艺、后处理费用）'
        ]
    }
]

for task in guo_tasks:
    p = doc.add_paragraph(task['title'])
    p.runs[0].bold = True
    for detail in task['details']:
        doc.add_paragraph(detail)
    doc.add_paragraph()

# 林伟峰
doc.add_heading('【林伟峰】', level=3)
lin_tasks = [
    {
        'title': '1. 腾龙智冷-方成：皮纹样件寄样品',
        'details': [
            '截止时间：今日',
            '客户信息：广东腾龙智冷科技有限公司，方成 13418501704',
            '今日行动：',
            '  a) 确认皮纹样件库存/生产状态',
            '  b) 准备样品包装和寄送',
            '  c) 联系快递发货',
            '  d) 发送快递单号给客户'
        ]
    },
    {
        'title': '2. 客户跟进：来客麦汽（广州迅腾）',
        'details': [
            '今日行动：',
            '  a) 保存联系人电话：18666454360',
            '  b) 备注客户信息到客户表',
            '  c) 制定后续跟进计划'
        ]
    },
    {
        'title': '3. AI客户电话系统对接',
        'details': [
            '今日行动：',
            '  a) 在供应商群内提交关键词及企业优势产品资料',
            '  b) 跟进AI电话系统资料准备进度'
        ]
    },
    {
        'title': '4. 发送AI电话系统资料至合作方微信群',
        'details': [
            '今日行动：',
            '  a) 确认资料准备完毕',
            '  b) 发送至指定微信群'
        ]
    }
]

for task in lin_tasks:
    p = doc.add_paragraph(task['title'])
    p.runs[0].bold = True
    for detail in task['details']:
        doc.add_paragraph(detail)
    doc.add_paragraph()

# 丁亚婷
doc.add_heading('【丁亚婷】', level=3)
ding_tasks = [
    {
        'title': '1. 外协订单跟进',
        'details': [
            '今日行动：',
            '  a) 跟进在制外协订单进度，确认到货计划',
            '  b) 处理外协质量问题反馈'
        ]
    },
    {
        'title': '2. AI客户电话系统对接',
        'details': [
            '今日行动：',
            '  a) 协助准备系统开通所需资料',
            '  b) 配合供应商沟通相关需求',
            '  c) 收集并整理AI电话系统开通所需资料：',
            '     - 营业执照扫描件',
            '     - 法人身份证扫描件',
            '     - 话术模板',
            '  d) 提交资料给供应商'
        ]
    },
    {
        'title': '3. 报价支持',
        'details': [
            '今日行动：',
            '  a) 响应业务部的报价需求',
            '  b) 更新报价单模板',
            '  c) 维护供应商价格表'
        ]
    }
]

for task in ding_tasks:
    p = doc.add_paragraph(task['title'])
    p.runs[0].bold = True
    for detail in task['details']:
        doc.add_paragraph(detail)
    doc.add_paragraph()

# 杨楠
doc.add_heading('【杨楠】', level=3)
yang_tasks = [
    {
        'title': '1. 社交媒体账号内容清理',
        'details': [
            '截止时间：4月8日延续至明日',
            '今日行动：',
            '  a) 清理1组、2组、3组在抖音、视频号、小红书上的历史遗留低质内容',
            '  b) 重塑账号主页和IP标签',
            '  c) 视频号和抖音交给玲姐负责'
        ]
    }
]

for task in yang_tasks:
    p = doc.add_paragraph(task['title'])
    p.runs[0].bold = True
    for detail in task['details']:
        doc.add_paragraph(detail)
    doc.add_paragraph()

doc.add_paragraph('-' * 50)
doc.add_paragraph()

# 三、今日任务汇总
doc.add_heading('三、今日任务汇总', level=2)
table = doc.add_table(rows=1, cols=3)
table.style = 'Table Grid'
hdr_cells = table.rows[0].cells
hdr_cells[0].text = '优先级'
hdr_cells[1].text = '任务数'
hdr_cells[2].text = '负责人分布'

summary_data = [
    ('🔴 紧急重要', '2项', '郭鹏程+许洋、林伟峰'),
    ('🟠 高优先级', '3项', '林伟峰、丁亚婷、杨楠'),
    ('🟡 进行中', '2项', '丁亚婷、郭鹏程')
]

for priority, count, owners in summary_data:
    row_cells = table.add_row().cells
    row_cells[0].text = priority
    row_cells[1].text = count
    row_cells[2].text = owners

doc.add_paragraph()
doc.add_paragraph('-' * 50)
doc.add_paragraph()

# 四、今日待确认事项
doc.add_heading('四、今日待确认事项', level=2)
confirm_items = [
    '腾龙智冷样品寄送后客户反馈时间？',
    'AI电话系统资料准备进度如何？',
    '钢模数据对接模具厂反馈时间？',
    '社交媒体账号清理完成后是否需要审核？'
]
for item in confirm_items:
    doc.add_paragraph(item, style='List Number')

doc.add_paragraph()
doc.add_paragraph('-' * 50)
doc.add_paragraph()

# 五、明日预告
doc.add_heading('五、明日预告', level=2)
preview_items = [
    '跟进AI电话系统开通进度',
    '腾龙智冷样品寄送反馈',
    '宾利项目钢模数据确认',
    '社交媒体账号重塑效果评估'
]
for item in preview_items:
    doc.add_paragraph(item, style='List Bullet')

doc.add_paragraph()
doc.add_paragraph('-' * 50)
doc.add_paragraph()

# 编辑说明
doc.add_heading('编辑说明：', level=3)
notes = [
    '请直接在文档中修改、删除或补充任务',
    '修改完成后发送给我，我将优化格式并同步到目标管理系统',
    '支持手机端编辑，建议用钉钉文档或WPS打开'
]
for note in notes:
    doc.add_paragraph(note, style='List Bullet')

# 保存文档
doc.save('/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/2026-04-09_全公司工作计划.docx')
print('文档生成成功！')