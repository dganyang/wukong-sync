from docx import Document
from docx.shared import Pt, RGBColor
from docx.oxml.ns import qn

def create_plan():
    doc = Document()
    
    # 设置全局字体
    doc.styles['Normal'].font.name = u'微软雅黑'
    doc.styles['Normal']._element.rPr.rFonts.set(qn('w:eastAsia'), u'微软雅黑')
    doc.styles['Normal'].font.size = Pt(12)

    # 标题
    title = doc.add_paragraph('2026-04-09 全公司工作计划（最终确认版）')
    title.runs[0].font.size = Pt(16)
    title.runs[0].font.bold = True
    title.alignment = 1  # Center

    # 成员顺序：林伟峰、郭鹏程、黄海健、丁亚婷、玲姐、许洋、许敏
    members = [
        {
            "name": "林伟峰",
            "tasks": [
                "【设计】8号出3版菱形造型高度图纸，打印确认外观修改。",
                "【治具】面具治具8号完工一款，剩下1款本周内完工。",
                "【交付】宝马Mini车灯贴片完工并安排发货。",
                "【方案】911门板喇叭方案确认。",
                "【进度】911仪表本周外观完工。",
                "【验证】本周与客户验证4款车灯第一版数据。",
                "【确认】本周与客户确认CLS老款门板饰板外观。"
            ]
        },
        {
            "name": "郭鹏程",
            "tasks": [
                "【评估】成都盈卡宋总项目（大G老改新/原厂件复制/不锈钢拉丝）技术评估与报价准备（待样品到位）。",
                "【设计】配合林伟峰完成911门板喇叭方案及CLS饰板外观确认。"
            ]
        },
        {
            "name": "黄海健",
            "tasks": [
                "【生产】跟进面具治具及911仪表的生产进度。",
                "【工艺】协助解决菱形造型打印后的外观修改工艺问题。"
            ]
        },
        {
            "name": "丁亚婷",
            "tasks": [
                "【商务】起草成都盈卡宋总项目的定制化商务方案与市场对标分析。",
                "【外协】跟进现有外协订单的进度与质量验收。"
            ]
        },
        {
            "name": "玲姐",
            "tasks": [
                "【运营】4月8日前完成抖音/视频号历史低质内容清空，重塑主页与IP标签。",
                "【财务】日常财务结算与生产调度协调。"
            ]
        },
        {
            "name": "许洋",
            "tasks": [
                "【客户】跟进日本陈小姐来访行程（4月底/5月初）及北京盛世汽车电镀挂档头需求。",
                "【攻坚】成都盈卡宋总样品物流跟进与技术信任建立（朋友圈“懂行式”互动）。",
                "【系统】监督AI获客系统（Clawbot）的训练进度（总编剧/剪辑师/微信客服）。"
            ]
        },
        {
            "name": "许敏",
            "tasks": [
                "【行政】人事考勤与仓库物料管理。",
                "【支持】配合各部门做好样品收发与归档工作。"
            ]
        }
    ]

    for member in members:
        # 成员姓名标题
        p_name = doc.add_paragraph(member["name"])
        p_name.runs[0].font.size = Pt(14)
        p_name.runs[0].font.bold = True
        p_name.runs[0].font.color.rgb = RGBColor(0, 51, 102)  # Deep Blue

        if member["tasks"]:
            for task in member["tasks"]:
                p_task = doc.add_paragraph(task, style='List Bullet')
                p_task.runs[0].font.size = Pt(12)
        else:
            p_empty = doc.add_paragraph("（暂无新增任务，按常规职责执行）")
            p_empty.runs[0].font.size = Pt(11)
            p_empty.runs[0].font.color.rgb = RGBColor(128, 128, 128)

        doc.add_paragraph()  # 空行分隔

    # 保存文件
    output_path = '2026-04-09_全公司工作计划_最终版.docx'
    doc.save(output_path)
    print(f"文档已生成: {output_path}")

if __name__ == "__main__":
    create_plan()
