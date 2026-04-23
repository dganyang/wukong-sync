#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成AI电话话术Word文档
"""

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

def create_ai_phone_script_document():
    """创建AI电话话术Word文档"""
    
    doc = Document()
    
    # 设置默认字体
    doc.styles['Normal'].font.name = '微软雅黑'
    doc.styles['Normal']._element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')
    doc.styles['Normal'].font.size = Pt(11)
    
    # 标题
    title = doc.add_heading('乾润科技AI电话话术手册', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # 副标题
    subtitle = doc.add_paragraph('——客户加新专项话术与流程设计')
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle.runs[0].font.size = Pt(14)
    subtitle.runs[0].font.color.rgb = RGBColor(128, 128, 128)
    
    doc.add_paragraph()
    
    # 一、项目定位与目标
    doc.add_heading('一、项目定位与目标', level=1)
    
    p = doc.add_paragraph()
    p.add_run('项目名称：').bold = True
    p.add_run('AI电话客户加新系统\n')
    p.add_run('核心目标：').bold = True
    p.add_run('通过AI电话系统联系潜在客户，添加微信好友，建立初步信任\n')
    p.add_run('话术要求：').bold = True
    p.add_run('真人感强、小而精工厂感、不引起客户反感\n')
    p.add_run('项目优先级：').bold = True
    p.add_run('P0级战略项目\n')
    p.add_run('预计上线：').bold = True
    p.add_run('2026-04-30')
    
    # 二、真人感话术核心要素
    doc.add_heading('二、真人感话术核心要素', level=1)
    
    elements = [
        ('口语化', '使用"这块做得比较多"、"好的好的"、"没事没事"等口语表达，避免"专业从事"、"提供优质服务"等书面语'),
        ('停顿感', '在关键位置使用"您这边..."、"价格的话..."等自然停顿，模拟真人思考'),
        ('疑问句', '使用"您这边是做什么车型的？"、"您这边大概需要多少件？"等疑问句引导对话'),
        ('反问句', '使用"您是觉得我说话有点...太标准了吗？"等反问句化解质疑'),
        ('情绪词', '使用"（笑）"、"抱歉抱歉"、"不好意思啊"等情绪词增强真实感'),
        ('具体数字', '使用"几十件几百件"、"3天左右"等具体数字，避免模糊表达'),
        ('具体场景', '使用"以后您要是哪天需要做个小批量的"等具体场景，降低商业压力')
    ]
    
    for elem, desc in elements:
        p = doc.add_paragraph()
        p.add_run(f'• {elem}：').bold = True
        p.add_run(desc)
    
    # 三、开场白话术
    doc.add_heading('三、开场白话术', level=1)
    
    doc.add_heading('版本A：直接需求型', level=2)
    p = doc.add_paragraph()
    p.add_run('"您好，我是乾润科技的小张，我们在广东做汽车改装件的小批量生产，硅胶复模这块做得比较多。您这边...有做过这种小批量的定制件吗？"')
    p.paragraph_format.left_indent = Inches(0.3)
    
    p = doc.add_paragraph()
    p.add_run('【真人感要素】\n').bold = True
    p.add_run('• 口语化："这块做得比较多"而非"专业从事"\n')
    p.add_run('• 疑问句："您这边...有做过吗？"而非"我们提供..."\n')
    p.add_run('• 停顿感："您这边..."（自然停顿）\n')
    p.add_run('• 情绪词："比较多"而非"大量"')
    
    doc.add_heading('版本B：备选供应商型', level=2)
    p = doc.add_paragraph()
    p.add_run('"您好，我是乾润科技的小张，我们广东这边有个小工厂，专门做汽车改装件的小批量，几十件几百件都能做。您这边...要是哪天需要做个小批量的样品或者试产，可以找我们试试，就当备个选嘛。"')
    p.paragraph_format.left_indent = Inches(0.3)
    
    p = doc.add_paragraph()
    p.add_run('【真人感要素】\n').bold = True
    p.add_run('• "小工厂"：小而精的感觉，降低客户防御心理\n')
    p.add_run('• "几十件几百件都能做"：具体数字，真实感强\n')
    p.add_run('• "试试"、"备个选嘛"：口语化，降低商业压力\n')
    p.add_run('• "您这边...要是哪天"：假设语气，不强迫')
    
    # 四、对话流程话术
    doc.add_heading('四、对话流程话术', level=1)
    
    doc.add_heading('1. 客户有需求时', level=2)
    p = doc.add_paragraph()
    p.add_run('"好的好的，那咱们加个微信呗，我发点我们做过的案例给您看看，您看看工艺合不合您的要求。这个手机号能加到您微信吧？"')
    p.paragraph_format.left_indent = Inches(0.3)
    
    p = doc.add_paragraph()
    p.add_run('【真人感要素】\n').bold = True
    p.add_run('• "好的好的"：口语化重复，真人感强\n')
    p.add_run('• "发点案例"：不强调"公司资料"，降低商业感\n')
    p.add_run('• "看看工艺合不合您的要求"：专业但口语化')
    
    doc.add_heading('2. 客户无明确需求时', level=2)
    p = doc.add_paragraph()
    p.add_run('"没事没事，那咱们加个微信留个联系方式嘛，以后您要是哪天需要做个小批量的，或者朋友有这种需求，可以随时找我，就当备个选嘛。"')
    p.paragraph_format.left_indent = Inches(0.3)
    
    p = doc.add_paragraph()
    p.add_run('【真人感要素】\n').bold = True
    p.add_run('• "没事没事"：口语化，降低客户压力\n')
    p.add_run('• "哪天需要做个小批量的"：具体场景，真实感强\n')
    p.add_run('• "朋友有这种需求"：扩展场景，降低直接推销感\n')
    p.add_run('• "就当备个选嘛"：口语化，降低商业压力')
    
    doc.add_heading('3. 客户询问具体问题', level=2)
    
    # 问：你们做什么产品？
    p = doc.add_paragraph()
    p.add_run('问：你们做什么产品？\n').bold = True
    p.add_run('"我们主要做汽车改装件的小批量，硅胶复模这块做得比较多，像内饰件、外观件、仪表壳这些。几十件几百件都能做，3天左右就能出货。您这边是做什么车型的？"')
    p.paragraph_format.left_indent = Inches(0.3)
    
    p = doc.add_paragraph()
    p.add_run('【真人感要素】\n').bold = True
    p.add_run('• "这块做得比较多"：口语化\n')
    p.add_run('• "像内饰件、外观件、仪表壳这些"：具体例子，真实感强\n')
    p.add_run('• "几十件几百件都能做，3天左右就能出货"：具体数字+时间\n')
    p.add_run('• "您这边是做什么车型的？"：反问句，引导对话')
    
    doc.add_paragraph()
    
    # 问：你们价格怎么样？
    p = doc.add_paragraph()
    p.add_run('问：你们价格怎么样？\n').bold = True
    p.add_run('"价格的话...要看您具体做什么件、多少数量、什么工艺。要不咱们加个微信，您把图纸或者照片发给我，我给您估个价？这样比较准确嘛。"')
    p.paragraph_format.left_indent = Inches(0.3)
    
    p = doc.add_paragraph()
    p.add_run('【真人感要素】\n').bold = True
    p.add_run('• "价格的话..."：停顿感，真人思考\n')
    p.add_run('• "要不咱们加个微信"：口语化引导\n')
    p.add_run('• "我给您估个价？这样比较准确嘛"：疑问句+口语化理由')
    
    doc.add_paragraph()
    
    # 问：你们是厂家吗？
    p = doc.add_paragraph()
    p.add_run('问：你们是厂家吗？\n').bold = True
    p.add_run('"是的，我们广东这边有个小工厂，专门做这种小批量的硅胶复模，做了好几年了。您要是方便的话，咱们加个微信，我发点车间照片给您看看？"')
    p.paragraph_format.left_indent = Inches(0.3)
    
    p = doc.add_paragraph()
    p.add_run('【真人感要素】\n').bold = True
    p.add_run('• "广东这边有个小工厂"：地理位置+小工厂，真实感强\n')
    p.add_run('• "专门做这种小批量的硅胶复模"：专业定位\n')
    p.add_run('• "做了好几年了"：时间感，真实感强\n')
    p.add_run('• "我发点车间照片给您看看？"：具体证明，降低质疑')
    
    doc.add_paragraph()
    
    # 问：你们多久能交货？
    p = doc.add_paragraph()
    p.add_run('问：你们多久能交货？\n').bold = True
    p.add_run('"一般的话...3天左右就能出货，急的话可以加急，当天或者第二天也能做。您这边是要赶什么时间吗？"')
    p.paragraph_format.left_indent = Inches(0.3)
    
    p = doc.add_paragraph()
    p.add_run('【真人感要素】\n').bold = True
    p.add_run('• "一般的话..."：停顿感\n')
    p.add_run('• "3天左右就能出货"：具体时间\n')
    p.add_run('• "急的话可以加急"：口语化\n')
    p.add_run('• "您这边是要赶什么时间吗？"：反问句，引导对话')
    
    doc.add_paragraph()
    
    # 问：你们小批量能做多少件？
    p = doc.add_paragraph()
    p.add_run('问：你们小批量能做多少件？\n').bold = True
    p.add_run('"几十件几百件都能做，一件也能做，就是单价会稍微高一点。您这边大概需要多少件？"')
    p.paragraph_format.left_indent = Inches(0.3)
    
    p = doc.add_paragraph()
    p.add_run('【真人感要素】\n').bold = True
    p.add_run('• "几十件几百件都能做"：具体范围\n')
    p.add_run('• "一件也能做，就是单价会稍微高一点"：真实感强，承认成本差异\n')
    p.add_run('• "您这边大概需要多少件？"：反问句')
    
    doc.add_paragraph()
    
    # 问：你是机器人吗？
    p = doc.add_paragraph()
    p.add_run('问：你是机器人吗？\n').bold = True
    p.add_run('"（笑）不是不是，我是真人，正在给您打电话呢。您是觉得我说话有点...太标准了吗？"')
    p.paragraph_format.left_indent = Inches(0.3)
    
    p = doc.add_paragraph()
    p.add_run('【真人感要素】\n').bold = True
    p.add_run('• "（笑）不是不是"：情绪词+口语化重复\n')
    p.add_run('• "正在给您打电话呢"：现实感\n')
    p.add_run('• "您是觉得我说话有点...太标准了吗？"：反问句+停顿感+自嘲，真人感极强')
    
    # 五、异议处理话术
    doc.add_heading('五、异议处理话术', level=1)
    
    doc.add_heading('1. 客户说"不需要/不要/不加微信"', level=2)
    p = doc.add_paragraph()
    p.add_run('"好的好的，没事，那就不打扰您了。以后您要是哪天有这种小批量的需求，可以随时联系我们。祝您工作顺利！"')
    p.paragraph_format.left_indent = Inches(0.3)
    
    p = doc.add_paragraph()
    p.add_run('【真人感要素】\n').bold = True
    p.add_run('• "好的好的，没事"：口语化，降低压力\n')
    p.add_run('• "那就不打扰您了"：礼貌但口语化\n')
    p.add_run('• "以后您要是哪天有这种小批量的需求"：具体场景\n')
    p.add_run('• "祝您工作顺利！"：简单结束语')
    
    doc.add_heading('2. 客户说"联系过了/不要再打电话"', level=2)
    p = doc.add_paragraph()
    p.add_run('"抱歉抱歉，可能是之前有同事联系过您。那我这边就备注一下，以后不再打扰您了。不好意思啊！"')
    p.paragraph_format.left_indent = Inches(0.3)
    
    p = doc.add_paragraph()
    p.add_run('【真人感要素】\n').bold = True
    p.add_run('• "抱歉抱歉"：口语化重复\n')
    p.add_run('• "可能是之前有同事联系过您"：真实感强，承认可能重复\n')
    p.add_run('• "不好意思啊！"：口语化道歉')
    
    doc.add_heading('3. 客户质疑"你是机器人吗？"', level=2)
    p = doc.add_paragraph()
    p.add_run('"（笑）不是不是，我是真人，正在给您打电话呢。您是觉得我说话有点...太标准了吗？"')
    p.paragraph_format.left_indent = Inches(0.3)
    
    p = doc.add_paragraph()
    p.add_run('【应对策略】\n').bold = True
    p.add_run('• 用"自嘲+反问"化解质疑，而非直接否认\n')
    p.add_run('• 承认"说话有点标准"，降低客户防御心理\n')
    p.add_run('• 用"正在给您打电话呢"增强现实感')
    
    # 六、结束语话术
    doc.add_heading('六、结束语话术', level=1)
    
    p = doc.add_paragraph()
    p.add_run('"好的，感谢您的接听！那咱们加个微信，我发点案例给您看看。您方便通过一下，我这边马上发给您。祝您工作顺利！"')
    p.paragraph_format.left_indent = Inches(0.3)
    
    p = doc.add_paragraph()
    p.add_run('【真人感要素】\n').bold = True
    p.add_run('• "好的，感谢您的接听"：简单礼貌\n')
    p.add_run('• "那咱们加个微信"：口语化引导\n')
    p.add_run('• "我发点案例给您看看"：具体内容\n')
    p.add_run('• "您方便通过一下，我这边马上发给您"：紧迫感+具体动作\n')
    p.add_run('• "祝您工作顺利！"：简单结束语')
    
    # 七、后续跟进流程
    doc.add_heading('七、后续跟进流程', level=1)
    
    doc.add_heading('1. 加微后第一句话', level=2)
    
    p = doc.add_paragraph()
    p.add_run('版本A（直接型）：\n').bold = True
    p.add_run('"您好，我是乾润科技的小张，刚才给您打电话的。我发点我们做过的案例给您看看，您看看工艺合不合您的要求。"')
    p.paragraph_format.left_indent = Inches(0.3)
    
    p = doc.add_paragraph()
    p.add_run('版本B（备选型）：\n').bold = True
    p.add_run('"您好，我是乾润的小张，刚才给您打电话的。我发点车间照片和案例给您看看，以后您要是需要做个小批量的，可以随时找我，就当备个选嘛。"')
    p.paragraph_format.left_indent = Inches(0.3)
    
    p = doc.add_paragraph()
    p.add_run('【真人感要素】\n').bold = True
    p.add_run('• "刚才给您打电话的"：建立连接\n')
    p.add_run('• "我发点案例给您看看"：具体内容\n')
    p.add_run('• "您看看工艺合不合您的要求"：专业但口语化\n')
    p.add_run('• "就当备个选嘛"：口语化，降低压力')
    
    doc.add_heading('2. 朋友圈互动策略', level=2)
    
    p = doc.add_paragraph()
    p.add_run('动作1：发布车间实况（每周2-3次）\n').bold = True
    p.add_run('• 内容：硅胶复模工艺细节、正在生产的车型件、车间师傅操作\n')
    p.add_run('• 目的：建立"小而精工厂"的真实感\n')
    p.add_run('• 话术："今天在做一款大G的内饰件，硅胶复模工艺，细节处理挺讲究的"')
    
    p = doc.add_paragraph()
    p.add_run('动作2：发布案例展示（每周1-2次）\n').bold = True
    p.add_run('• 内容：完成的改装件成品、客户反馈、工艺对比\n')
    p.add_run('• 目的：建立专业信任\n')
    p.add_run('• 话术："刚交付的一批保时捷911仪表壳，客户反馈工艺不错，硅胶复模确实能做到这种细节"')
    
    p = doc.add_paragraph()
    p.add_run('动作3：互动客户朋友圈（针对性）\n').bold = True
    p.add_run('• 内容：客户发布的车型、改装件、工艺细节\n')
    p.add_run('• 目的：建立"懂行"印象\n')
    p.add_run('• 话术："这款内饰的工艺处理挺讲究的，我们最近也在做类似的项目，有个细节想跟您探讨下..."')
    
    doc.add_heading('3. 私域转化流程（7天周期）', level=2)
    
    p = doc.add_paragraph()
    p.add_run('Day 1：').bold = True
    p.add_run('加微后发案例+车间照片，建立初步信任\n')
    p.add_run('Day 3：').bold = True
    p.add_run('朋友圈互动1次（点赞或评论），维持连接\n')
    p.add_run('Day 5：').bold = True
    p.add_run('发布车间实况，强化真实感\n')
    p.add_run('Day 7：').bold = True
    p.add_run('私信询问是否有小批量需求，引导转化')
    
    p = doc.add_paragraph()
    p.add_run('私信话术：\n').bold = True
    p.add_run('"您好，这几天我发了点我们车间的照片和案例，您看看工艺合不合您的要求？要是哪天需要做个小批量的样品或者试产，可以随时找我，我们3天左右就能出货。"')
    p.paragraph_format.left_indent = Inches(0.3)
    
    # 八、风险识别与应对
    doc.add_heading('八、风险识别与应对', level=1)
    
    risks = [
        ('话术太商业→客户反感', '口语化+停顿感+疑问句，降低商业压力'),
        ('话术太机械→被识别AI', '情绪词+反问句+自嘲，真人感极强'),
        ('后续跟进缺失→客户流失', '加微后立即发案例+车间照片，7天周期互动'),
        ('朋友圈过度营销→客户屏蔽', '每周2-3次车间实况+1-2次案例展示')
    ]
    
    for risk, solution in risks:
        p = doc.add_paragraph()
        p.add_run(f'• {risk}\n').bold = True
        p.add_run(f'  应对：{solution}')
    
    # 九、项目执行计划
    doc.add_heading('九、项目执行计划', level=1)
    
    plan = [
        ('话术设计', '今日17:00前', '许洋', '完成话术初稿+后续跟进流程'),
        ('系统训练', '本周五（4月11日）', '玲姐', '导入话术+设置语音参数+测试真人感'),
        ('首批测试', '下周启动', '许洋+玲姐', '100客户测试+数据分析+迭代优化'),
        ('全面上线', '2026-04-30', '许洋+玲姐', '批量拨打+持续优化话术')
    ]
    
    for task, time, owner, output in plan:
        p = doc.add_paragraph()
        p.add_run(f'• {task}\n').bold = True
        p.add_run(f'  时间：{time}\n')
        p.add_run(f'  负责人：{owner}\n')
        p.add_run(f'  产出：{output}')
    
    # 十、核心优势提炼
    doc.add_heading('十、乾润核心优势提炼', level=1)
    
    advantages = [
        ('小批量定制', '几十件几百件都能做，一件也能做'),
        ('快速交付', '3天左右出货，急单可当天/次日'),
        ('硅胶复模工艺', '汽车改装件专业工艺，细节处理讲究'),
        ('广东工厂', '地理位置优势，珠三角快速配送'),
        ('真实车间', '可发车间照片/视频，建立信任')
    ]
    
    for adv, desc in advantages:
        p = doc.add_paragraph()
        p.add_run(f'• {adv}：').bold = True
        p.add_run(desc)
    
    # 页脚
    doc.add_paragraph()
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run('——乾润科技·AI电话客户加新项目组').italic = True
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    p = doc.add_paragraph()
    p.add_run('文档版本：V1.0 | 创建时间：2026-04-09').italic = True
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    return doc

if __name__ == '__main__':
    doc = create_ai_phone_script_document()
    output_path = '/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/乾润科技AI电话话术手册.docx'
    doc.save(output_path)
    print(f'文档已生成：{output_path}')