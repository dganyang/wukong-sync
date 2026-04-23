#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

def create_work_plan():
    doc = Document()
    
    # 设置标题
    title = doc.add_heading('林伟峰本周工作计划（2026-04-09至2026-04-15）', level=1)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # 核心任务清单标题
    doc.add_heading('核心任务清单', level=2)
    
    tasks = [
        {
            'name': '1. 菱形造型高度图纸出图',
            'desc': '完成第3版菱形造型高度图纸，并进行打印，确认外观修改',
            'time': '2.5小时',
            'period': '上午（9:00-11:30）',
            'collab': '郭鹏程（设计方案审核）、客户（外观确认）'
        },
        {
            'name': '2. 面具治具制作',
            'desc': '完成其中一款面具治具的完工，剩余一款需在本周内完成',
            'time': '3.5小时',
            'period': '下午（14:00-17:30）',
            'collab': '黄师傅（手工制作支持）、郭鹏程（技术确认）'
        },
        {
            'name': '3. 宝马mini车灯贴片生产与发货',
            'desc': '完成宝马mini车型车灯贴片的全部工序，并安排发货',
            'time': '2小时',
            'period': '上午（9:00-11:00）',
            'collab': '玲姐（生产调度）、许敏（仓库发货安排）'
        },
        {
            'name': '4. 911门板喇叭方案确认',
            'desc': '与相关方完成保时捷911车型门板喇叭安装方案的确认工作',
            'time': '1.5小时',
            'period': '下午（14:00-15:30）',
            'collab': '郭鹏程（技术方案）、客户（需求确认）'
        },
        {
            'name': '5. 911仪表外观完工',
            'desc': '在本周内完成保时捷911车型仪表的外观设计或样品制作',
            'time': '3小时',
            'period': '上午（9:00-12:00）',
            'collab': '郭鹏程（设计支持）、黄师傅（样品制作）'
        },
        {
            'name': '6. 四款车灯第一版数据客户验证',
            'desc': '在本周内与客户共同完成4款车灯的第一版数据验证工作',
            'time': '2.5小时',
            'period': '下午（14:00-16:30）',
            'collab': '客户（数据反馈）、郭鹏程（技术支持）'
        },
        {
            'name': '7. cls老款门板饰板外观确认',
            'desc': '在本周内与客户确认老款奔驰CLS车型门板饰板的外观设计方案',
            'time': '1.5小时',
            'period': '下午（16:30-18:00）',
            'collab': '客户（外观确认）、丁亚婷（商务跟进）'
        }
    ]
    
    for task in tasks:
        # 任务名称
        p_name = doc.add_paragraph()
        run_name = p_name.add_run(task['name'])
        run_name.bold = True
        run_name.font.size = Pt(12)
        
        # 任务描述
        p_desc = doc.add_paragraph()
        p_desc.add_run('任务描述：').bold = True
        p_desc.add_run(task['desc'])
        
        # 预计耗时
        p_time = doc.add_paragraph()
        p_time.add_run('预计耗时：').bold = True
        p_time.add_run(task['time'])
        
        # 执行时间
        p_period = doc.add_paragraph()
        p_period.add_run('执行时间：').bold = True
        p_period.add_run(task['period'])
        
        # 协同事项
        p_collab = doc.add_paragraph()
        p_collab.add_run('协同事项：').bold = True
        p_collab.add_run(task['collab'])
        
        # 添加空行分隔
        doc.add_paragraph()
    
    # 持续跟进事项标题
    doc.add_heading('持续跟进事项', level=2)
    
    follow_ups = [
        {
            'name': '8. 成都盈卡宋总项目跟进',
            'desc': '跟进大G老改新、原厂件复制及不锈钢拉丝工艺内饰板开发项目',
            'time': '每日1小时',
            'period': '上午（碎片时间）',
            'collab': '许洋（客户沟通）、丁亚婷（商务方案）'
        },
        {
            'name': '9. AI获客系统客户转化跟进',
            'desc': '跟进AI获客系统导入的客户，推进从加微信到成交的SOP流程',
            'time': '每日1.5小时',
            'period': '下午（16:00-17:30）',
            'collab': '杨楠（市场支持）、许洋（大客户协助）'
        }
    ]
    
    for item in follow_ups:
        p_name = doc.add_paragraph()
        run_name = p_name.add_run(item['name'])
        run_name.bold = True
        run_name.font.size = Pt(12)
        
        p_desc = doc.add_paragraph()
        p_desc.add_run('任务描述：').bold = True
        p_desc.add_run(item['desc'])
        
        p_time = doc.add_paragraph()
        p_time.add_run('预计耗时：').bold = True
        p_time.add_run(item['time'])
        
        p_period = doc.add_paragraph()
        p_period.add_run('执行时间：').bold = True
        p_period.add_run(item['period'])
        
        p_collab = doc.add_paragraph()
        p_collab.add_run('协同事项：').bold = True
        p_collab.add_run(item['collab'])
        
        doc.add_paragraph()
    
    # 本周工作重点
    doc.add_heading('本周工作重点', level=2)
    
    priorities = [
        '设计类任务优先上午处理：图纸出图、外观设计等需要专注力的工作安排在上午',
        '客户沟通安排在下午：方案确认、数据验证等需要外部协同的工作安排在下午',
        '生产制作灵活调整：治具制作、样品生产等根据车间实际情况安排',
        '每日预留1小时机动时间：处理突发任务和紧急客户咨询'
    ]
    
    for priority in priorities:
        p = doc.add_paragraph(priority, style='List Bullet')
    
    # 备注
    doc.add_heading('备注', level=2)
    
    notes = [
        '所有任务时间节点可根据实际进度灵活调整',
        '重要客户沟通提前1天预约确认',
        '设计方案完成后及时同步给相关协同人员'
    ]
    
    for note in notes:
        p = doc.add_paragraph(note, style='List Bullet')
    
    # 保存文档
    output_path = '/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/2026-04-08_林伟峰本周计划_完善版.docx'
    doc.save(output_path)
    print(f'文档已生成：{output_path}')

if __name__ == '__main__':
    create_work_plan()