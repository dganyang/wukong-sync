#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
乾润科技AI电话话术手册 V2.0
按客户类型分类：改装店改装厂 / 汽车配件贸易商
"""

from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE

def create_document():
    doc = Document()
    
    # 设置文档标题
    title = doc.add_heading('乾润科技AI电话话术手册', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    subtitle = doc.add_paragraph('V2.0 | 按客户类型分类')
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle_run = subtitle.runs[0]
    subtitle_run.font.size = Pt(14)
    subtitle_run.font.color.rgb = RGBColor(128, 128, 128)
    
    doc.add_paragraph('创建时间：2026-04-09')
    doc.add_paragraph('项目：AI电话客户加新系统')
    doc.add_paragraph()
    
    # 第一部分：项目定位
    doc.add_heading('一、项目定位与目标', level=1)
    
    doc.add_paragraph('项目名称：AI电话客户加新系统')
    doc.add_paragraph('核心目标：联系潜在客户 → 添加微信好友 → 建立初步信任')
    doc.add_paragraph('话术要求：真人感强、小而精工厂感、不引起客户反感')
    doc.add_paragraph('项目优先级：P0级战略项目')
    doc.add_paragraph()
    
    # 第二部分：客户类型分析
    doc.add_heading('二、客户类型分析', level=1)
    
    doc.add_paragraph('客户分为两大类型，话术需针对性设计：')
    doc.add_paragraph()
    
    # 类型A：改装店改装厂
    doc.add_heading('类型A：改装店 / 改装厂', level=2)
    
    p = doc.add_paragraph()
    p.add_run('核心需求：').bold = True
    p.add_run('小批量定制件、快速交付、工艺质量')
    
    p = doc.add_paragraph()
    p.add_run('痛点：').bold = True
    p.add_run('找不到靠谱供应商、大工厂不愿接小单、工艺质量不稳定')
    
    p = doc.add_paragraph()
    p.add_run('话术重点：').bold = True
    p.add_run('小批量能力、3天交付、硅胶复模工艺、真实车间')
    
    p = doc.add_paragraph()
    p.add_run('决策逻辑：').bold = True
    p.add_run('看重工艺细节、交付速度、愿意为质量付合理价格')
    
    doc.add_paragraph()
    
    # 类型B：汽车配件贸易商
    doc.add_heading('类型B：汽车配件贸易商', level=2)
    
    p = doc.add_paragraph()
    p.add_run('核心需求：').bold = True
    p.add_run('稳定货源、价格优势、品类齐全、长期合作')
    
    p = doc.add_paragraph()
    p.add_run('痛点：').bold = True
    p.add_run('供应商不稳定、价格波动大、交货周期长、账期难谈')
    
    p = doc.add_paragraph()
    p.add_run('话术重点：').bold = True
    p.add_run('真实工厂、价格透明、长期合作、账期灵活')
    
    p = doc.add_paragraph()
    p.add_run('决策逻辑：').bold = True
    p.add_run('看重价格、稳定性、账期、长期合作价值')
    
    doc.add_paragraph()
    
    # 第三部分：真人感话术核心要素
    doc.add_heading('三、真人感话术核心要素', level=1)
    
    doc.add_paragraph('所有话术均需遵循以下7大真人感要素：')
    doc.add_paragraph()
    
    elements = [
        ('口语化', '这块做得比较多"、"好的好的"、"没事没事"'),
        ('停顿感', '"您这边..."、"价格的话..."'),
        ('疑问句', '"您这边是做什么车型的？"'),
        ('反问句', '"您是觉得我说话有点...太标准了吗？"'),
        ('情绪词', '"（笑）"、"抱歉抱歉"、"不好意思啊"'),
        ('具体数字', '"几十件几百件"、"3天左右"、"6000多吨"'),
        ('具体场景', '"以后您要是哪天需要做个小批量的"')
    ]
    
    for element, example in elements:
        p = doc.add_paragraph()
        p.add_run(f'{element}：').bold = True
        p.add_run(example)
    
    doc.add_paragraph()
    
    # 第四部分：改装店改装厂话术
    doc.add_heading('四、改装店改装厂话术（类型A）', level=1)
    
    # 开场白
    doc.add_heading('【开场白】', level=2)
    
    doc.add_paragraph('版本A（直接需求型）：')
    p = doc.add_paragraph()
    p.add_run('"您好，我是乾润科技的小张，我们在广东做汽车改装件的小批量生产，硅胶复模这块做得比较多。您这边...有做过这种小批量的定制件吗？"').italic = True
    
    doc.add_paragraph()
    doc.add_paragraph('真人感要素：')
    doc.add_paragraph('- 口语化："这块做得比较多"而非"专业从事"')
    doc.add_paragraph('- 疑问句："您这边...有做过吗？"而非"我们提供..."')
    doc.add_paragraph('- 停顿感："您这边..."（自然停顿）')
    doc.add_paragraph('- 情绪词："比较多"而非"大量"')
    
    doc.add_paragraph()
    doc.add_paragraph('版本B（备选供应商型）：')
    p = doc.add_paragraph()
    p.add_run('"您好，我是乾润的小张，我们广东这边有个小工厂，专门做汽车改装件的小批量，几十件几百件都能做。您这边...要是哪天需要做个小批量的样品或者试产，可以找我们试试，就当备个选嘛。"').italic = True
    
    doc.add_paragraph()
    doc.add_paragraph('真人感要素：')
    doc.add_paragraph('- "小工厂"：小而精的感觉，降低客户防御心理')
    doc.add_paragraph('- "几十件几百件都能做"：具体数字，真实感强')
    doc.add_paragraph('- "试试"、"备个选嘛"：口语化，降低商业压力')
    doc.add_paragraph('- "您这边...要是哪天"：假设语气，不强迫')
    
    doc.add_paragraph()
    
    # 对话流程
    doc.add_heading('【对话流程】', level=2)
    
    doc.add_paragraph('客户有需求时：')
    p = doc.add_paragraph()
    p.add_run('"好的好的，那咱们加个微信呗，我发点我们做过的改装案例给您看看，您看看工艺合不合您的要求。这个手机号能加到您微信吧？"').italic = True
    
    doc.add_paragraph()
    doc.add_paragraph('真人感要素：')
    doc.add_paragraph('- "好的好的"：口语化重复，真人感强')
    doc.add_paragraph('- "发点改装案例"：针对性内容，专业感')
    doc.add_paragraph('- "看看工艺合不合您的要求"：专业但口语化')
    
    doc.add_paragraph()
    doc.add_paragraph('客户无明确需求时：')
    p = doc.add_paragraph()
    p.add_run('"没事没事，那咱们加个微信留个联系方式嘛，以后您要是哪天需要做个小批量的样品，或者朋友有这种改装需求，可以随时找我，就当备个选嘛。"').italic = True
    
    doc.add_paragraph()
    doc.add_paragraph('真人感要素：')
    doc.add_paragraph('- "没事没事"：口语化，降低客户压力')
    doc.add_paragraph('- "哪天需要做个小批量的样品"：具体场景，真实感强')
    doc.add_paragraph('- "朋友有这种改装需求"：扩展场景')
    doc.add_paragraph('- "就当备个选嘛"：口语化，降低商业压力')
    
    doc.add_paragraph()
    
    # 常见问题应答
    doc.add_heading('【常见问题应答】', level=2)
    
    questions = [
        ('问：你们做什么产品？', 
         '"我们主要做汽车改装件的小批量，硅胶复模这块做得比较多，像内饰件、外观件、仪表壳这些。几十件几百件都能做，3天左右就能出货。您这边是做什么车型的？"',
         ['"这块做得比较多"：口语化', '"像内饰件、外观件、仪表壳这些"：具体例子', '"几十件几百件都能做，3天左右就能出货"：具体数字+时间', '"您这边是做什么车型的？"：反问句，引导对话']),
        
        ('问：你们小批量能做多少件？', 
         '"几十件几百件都能做，一件也能做，就是单价会稍微高一点。您这边大概需要多少件？"',
         ['"几十件几百件都能做"：具体范围', '"一件也能做，就是单价会稍微高一点"：真实感强，承认成本差异', '"您这边大概需要多少件？"：反问句']),
        
        ('问：你们多久能交货？', 
         '"一般的话...3天左右就能出货，急的话可以加急，当天或者第二天也能做。您这边是要赶什么时间吗？"',
         ['"一般的话..."：停顿感', '"3天左右就能出货"：具体时间', '"急的话可以加急"：口语化', '"您这边是要赶什么时间吗？"：反问句，引导对话']),
        
        ('问：你们工艺怎么样？', 
         '"我们硅胶复模这块做得比较多，细节处理挺讲究的。要不咱们加个微信，我发点我们做过的改装案例给您看看？您看看工艺合不合您的要求。"',
         ['"这块做得比较多"：口语化', '"细节处理挺讲究的"：专业但口语化', '"我发点改装案例给您看看"：具体证明', '"您看看工艺合不合您的要求"：专业但口语化']),
        
        ('问：你们是厂家吗？', 
         '"是的，我们广东这边有个小工厂，专门做这种小批量的硅胶复模，做了好几年了。您要是方便的话，咱们加个微信，我发点车间照片给您看看？"',
         ['"广东这边有个小工厂"：地理位置+小工厂，真实感强', '"专门做这种小批量的硅胶复模"：专业定位', '"做了好几年了"：时间感，真实感强', '"我发点车间照片给您看看？"：具体证明']),
        
        ('问：你们价格怎么样？', 
         '"价格的话...要看您具体做什么件、多少数量、什么工艺。要不咱们加个微信，您把图纸或者照片发给我，我给您估个价？这样比较准确嘛。"',
         ['"价格的话..."：停顿感，真人思考', '"要不咱们加个微信"：口语化引导', '"我给您估个价？这样比较准确嘛"：疑问句+口语化理由'])
    ]
    
    for question, answer, elements in questions:
        p = doc.add_paragraph()
        p.add_run(question).bold = True
        
        p = doc.add_paragraph()
        p.add_run(answer).italic = True
        
        doc.add_paragraph('真人感要素：')
        for element in elements:
            doc.add_paragraph(f'- {element}')
        
        doc.add_paragraph()
    
    # 异议处理
    doc.add_heading('【异议处理】', level=2)
    
    objections = [
        ('客户说"不需要/不要/不加微信"', 
         '"好的好的，没事，那就不打扰您了。以后您要是哪天有这种小批量的改装需求，可以随时联系我们。祝您工作顺利！"',
         ['"好的好的，没事"：口语化，降低压力', '"那就不打扰您了"：礼貌但口语化', '"以后您要是哪天有这种小批量的改装需求"：具体场景', '"祝您工作顺利！"：简单结束语']),
        
        ('客户说"联系过了/不要再打电话"', 
         '"抱歉抱歉，可能是之前有同事联系过您。那我这边就备注一下，以后不再打扰您了。不好意思啊！"',
         ['"抱歉抱歉"：口语化重复', '"可能是之前有同事联系过您"：真实感强，承认可能重复', '"不好意思啊！"：口语化道歉']),
        
        ('客户质疑"你是机器人吗？"', 
         '"（笑）不是不是，我是真人，正在给您打电话呢。您是觉得我说话有点...太标准了吗？"',
         ['"（笑）不是不是"：情绪词+口语化重复', '"正在给您打电话呢"：现实感', '"您是觉得我说话有点...太标准了吗？"：反问句+停顿感+自嘲，真人感极强'])
    ]
    
    for objection, response, elements in objections:
        p = doc.add_paragraph()
        p.add_run(objection).bold = True
        
        p = doc.add_paragraph()
        p.add_run(response).italic = True
        
        doc.add_paragraph('真人感要素：')
        for element in elements:
            doc.add_paragraph(f'- {element}')
        
        doc.add_paragraph()
    
    # 结束语
    doc.add_heading('【结束语】', level=2)
    
    p = doc.add_paragraph()
    p.add_run('"好的，感谢您的接听！那咱们加个微信，我发点改装案例给您看看。您方便通过一下，我这边马上发给您。祝您工作顺利！"').italic = True
    
    doc.add_paragraph()
    doc.add_paragraph('真人感要素：')
    doc.add_paragraph('- "好的，感谢您的接听"：简单礼貌')
    doc.add_paragraph('- "那咱们加个微信"：口语化引导')
    doc.add_paragraph('- "我发点改装案例给您看看"：针对性内容')
    doc.add_paragraph('- "您方便通过一下，我这边马上发给您"：紧迫感+具体动作')
    doc.add_paragraph('- "祝您工作顺利！"：简单结束语')
    
    doc.add_paragraph()
    
    # 第五部分：汽车配件贸易商话术
    doc.add_heading('五、汽车配件贸易商话术（类型B）', level=1)
    
    # 开场白
    doc.add_heading('【开场白】', level=2)
    
    doc.add_paragraph('版本A（稳定货源型）：')
    p = doc.add_paragraph()
    p.add_run('"您好，我是乾润科技的小张，我们广东这边有个工厂，专门做汽车配件的硅胶复模生产。您这边...有在做汽车配件贸易这块吗？"').italic = True
    
    doc.add_paragraph()
    doc.add_paragraph('真人感要素：')
    doc.add_paragraph('- 口语化："广东这边有个工厂"而非"位于广东的生产基地"')
    doc.add_paragraph('- 疑问句："您这边...有在做汽车配件贸易这块吗？"而非"我们提供..."')
    doc.add_paragraph('- 停顿感："您这边..."（自然停顿）')
    doc.add_paragraph('- 专业定位："汽车配件的硅胶复模生产"')
    
    doc.add_paragraph()
    doc.add_paragraph('版本B（长期合作型）：')
    p = doc.add_paragraph()
    p.add_run('"您好，我是乾润的小张，我们广东这边有个工厂，做汽车配件的小批量生产做得比较多。您这边要是哪天需要找个稳定的货源，或者想做个备选供应商，可以找我们试试嘛。"').italic = True
    
    doc.add_paragraph()
    doc.add_paragraph('真人感要素：')
    doc.add_paragraph('- "广东这边有个工厂"：地理位置，真实感强')
    doc.add_paragraph('- "做汽车配件的小批量生产做得比较多"：口语化+专业定位')
    doc.add_paragraph('- "找个稳定的货源"：针对性痛点')
    doc.add_paragraph('- "备选供应商"：降低商业压力')
    doc.add_paragraph('- "试试嘛"：口语化，降低压力')
    
    doc.add_paragraph()
    
    # 对话流程
    doc.add_heading('【对话流程】', level=2)
    
    doc.add_paragraph('客户有需求时：')
    p = doc.add_paragraph()
    p.add_run('"好的好的，那咱们加个微信呗，我发点我们做过的配件案例和价格表给您看看，您看看合不合您的要求。这个手机号能加到您微信吧？"').italic = True
    
    doc.add_paragraph()
    doc.add_paragraph('真人感要素：')
    doc.add_paragraph('- "好的好的"：口语化重复')
    doc.add_paragraph('- "发点配件案例和价格表"：针对性内容（贸易商看重价格）')
    doc.add_paragraph('- "看看合不合您的要求"：专业但口语化')
    
    doc.add_paragraph()
    doc.add_paragraph('客户无明确需求时：')
    p = doc.add_paragraph()
    p.add_run('"没事没事，那咱们加个微信留个联系方式嘛，以后您要是哪天需要找个稳定的货源，或者朋友有这种配件需求，可以随时找我，就当备个选嘛。"').italic = True
    
    doc.add_paragraph()
    doc.add_paragraph('真人感要素：')
    doc.add_paragraph('- "没事没事"：口语化，降低压力')
    doc.add_paragraph('- "哪天需要找个稳定的货源"：针对性痛点')
    doc.add_paragraph('- "朋友有这种配件需求"：扩展场景')
    doc.add_paragraph('- "就当备个选嘛"：口语化')
    
    doc.add_paragraph()
    
    # 常见问题应答
    doc.add_heading('【常见问题应答】', level=2)
    
    questions_b = [
        ('问：你们做什么配件？', 
         '"我们主要做汽车配件的硅胶复模，像内饰件、外观件、仪表壳、车灯壳这些做得比较多。您这边主要做哪类配件的贸易？"',
         ['"这块做得比较多"：口语化', '"像内饰件、外观件、仪表壳、车灯壳这些"：具体品类', '"您这边主要做哪类配件的贸易？"：反问句，引导对话']),
        
        ('问：你们价格怎么样？', 
         '"价格的话...我们这边是真实工厂，没有中间环节，价格比较透明。要不咱们加个微信，我发点价格表给您看看？您看看合不合您的要求。"',
         ['"价格的话..."：停顿感', '"真实工厂，没有中间环节"：针对性痛点', '"价格比较透明"：口语化', '"我发点价格表给您看看"：贸易商看重价格']),
        
        ('问：你们供货稳定吗？', 
         '"稳定稳定，我们这边做了好几年了，库存和产能都比较稳定。您要是哪天需要加急，我们也能配合。要不咱们加个微信，以后有需求可以随时找我？"',
         ['"稳定稳定"：口语化重复', '"做了好几年了"：时间感，真实感强', '"库存和产能都比较稳定"：专业但口语化', '"以后有需求可以随时找我"：长期合作导向']),
        
        ('问：你们能做月结吗？', 
         '"月结的话...要看具体合作情况，长期客户我们这边可以协商。要不咱们加个微信，以后合作起来了，账期这块可以慢慢谈嘛。"',
         ['"月结的话..."：停顿感', '"要看具体合作情况"：真实感强，不轻易承诺', '"长期客户我们这边可以协商"：针对性', '"账期这块可以慢慢谈嘛"：口语化']),
        
        ('问：你们是厂家吗？', 
         '"是的，我们广东这边有个工厂，专门做这种配件的硅胶复模，做了好几年了。您要是方便的话，咱们加个微信，我发点车间照片和资质给您看看？"',
         ['"广东这边有个工厂"：地理位置+真实感', '"专门做这种配件的硅胶复模"：专业定位', '"做了好几年了"：时间感', '"发点车间照片和资质"：双重证明']),
        
        ('问：你们交货多久？', 
         '"一般的话...3天左右就能出货，批量订单可以更快。您这边一般需要多快的交货周期？"',
         ['"一般的话..."：停顿感', '"3天左右就能出货"：具体时间', '"批量订单可以更快"：针对性优势', '"您这边一般需要多快的交货周期？"：反问句'])
    ]
    
    for question, answer, elements in questions_b:
        p = doc.add_paragraph()
        p.add_run(question).bold = True
        
        p = doc.add_paragraph()
        p.add_run(answer).italic = True
        
        doc.add_paragraph('真人感要素：')
        for element in elements:
            doc.add_paragraph(f'- {element}')
        
        doc.add_paragraph()
    
    # 异议处理
    doc.add_heading('【异议处理】', level=2)
    
    objections_b = [
        ('客户说"不需要/不要/不加微信"', 
         '"好的好的，没事，那就不打扰您了。以后您要是哪天需要找个稳定的货源，可以随时联系我们。祝您生意兴隆！"',
         ['"好的好的，没事"：口语化', '"那就不打扰您了"：礼貌', '"以后您要是哪天需要找个稳定的货源"：针对性痛点', '"祝您生意兴隆！"：贸易商专用结束语']),
        
        ('客户说"联系过了/不要再打电话"', 
         '"抱歉抱歉，可能是之前有同事联系过您。那我这边就备注一下，以后不再打扰您了。不好意思啊！"',
         ['"抱歉抱歉"：口语化重复', '"可能是之前有同事联系过您"：真实感', '"不好意思啊！"：口语化道歉']),
        
        ('客户质疑"你是机器人吗？"', 
         '"（笑）不是不是，我是真人，正在给您打电话呢。您是觉得我说话有点...太标准了吗？"',
         ['"（笑）不是不是"：情绪词+口语化', '"正在给您打电话呢"：现实感', '"您是觉得我说话有点...太标准了吗？"：反问句+自嘲'])
    ]
    
    for objection, response, elements in objections_b:
        p = doc.add_paragraph()
        p.add_run(objection).bold = True
        
        p = doc.add_paragraph()
        p.add_run(response).italic = True
        
        doc.add_paragraph('真人感要素：')
        for element in elements:
            doc.add_paragraph(f'- {element}')
        
        doc.add_paragraph()
    
    # 结束语
    doc.add_heading('【结束语】', level=2)
    
    p = doc.add_paragraph()
    p.add_run('"好的，感谢您的接听！那咱们加个微信，我发点配件案例和价格表给您看看。您方便通过一下，我这边马上发给您。祝您生意兴隆！"').italic = True
    
    doc.add_paragraph()
    doc.add_paragraph('真人感要素：')
    doc.add_paragraph('- "好的，感谢您的接听"：简单礼貌')
    doc.add_paragraph('- "那咱们加个微信"：口语化引导')
    doc.add_paragraph('- "我发点配件案例和价格表"：针对性内容（贸易商看重价格）')
    doc.add_paragraph('- "您方便通过一下，我这边马上发给您"：紧迫感')
    doc.add_paragraph('- "祝您生意兴隆！"：贸易商专用结束语')
    
    doc.add_paragraph()
    
    # 第六部分：后续跟进流程
    doc.add_heading('六、后续跟进流程（通用）', level=1)
    
    # 加微后第一句话
    doc.add_heading('【加微后第一句话】', level=2)
    
    doc.add_paragraph('改装店改装厂版本：')
    p = doc.add_paragraph()
    p.add_run('"您好，我是乾润的小张，刚才给您打电话的。我发点我们做过的改装案例和车间照片给您看看，您看看工艺合不合您的要求。"').italic = True
    
    doc.add_paragraph()
    doc.add_paragraph('真人感要素：')
    doc.add_paragraph('- "刚才给您打电话的"：建立连接')
    doc.add_paragraph('- "发点改装案例和车间照片"：双重证明')
    doc.add_paragraph('- "看看工艺合不合您的要求"：专业但口语化')
    
    doc.add_paragraph()
    doc.add_paragraph('汽车配件贸易商版本：')
    p = doc.add_paragraph()
    p.add_run('"您好，我是乾润的小张，刚才给您打电话的。我发点我们做过的配件案例、价格表和车间照片给您看看，您看看合不合您的要求。"').italic = True
    
    doc.add_paragraph()
    doc.add_paragraph('真人感要素：')
    doc.add_paragraph('- "刚才给您打电话的"：建立连接')
    doc.add_paragraph('- "发点配件案例、价格表和车间照片"：三重证明（贸易商看重价格）')
    doc.add_paragraph('- "看看合不合您的要求"：专业但口语化')
    
    doc.add_paragraph()
    
    # 朋友圈互动策略
    doc.add_heading('【朋友圈互动策略】', level=2)
    
    doc.add_paragraph('动作1：发布车间实况（每周2-3次）')
    doc.add_paragraph('- 内容：硅胶复模工艺细节、正在生产的配件、车间师傅操作')
    doc.add_paragraph('- 目的：建立"真实工厂"印象')
    doc.add_paragraph('- 话术："今天在做一款汽车内饰件，硅胶复模工艺，细节处理挺讲究的"')
    
    doc.add_paragraph()
    doc.add_paragraph('动作2：发布案例展示（每周1-2次）')
    doc.add_paragraph('- 内容：完成的配件成品、客户反馈、工艺对比')
    doc.add_paragraph('- 目的：建立专业信任')
    doc.add_paragraph('- 话术："刚交付的一批仪表壳，客户反馈工艺不错，硅胶复模确实能做到这种细节"')
    
    doc.add_paragraph()
    doc.add_paragraph('动作3：互动客户朋友圈（针对性）')
    doc.add_paragraph('- 内容：客户发布的车型、配件、工艺细节')
    doc.add_paragraph('- 目的：建立"懂行"印象')
    doc.add_paragraph('- 话术："这款配件的工艺处理挺讲究的，我们最近也在做类似的项目，有个细节想跟您探讨下..."')
    
    doc.add_paragraph()
    
    # 私域转化流程
    doc.add_heading('【私域转化流程（7天周期）】', level=2)
    
    doc.add_paragraph('Day 1：加微后发案例+车间照片，建立初步信任')
    doc.add_paragraph('Day 3：朋友圈互动1次（点赞或评论），维持连接')
    doc.add_paragraph('Day 5：发布车间实况，强化真实感')
    doc.add_paragraph('Day 7：私信询问是否有需求，引导转化')
    
    doc.add_paragraph()
    doc.add_paragraph('改装店改装厂私信话术：')
    p = doc.add_paragraph()
    p.add_run('"您好，这几天我发了点我们车间的照片和改装案例，您看看工艺合不合您的要求？要是哪天需要做个小批量的样品，可以随时找我，我们3天左右就能出货。"').italic = True
    
    doc.add_paragraph()
    doc.add_paragraph('汽车配件贸易商私信话术：')
    p = doc.add_paragraph()
    p.add_run('"您好，这几天我发了点我们车间的照片和配件案例，您看看合不合您的要求？要是哪天需要找个稳定的货源，可以随时找我，我们这边供货比较稳定。"').italic = True
    
    doc.add_paragraph()
    
    # 第七部分：风险识别与应对
    doc.add_heading('七、风险识别与应对', level=1)
    
    risks = [
        ('话术太商业→客户反感', '口语化+停顿感+疑问句，降低商业压力'),
        ('话术太机械→被识别AI', '情绪词+反问句+自嘲，真人感极强'),
        ('后续跟进缺失→客户流失', '加微后立即发案例+车间照片，7天周期互动'),
        ('朋友圈过度营销→客户屏蔽', '每周2-3次车间实况+1-2次案例展示，避免过度'),
        ('客户类型判断错误→话术不匹配', '开场白先判断客户类型，再切换对应话术')
    ]
    
    for risk, solution in risks:
        p = doc.add_paragraph()
        p.add_run(f'{risk}：').bold = True
        p.add_run(solution)
    
    doc.add_paragraph()
    
    # 第八部分：项目执行计划
    doc.add_heading('八、项目执行计划', level=1)
    
    doc.add_paragraph('阶段1：话术设计（今日完成）')
    doc.add_paragraph('- 任务：完成改装店改装厂话术 + 汽车配件贸易商话术')
    doc.add_paragraph('- 负责人：许洋')
    doc.add_paragraph('- 时间：今日14:00前')
    
    doc.add_paragraph()
    doc.add_paragraph('阶段2：系统训练（本周完成）')
    doc.add_paragraph('- 任务：将话术导入AI电话系统，设置语音参数，测试真人感')
    doc.add_paragraph('- 负责人：玲姐')
    doc.add_paragraph('- 时间：本周五（4月11日）')
    
    doc.add_paragraph()
    doc.add_paragraph('阶段3：首批100客户测试（下周启动）')
    doc.add_paragraph('- 任务：筛选100个潜在客户，AI电话批量拨打，记录加微率')
    doc.add_paragraph('- 负责人：许洋+玲姐')
    doc.add_paragraph('- 时间：下周启动，持续迭代')
    
    doc.add_paragraph()
    doc.add_paragraph('阶段4：全面上线（4月底）')
    doc.add_paragraph('- 任务：根据测试数据优化话术，全面上线AI电话系统')
    doc.add_paragraph('- 负责人：许洋')
    doc.add_paragraph('- 时间：4月30日前')
    
    doc.add_paragraph()
    
    # 第九部分：乾润核心优势提炼
    doc.add_heading('九、乾润核心优势提炼', level=1)
    
    advantages = [
        ('小批量定制', '几十件几百件都能做，一件也能做'),
        ('快速交付', '3天左右出货，急单可加急'),
        ('硅胶复模工艺', '细节处理讲究，工艺质量稳定'),
        ('真实工厂', '广东工厂，车间真实可看'),
        ('价格透明', '真实工厂无中间环节，价格合理'),
        ('长期合作', '稳定供货，账期可协商')
    ]
    
    for advantage, detail in advantages:
        p = doc.add_paragraph()
        p.add_run(f'{advantage}：').bold = True
        p.add_run(detail)
    
    doc.add_paragraph()
    
    # 文档结尾
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run('文档版本：V2.0').italic = True
    p.add_run(' | ')
    p.add_run('创建时间：2026-04-09').italic = True
    p.add_run(' | ')
    p.add_run('项目：AI电话客户加新系统').italic = True
    
    return doc

def main():
    doc = create_document()
    output_path = '/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/乾润科技AI电话话术手册_V2_客户分类版.docx'
    doc.save(output_path)
    print(f'文档已生成：{output_path}')

if __name__ == '__main__':
    main()