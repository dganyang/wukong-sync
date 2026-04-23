#!/usr/bin/env python3
"""生成2026年4月10日全公司工作计划.docx文档"""

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE

def create_work_plan():
    doc = Document()
    
    # 设置默认字体
    style = doc.styles['Normal']
    style.font.name = 'PingFang SC'
    style.font.size = Pt(14)
    
    # 标题
    title = doc.add_heading('乾润科技 - 2026年4月10日 全公司工作计划', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    subtitle = doc.add_paragraph('基于原子目标引擎 | 以终为始 · 原子拆解 · 注意力聚焦 · 复利闭环')
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # 分隔线
    doc.add_paragraph('—'.center(50))
    
    # ==================== 第一步：以终为始 ====================
    doc.add_heading('第一步：以终为始 - 目标全景图', level=1)
    
    doc.add_paragraph('2026年北极星：年收入1000万')
    doc.add_paragraph('Q2战略重心：新客户拓展破局、AI营销系统6月底上线、中大件占比突破60%')
    
    doc.add_paragraph()
    doc.add_paragraph('今日核心目标链路：')
    p = doc.add_paragraph()
    p.add_run('• 新客户拓展破局').bold = True
    p.add_run(' → 成都盈卡宋总样品接收与评估启动（许洋P0）')
    
    p = doc.add_paragraph()
    p.add_run('• 新客户拓展破局').bold = True
    p.add_run(' → 成都盈卡商务方案初稿完成（丁亚婷P0）')
    
    p = doc.add_paragraph()
    p.add_run('• 中大件占比突破60%').bold = True
    p.add_run(' → 菱形造型设计定稿（林伟峰P1）')
    
    p = doc.add_paragraph()
    p.add_run('• AI营销系统上线').bold = True
    p.add_run(' → 抖音/视频号账号IP重塑（玲姐P1）')
    
    doc.add_paragraph('—'.center(50))
    
    # ==================== 第二步：原子化拆解 ====================
    doc.add_heading('第二步：原子化拆解 - 今日原子事项清单', level=1)
    
    # 1. 林伟峰
    doc.add_heading('1. 林伟峰（项目/客户跟进/复购）', level=2)
    
    p = doc.add_paragraph()
    p.add_run('今日北极星：').bold = True
    p.add_run('菱形造型设计定稿 + 911项目推进 + 宝马Mini交付闭环')
    
    doc.add_heading('上午（专注设计，黄金时间09:00-12:00）', level=3)
    
    doc.add_paragraph('事项1：菱形造型图纸完成3版高度设计')
    doc.add_paragraph('时段：09:00-11:30（2.5小时）')
    doc.add_paragraph('具体行动：完成3版不同高度的菱形造型图纸设计，打印外观确认，标注修改意见')
    doc.add_paragraph('预期产出：3版图纸 + 外观确认单')
    doc.add_paragraph('协同：郭鹏程（技术确认）')
    doc.add_paragraph('关联目标：中大件占比突破60%')
    
    doc.add_paragraph('事项2：911门板喇叭方案整理')
    doc.add_paragraph('时段：11:30-12:00（0.5小时）')
    doc.add_paragraph('具体行动：整理方案文档，准备下午与客户确认')
    doc.add_paragraph('预期产出：方案文档草稿')
    doc.add_paragraph('协同：郭鹏程（方案支持）')
    doc.add_paragraph('关联目标：客户复购推进')
    
    doc.add_heading('下午（交付与沟通，14:00-17:00）', level=3)
    
    doc.add_paragraph('事项3：宝马Mini车灯贴片项目交付闭环')
    doc.add_paragraph('时段：14:00-15:00（1小时）')
    doc.add_paragraph('具体行动：检查成品质量，确认发货物流，通知客户发货信息')
    doc.add_paragraph('预期产出：发货完成 + 客户确认回复')
    doc.add_paragraph('协同：玲姐（物流）、许敏（仓库）')
    doc.add_paragraph('关联目标：客户满意度提升')
    
    doc.add_paragraph('事项4：911门板喇叭方案客户确认')
    doc.add_paragraph('时段：15:00-16:00（1小时）')
    doc.add_paragraph('具体行动：与客户确认技术参数，记录反馈意见')
    doc.add_paragraph('预期产出：方案确认记录')
    doc.add_paragraph('协同：郭鹏程（技术支持）')
    doc.add_paragraph('关联目标：客户复购推进')
    
    doc.add_paragraph('事项5：911仪表外观进度跟进')
    doc.add_paragraph('时段：16:00-16:30（0.5小时）')
    doc.add_paragraph('具体行动：检查生产进度，确认本周完工节点')
    doc.add_paragraph('预期产出：进度更新报告')
    doc.add_paragraph('协同：黄海健（生产跟进）')
    doc.add_paragraph('关联目标：项目交付保障')
    
    p = doc.add_paragraph()
    p.add_run('今日工时：').bold = True
    p.add_run('5.5小时（上午3h + 下午2.5h）')
    
    doc.add_paragraph('—'.center(30))
    
    # 2. 郭鹏程
    doc.add_heading('2. 郭鹏程（设计主管/报价评估）', level=2)
    
    p = doc.add_paragraph()
    p.add_run('今日北极星：').bold = True
    p.add_run('菱形造型技术定案 + 成都盈卡技术方案 + CLS项目准备')
    
    doc.add_heading('上午（技术攻坚，09:00-12:00）', level=3)
    
    doc.add_paragraph('事项1：菱形造型技术可行性定案')
    doc.add_paragraph('时段：09:00-11:00（2小时）')
    doc.add_paragraph('具体行动：审核林伟峰提交的3版图纸，评估打印后外观修改工艺，确定最终技术方案')
    doc.add_paragraph('预期产出：技术定案报告')
    doc.add_paragraph('协同：林伟峰（图纸对接）、黄海健（工艺支持）')
    doc.add_paragraph('关联目标：中大件占比突破60%')
    
    doc.add_paragraph('事项2：成都盈卡大G项目技术方案框架')
    doc.add_paragraph('时段：11:00-12:00（1小时）')
    doc.add_paragraph('具体行动：整理大G老改新项目资料，准备原厂件复制技术方案框架，预判不锈钢拉丝工艺难点')
    doc.add_paragraph('预期产出：技术方案框架文档')
    doc.add_paragraph('协同：丁亚婷（商务方案协同）')
    doc.add_paragraph('关联目标：新客户拓展破局')
    
    doc.add_heading('下午（方案确认与准备，14:00-17:00）', level=3)
    
    doc.add_paragraph('事项3：911门板喇叭方案技术支持')
    doc.add_paragraph('时段：14:00-15:00（1小时）')
    doc.add_paragraph('具体行动：配合林伟峰完成方案确认，提供技术参数支持')
    doc.add_paragraph('预期产出：技术参数确认单')
    doc.add_paragraph('协同：林伟峰（方案确认）')
    doc.add_paragraph('关联目标：客户复购推进')
    
    doc.add_paragraph('事项4：CLS门板饰板外观确认准备')
    doc.add_paragraph('时段：15:00-16:00（1小时）')
    doc.add_paragraph('具体行动：整理CLS项目资料，准备外观确认清单')
    doc.add_paragraph('预期产出：确认清单')
    doc.add_paragraph('协同：林伟峰（本周内确认）')
    doc.add_paragraph('关联目标：项目交付保障')
    
    p = doc.add_paragraph()
    p.add_run('今日工时：').bold = True
    p.add_run('5小时（上午3h + 下午2h）')
    
    doc.add_paragraph('—'.center(30))
    
    # 3. 黄海健
    doc.add_heading('3. 黄海健（工程部+手工部主管）', level=2)
    
    p = doc.add_paragraph()
    p.add_run('今日北极星：').bold = True
    p.add_run('面具治具生产推进 + 911仪表进度保障 + 工艺优化')
    
    doc.add_heading('上午（生产跟进，09:00-12:00）', level=3)
    
    doc.add_paragraph('事项1：面具治具第一款生产验收')
    doc.add_paragraph('时段：09:00-10:30（1.5小时）')
    doc.add_paragraph('具体行动：检查第一款面具治具生产质量，确认第二款治具本周完工计划')
    doc.add_paragraph('预期产出：生产验收报告')
    doc.add_paragraph('协同：玲姐（生产调度）')
    doc.add_paragraph('关联目标：项目交付保障')
    
    doc.add_paragraph('事项2：911仪表生产进度检查')
    doc.add_paragraph('时段：10:30-12:00（1.5小时）')
    doc.add_paragraph('具体行动：检查生产进度，确认本周完工时间节点，记录生产问题')
    doc.add_paragraph('预期产出：进度更新报告')
    doc.add_paragraph('协同：林伟峰（进度同步）')
    doc.add_paragraph('关联目标：客户复购推进')
    
    doc.add_heading('下午（工艺支持，14:00-17:00）', level=3)
    
    doc.add_paragraph('事项3：菱形造型外观修改工艺优化')
    doc.add_paragraph('时段：14:00-16:00（2小时）')
    doc.add_paragraph('具体行动：协助解决打印后外观修改工艺问题，提供工艺优化建议，测试修改方案')
    doc.add_paragraph('预期产出：工艺优化方案')
    doc.add_paragraph('协同：郭鹏程（技术支持）、林伟峰（设计对接）')
    doc.add_paragraph('关联目标：中大件占比突破60%')
    
    p = doc.add_paragraph()
    p.add_run('今日工时：').bold = True
    p.add_run('5小时（上午3h + 下午2h）')
    
    doc.add_paragraph('—'.center(30))
    
    # 4. 丁亚婷
    doc.add_heading('4. 丁亚婷（外协/报价）', level=2)
    
    p = doc.add_paragraph()
    p.add_run('今日北极星：').bold = True
    run = p.add_run('成都盈卡商务方案初稿完成（P0核心事项）')
    run.bold = True
    run.font.color.rgb = RGBColor(255, 0, 0)
    
    doc.add_heading('上午（商务攻坚，09:00-12:00）', level=3)
    
    p = doc.add_paragraph()
    p.add_run('事项1：成都盈卡商务方案起草完成【P0】').bold = True
    doc.add_paragraph('时段：09:00-12:00（3小时）')
    doc.add_paragraph('具体行动：起草定制化商务方案，进行市场对标分析，整理合作模式选项（试单切入/长期合作/项目制）')
    doc.add_paragraph('预期产出：商务方案初稿（含报价策略、合作条款、交付周期）')
    doc.add_paragraph('协同：许洋（客户信息支持）、郭鹏程（技术方案协同）')
    p = doc.add_paragraph()
    p.add_run('关联目标：新客户拓展破局（核心原子事项）').bold = True
    
    doc.add_heading('下午（外协跟进，14:00-17:00）', level=3)
    
    doc.add_paragraph('事项2：外协订单进度跟进')
    doc.add_paragraph('时段：14:00-15:30（1.5小时）')
    doc.add_paragraph('具体行动：跟进在制外协订单进度，确认今日到货计划，处理质量问题反馈')
    doc.add_paragraph('预期产出：外协进度表')
    doc.add_paragraph('协同：玲姐（生产调度）、黄海健（质量验收）')
    doc.add_paragraph('关联目标：供应链稳定性')
    
    doc.add_paragraph('事项3：报价支持响应')
    doc.add_paragraph('时段：15:30-17:00（1.5小时）')
    doc.add_paragraph('具体行动：响应业务部报价需求，更新报价单模板，维护供应商价格表')
    doc.add_paragraph('预期产出：报价单更新')
    doc.add_paragraph('协同：郭鹏程（技术参数确认）')
    doc.add_paragraph('关联目标：报价效率提升')
    
    p = doc.add_paragraph()
    p.add_run('今日工时：').bold = True
    p.add_run('6小时（上午3h + 下午3h）')
    
    doc.add_paragraph('—'.center(30))
    
    # 5. 玲姐
    doc.add_heading('5. 玲姐（财务/生产调度）', level=2)
    
    p = doc.add_paragraph()
    p.add_run('今日北极星：').bold = True
    run = p.add_run('抖音/视频号账号IP重塑完成（P1关键前置）')
    run.bold = True
    run.font.color.rgb = RGBColor(0, 128, 0)
    
    doc.add_heading('上午（账号运营，09:00-12:00）', level=3)
    
    p = doc.add_paragraph()
    p.add_run('事项1：抖音和视频号账号IP重塑【P1】').bold = True
    doc.add_paragraph('时段：09:00-12:00（3小时）')
    doc.add_paragraph('具体行动：清空历史低质内容，规划主页内容定位（专业技术展示+车间实况），设计IP标签体系')
    doc.add_paragraph('预期产出：账号主页重塑完成，内容定位确定')
    doc.add_paragraph('协同：许洋（IP定位确认）')
    p = doc.add_paragraph()
    p.add_run('关联目标：AI营销系统上线（关键前置条件）').bold = True
    
    doc.add_heading('下午（生产调度与财务，14:00-17:00）', level=3)
    
    doc.add_paragraph('事项2：生产调度与财务处理')
    doc.add_paragraph('时段：14:00-16:00（2小时）')
    doc.add_paragraph('具体行动：确认今日生产排期，处理外协订单付款事宜，核对昨日出货单据')
    doc.add_paragraph('预期产出：生产排期表 + 财务单据')
    doc.add_paragraph('协同：黄海健（车间产能）、丁亚婷（外协到货）')
    doc.add_paragraph('关联目标：运营稳定性')
    
    doc.add_paragraph('事项3：车间日常检查')
    doc.add_paragraph('时段：16:00-17:00（1小时）')
    doc.add_paragraph('具体行动：检查车间生产状态，确认物料库存')
    doc.add_paragraph('预期产出：车间状态报告')
    doc.add_paragraph('协同：许敏（仓库盘点）')
    doc.add_paragraph('关联目标：生产保障')
    
    p = doc.add_paragraph()
    p.add_run('今日工时：').bold = True
    p.add_run('6小时（上午3h + 下午3h）')
    
    doc.add_paragraph('—'.center(30))
    
    # 6. 许洋
    doc.add_heading('6. 许洋（CEO/大客户/Clawbot）', level=2)
    
    p = doc.add_paragraph()
    p.add_run('今日北极星：').bold = True
    run = p.add_run('成都盈卡样品闭环（P0） + AI系统训练推进 + 新客户攻坚')
    run.bold = True
    
    doc.add_heading('上午（客户攻坚，09:00-12:00）', level=3)
    
    p = doc.add_paragraph()
    p.add_run('事项1：成都盈卡宋总样品接收与评估启动【P0】').bold = True
    doc.add_paragraph('时段：09:00-11:00（2小时）')
    doc.add_paragraph('具体行动：跟进样品物流状态，确认到货时间，安排样品接收，启动技术评估流程')
    doc.add_paragraph('预期产出：样品接收确认 + 技术评估启动')
    doc.add_paragraph('协同：丁亚婷（商务方案协同）、郭鹏程（技术评估）')
    p = doc.add_paragraph()
    p.add_run('关联目标：新客户拓展破局（北极星事项）').bold = True
    
    doc.add_paragraph('事项2：朋友圈"懂行式"互动建立技术信任')
    doc.add_paragraph('时段：11:00-12:00（1小时）')
    doc.add_paragraph('具体行动：分析宋总朋友圈动态，准备技术型互动内容，发送专业评论建立信任')
    doc.add_paragraph('预期产出：互动记录 + 信任建立进展')
    doc.add_paragraph('协同：无')
    doc.add_paragraph('关联目标：客户关系深化')
    
    doc.add_heading('下午（AI系统推进，14:00-17:00）', level=3)
    
    doc.add_paragraph('事项3：AI获客系统训练进度监督')
    doc.add_paragraph('时段：14:00-16:00（2小时）')
    doc.add_paragraph('具体行动：检查总编剧模块训练进度，确认剪辑师素材准备情况，验证微信客服话术训练质量')
    doc.add_paragraph('预期产出：训练进度报告 + 问题清单')
    doc.add_paragraph('协同：玲姐（账号运营协同）')
    doc.add_paragraph('关联目标：AI营销系统上线（核心推进）')
    
    doc.add_paragraph('事项4：日本陈小姐来访行程确认')
    doc.add_paragraph('时段：16:00-16:30（0.5小时）')
    doc.add_paragraph('具体行动：确认4月底至5月初来访时间，准备接待方案框架')
    doc.add_paragraph('预期产出：接待方案框架')
    doc.add_paragraph('协同：许敏（行政支持）')
    doc.add_paragraph('关联目标：新客户拓展破局')
    
    doc.add_paragraph('事项5：北京盛世汽车需求对接')
    doc.add_paragraph('时段：16:30-17:00（0.5小时）')
    doc.add_paragraph('具体行动：跟进电镀挂档头需求，确认技术参数，准备报价资料')
    doc.add_paragraph('预期产出：需求确认记录')
    doc.add_paragraph('协同：郭鹏程（技术评估）')
    doc.add_paragraph('关联目标：新客户拓展破局')
    
    p = doc.add_paragraph()
    p.add_run('今日工时：').bold = True
    p.add_run('6小时（上午3h + 下午3h）')
    
    doc.add_paragraph('—'.center(30))
    
    # 7. 许敏
    doc.add_heading('7. 许敏（人事/行政/仓库）', level=2)
    
    p = doc.add_paragraph()
    p.add_run('今日北极星：').bold = True
    p.add_run('样品接收准备 + 仓库盘点闭环 + 人事日常')
    
    doc.add_heading('上午（仓库管理，09:00-12:00）', level=3)
    
    doc.add_paragraph('事项1：仓库物料盘点')
    doc.add_paragraph('时段：09:00-11:00（2小时）')
    doc.add_paragraph('具体行动：检查样品库存状态，盘点原材料库存，更新库存台账')
    doc.add_paragraph('预期产出：库存盘点表')
    doc.add_paragraph('协同：林伟峰（样品库存确认）')
    doc.add_paragraph('关联目标：运营保障')
    
    doc.add_paragraph('事项2：成都盈卡样品接收准备')
    doc.add_paragraph('时段：11:00-12:00（1小时）')
    doc.add_paragraph('具体行动：准备样品接收区域，确认发放流程，准备归档标签')
    doc.add_paragraph('预期产出：接收流程准备完成')
    doc.add_paragraph('协同：玲姐（生产调度）、许洋（样品接收）')
    doc.add_paragraph('关联目标：新客户拓展破局（支持事项）')
    
    doc.add_heading('下午（人事行政，14:00-17:00）', level=3)
    
    doc.add_paragraph('事项3：人事考勤管理')
    doc.add_paragraph('时段：14:00-15:30（1.5小时）')
    doc.add_paragraph('具体行动：处理日常考勤事务，更新考勤记录，处理请假审批')
    doc.add_paragraph('预期产出：考勤记录更新')
    doc.add_paragraph('协同：玲姐（人事协同）')
    doc.add_paragraph('关联目标：团队管理')
    
    doc.add_paragraph('事项4：行政支持响应')
    doc.add_paragraph('时段：15:30-17:00（1.5小时）')
    doc.add_paragraph('具体行动：响应各部门行政需求，处理临时事务')
    doc.add_paragraph('预期产出：行政支持完成')
    doc.add_paragraph('协同：全团队')
    doc.add_paragraph('关联目标：运营保障')
    
    p = doc.add_paragraph()
    p.add_run('今日工时：').bold = True
    p.add_run('6小时（上午3h + 下午3h）')
    
    doc.add_paragraph('—'.center(50))
    
    # ==================== 第三步：注意力聚焦 ====================
    doc.add_heading('第三步：注意力聚焦 - 今日高杠杆事项', level=1)
    
    p = doc.add_paragraph()
    p.add_run('今日北极星事项（必须完成）：').bold = True
    
    doc.add_paragraph('P0 | 成都盈卡样品接收与评估启动 | 许洋 | 上午09:00-11:00 | 新客户拓展破局')
    doc.add_paragraph('P0 | 成都盈卡商务方案初稿完成 | 丁亚婷 | 上午09:00-12:00 | 新客户拓展破局')
    doc.add_paragraph('P1 | 菱形造型图纸完成3版设计 | 林伟峰 | 上午09:00-11:30 | 中大件占比突破60%')
    doc.add_paragraph('P1 | 菱形造型技术可行性定案 | 郭鹏程 | 上午09:00-11:00 | 中大件占比突破60%')
    doc.add_paragraph('P1 | 抖音/视频号账号IP重塑 | 玲姐 | 上午09:00-12:00 | AI营销系统上线')
    
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run('注意力分配原则：').bold = True
    doc.add_paragraph('• 上午黄金时间（09:00-12:00）全部用于高杠杆的创造性工作')
    doc.add_paragraph('• 下午用于沟通协调、交付跟进等事务性工作')
    doc.add_paragraph('• 每人每日工时控制在5-6小时，留出缓冲时间')
    
    doc.add_paragraph('—'.center(50))
    
    # ==================== 第四步：复利闭环 ====================
    doc.add_heading('第四步：复利闭环 - 今日协同关键节点', level=1)
    
    p = doc.add_paragraph()
    p.add_run('上午协同：').bold = True
    doc.add_paragraph('• 林伟峰 ↔ 郭鹏程：菱形造型设计技术确认（09:00-12:00）')
    doc.add_paragraph('• 丁亚婷 ↔ 许洋：成都盈卡商务方案协同（09:00-12:00）')
    doc.add_paragraph('• 许敏 ↔ 许洋：样品接收准备协同（11:00-12:00）')
    
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run('下午协同：').bold = True
    doc.add_paragraph('• 林伟峰 ↔ 玲姐/许敏：宝马Mini交付发货（14:00-15:00）')
    doc.add_paragraph('• 郭鹏程 ↔ 林伟峰：911门板喇叭方案确认（14:00-15:00）')
    doc.add_paragraph('• 许洋 ↔ 玲姐：AI系统训练进度同步（14:00-16:00）')
    
    doc.add_paragraph('—'.center(50))
    
    # ==================== 今日任务汇总 ====================
    doc.add_heading('今日任务汇总统计', level=1)
    
    doc.add_paragraph('林伟峰 | 上午3h | 下午2.5h | 合计5.5h | 北极星：菱形造型设计、911项目推进')
    doc.add_paragraph('郭鹏程 | 上午3h | 下午2h | 合计5h | 北极星：菱形造型定案、成都盈卡技术方案')
    doc.add_paragraph('黄海健 | 上午3h | 下午2h | 合计5h | 北极星：面具治具验收、工艺优化')
    doc.add_paragraph('丁亚婷 | 上午3h | 下午3h | 合计6h | 北极星：成都盈卡商务方案（P0）')
    doc.add_paragraph('玲姐 | 上午3h | 下午3h | 合计6h | 北极星：账号IP重塑（P1）')
    doc.add_paragraph('许洋 | 上午3h | 下午3h | 合计6h | 北极星：成都盈卡样品闭环（P0）')
    doc.add_paragraph('许敏 | 上午3h | 下午3h | 合计6h | 北极星：样品接收准备、仓库盘点')
    
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run('团队总工时：').bold = True
    p.add_run('39.5小时')
    
    p = doc.add_paragraph()
    p.add_run('人均工时：').bold = True
    p.add_run('5.6小时（合理范围5-6小时）')
    
    doc.add_paragraph('—'.center(50))
    
    # ==================== 今日待确认事项 ====================
    doc.add_heading('今日待确认事项', level=1)
    
    doc.add_paragraph('1. 成都盈卡样品具体到货时间？（许洋 → 物流方）')
    doc.add_paragraph('2. 菱形造型3版图纸是否全部完成？（林伟峰 → 郭鹏程确认）')
    doc.add_paragraph('3. 抖音/视频号账号清理是否完成？（玲姐 → 许洋确认）')
    doc.add_paragraph('4. AI获客系统训练进度是否符合预期？（许洋 → 系统检查）')
    
    doc.add_paragraph('—'.center(50))
    
    # 使用说明
    doc.add_heading('使用说明', level=1)
    doc.add_paragraph('• 每个成员的事项按上午/下午清晰划分')
    doc.add_paragraph('• 每项任务标注具体时段和工时，方便自我管理')
    doc.add_paragraph('• 协同事项明确对接人，提高沟通效率')
    doc.add_paragraph('• 支持手机端钉钉/WPS编辑')
    doc.add_paragraph('• P0事项为今日必须完成的核心事项')
    
    # 保存文档
    doc.save('/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/2026-04-10_全公司工作计划_原子目标引擎版.docx')
    print('文档已生成：2026-04-10_全公司工作计划_原子目标引擎版.docx')

if __name__ == '__main__':
    create_work_plan()