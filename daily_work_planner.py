#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
每日工作智能分配系统
====================

功能：
1. 基于项目目标和任务状态生成每日工作计划
2. 考虑协同性、重要性、时间规划和问题预判
3. 生成可优化后分发的文档格式
4. 支持钉钉待办创建和消息推送

使用方式：
    python3 daily_work_planner.py [--date YYYY-MM-DD] [--dry-run]
"""

import json
import sys
import os
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import subprocess


# ==================== 配置区域 ====================

# 团队成员信息（可根据实际情况调整）
TEAM_MEMBERS = {
    "许洋": {
        "role": "项目经理",
        "skills": ["项目管理", "客户沟通", "战略决策"],
        "max_daily_tasks": 5,
        "priority_focus": "高优先级任务和关键决策"
    },
    "郭鹏程": {
        "role": "技术负责人",
        "skills": ["3D设计", "工艺评审", "技术指导"],
        "max_daily_tasks": 4,
        "priority_focus": "技术方案和设计评审"
    },
    "汪修超": {
        "role": "生产主管",
        "skills": ["生产管理", "质量控制", "进度跟踪"],
        "max_daily_tasks": 6,
        "priority_focus": "生产进度和质量把控"
    },
    "黄海健": {
        "role": "模具师傅",
        "skills": ["模具制作", "设备操作", "工艺优化"],
        "max_daily_tasks": 5,
        "priority_focus": "模具加工和设备维护"
    },
    "林伟峰": {
        "role": "质量检验",
        "skills": ["质量检测", "标准制定", "问题排查"],
        "max_daily_tasks": 5,
        "priority_focus": "产品质量和检验标准"
    },
    "杨楠": {
        "role": "市场营销",
        "skills": ["客户开发", "抖音运营", "展会策划"],
        "max_daily_tasks": 6,
        "priority_focus": "新客户拓展和品牌推广"
    },
    "丁亚婷": {
        "role": "商务助理",
        "skills": ["报价核算", "合同管理", "客户跟进"],
        "max_daily_tasks": 7,
        "priority_focus": "报价单处理和客户对接"
    },
    "许敏": {
        "role": "行政财务",
        "skills": ["财务管理", "行政协调", "数据统计"],
        "max_daily_tasks": 6,
        "priority_focus": "财务流程和行政支持"
    },
    "玲姐": {
        "role": "供应链管理",
        "skills": ["采购管理", "供应商协调", "库存控制"],
        "max_daily_tasks": 5,
        "priority_focus": "物料采购和供应链优化"
    }
}

# 项目目标定义
PROJECT_GOALS = {
    "保时捷911项目": {
        "goal": "30天内完成内饰升级项目交付",
        "deadline": "2026-04-30",
        "budget": 100000,
        "priority": "P0",
        "key_milestones": [
            "设计确认", "模具制作", "试模验证", "批量生产", "质量检验", "交付"
        ]
    },
    "Q2战略目标": {
        "goal": "新客户拓展破局，AI营销系统上线",
        "deadline": "2026-06-30",
        "priority": "P1",
        "key_metrics": [
            "新客户增长30%", "中大件占比突破60%", "AI营销系统上线"
        ]
    }
}

# 任务依赖关系模板
TASK_DEPENDENCIES = {
    "设计阶段": ["3D建模", "DFM评审", "设计确认"],
    "模具阶段": ["BOM拆分", "材料采购", "模具加工", "试模"],
    "生产阶段": ["首件检验", "批量生产", "过程质检", "最终检验"],
    "交付阶段": ["包装", "物流安排", "客户验收"]
}


# ==================== 核心功能类 ====================

class DailyWorkPlanner:
    """每日工作智能分配器"""
    
    def __init__(self, target_date: str = None):
        self.target_date = target_date or datetime.now().strftime("%Y-%m-%d")
        self.work_plan = {}
        self.risk_warnings = []
        self.collaboration_points = []
        
    def generate_plan(self) -> Dict:
        """生成完整的每日工作计划"""
        print(f"\n{'='*60}")
        print(f"📅 生成 {self.target_date} 每日工作计划")
        print(f"{'='*60}\n")
        
        # Step 1: 分析当前项目状态
        project_status = self.analyze_project_status()
        
        # Step 2: 识别今日关键任务
        today_tasks = self.identify_critical_tasks(project_status)
        
        # Step 3: 智能分配给团队成员
        assignments = self.smart_assign_tasks(today_tasks)
        
        # Step 4: 分析协同点和风险
        collaboration_analysis = self.analyze_collaboration(assignments)
        risk_analysis = self.identify_risks(assignments)
        
        # Step 5: 生成完整计划文档
        plan_document = self.format_plan_document(
            assignments, collaboration_analysis, risk_analysis
        )
        
        return {
            "date": self.target_date,
            "assignments": assignments,
            "collaboration": collaboration_analysis,
            "risks": risk_analysis,
            "document": plan_document
        }
    
    def analyze_project_status(self) -> Dict:
        """分析当前项目状态（模拟数据，实际应从钉钉AI表格读取）"""
        print("📊 分析项目状态...")
        
        # TODO: 实际实现时调用 dws aitable 命令获取实时数据
        status = {
            "保时捷911项目": {
                "progress": 45,  # 百分比
                "current_phase": "模具制作",
                "overdue_tasks": 2,
                "critical_path": ["模具加工", "试模验证"],
                "blocked_by": ["材料到货延迟"]
            },
            "Q2营销计划": {
                "progress": 30,
                "current_phase": "内容策划",
                "overdue_tasks": 0,
                "next_milestone": "抖音账号搭建"
            }
        }
        
        print(f"   ✅ 保时捷911项目进度: {status['保时捷911项目']['progress']}%")
        print(f"   ⚠️  逾期任务: {status['保时捷911项目']['overdue_tasks']} 项")
        
        return status
    
    def identify_critical_tasks(self, project_status: Dict) -> List[Dict]:
        """识别今日关键任务"""
        print("\n🎯 识别今日关键任务...")
        
        tasks = []
        
        # 基于项目状态生成任务
        if project_status["保时捷911项目"]["current_phase"] == "模具制作":
            tasks.extend([
                {
                    "task": "完成PRS-911主模具CNC精加工",
                    "assignee": "黄海健",
                    "priority": "P0",
                    "estimated_hours": 6,
                    "dependency": "BOM确认",
                    "importance": "关键路径任务，直接影响项目交付",
                    "collaboration_with": ["郭鹏程"],
                    "potential_issues": ["刀具磨损导致精度偏差"],
                    "solution": "每2小时检测一次尺寸，准备备用刀具"
                },
                {
                    "task": "审核模具设计方案V2版",
                    "assignee": "郭鹏程",
                    "priority": "P0",
                    "estimated_hours": 3,
                    "dependency": "无",
                    "importance": "确保设计符合工艺要求，避免返工",
                    "collaboration_with": ["许洋", "黄海健"],
                    "potential_issues": ["设计细节需要现场确认"],
                    "solution": "下午14:00现场会议讨论"
                },
                {
                    "task": "采购硅胶材料（ Shore A 30硬度）",
                    "assignee": "玲姐",
                    "priority": "P1",
                    "estimated_hours": 2,
                    "dependency": "BOM清单确认",
                    "importance": "材料到货影响后续生产进度",
                    "collaboration_with": ["汪修超"],
                    "potential_issues": ["供应商库存不足"],
                    "solution": "联系2家备选供应商，确保明日到货"
                },
                {
                    "task": "更新项目甘特图并同步团队",
                    "assignee": "许洋",
                    "priority": "P1",
                    "estimated_hours": 1,
                    "dependency": "各成员进度汇报",
                    "importance": "确保团队对齐项目进度",
                    "collaboration_with": ["全体成员"],
                    "potential_issues": ["部分成员未及时更新状态"],
                    "solution": "上午10:00站会收集进度"
                },
                {
                    "task": "拍摄抖音视频：保时捷911项目进展",
                    "assignee": "杨楠",
                    "priority": "P2",
                    "estimated_hours": 3,
                    "dependency": "模具半成品完成",
                    "importance": "品牌曝光和客户引流",
                    "collaboration_with": ["许洋"],
                    "potential_issues": ["视频素材不够吸引人"],
                    "solution": "突出技术难点和解决方案，增加专业感"
                }
            ])
        
        # Q2战略任务
        tasks.extend([
            {
                "task": "整理潜在客户名单（目标50家）",
                "assignee": "丁亚婷",
                "priority": "P1",
                "estimated_hours": 4,
                "dependency": "无",
                "importance": "支撑Q2新客户增长目标",
                "collaboration_with": ["杨楠"],
                "potential_issues": ["数据来源有限"],
                "solution": "结合展会名录+抖音粉丝+行业数据库"
            },
            {
                "task": "核算上周报价单利润率",
                "assignee": "许敏",
                "priority": "P2",
                "estimated_hours": 2,
                "dependency": "报价单归档完成",
                "importance": "监控项目盈利能力",
                "collaboration_with": ["丁亚婷"],
                "potential_issues": ["部分报价缺少成本明细"],
                "solution": "标记缺失项，明日补充"
            }
        ])
        
        print(f"   ✅ 识别到 {len(tasks)} 项关键任务")
        return tasks
    
    def smart_assign_tasks(self, tasks: List[Dict]) -> Dict[str, List[Dict]]:
        """智能分配任务给团队成员"""
        print("\n👥 智能分配任务...")
        
        assignments = {member: [] for member in TEAM_MEMBERS.keys()}
        
        for task in tasks:
            assignee = task["assignee"]
            if assignee in assignments:
                # 检查工作负载
                current_load = len(assignments[assignee])
                max_load = TEAM_MEMBERS[assignee]["max_daily_tasks"]
                
                if current_load < max_load:
                    assignments[assignee].append(task)
                    print(f"   ✓ {assignee}: {task['task'][:30]}...")
                else:
                    print(f"   ⚠️  {assignee} 工作负载已满，任务需重新分配")
                    # TODO: 实现负载均衡算法
            else:
                print(f"   ❌ 未找到成员: {assignee}")
        
        # 统计分配情况
        total_assigned = sum(len(v) for v in assignments.values())
        print(f"\n   📊 共分配 {total_assigned} 项任务给 {len([k for k,v in assignments.items() if v])} 位成员")
        
        return assignments
    
    def analyze_collaboration(self, assignments: Dict) -> List[Dict]:
        """分析协同点"""
        print("\n🤝 分析协同点...")
        
        collaborations = []
        
        # 识别需要协作的任务对
        for member, tasks in assignments.items():
            for task in tasks:
                if task.get("collaboration_with"):
                    for collaborator in task["collaboration_with"]:
                        collab_point = {
                            "primary": member,
                            "secondary": collaborator,
                            "task": task["task"],
                            "type": "技术支持" if "设计" in task["task"] or "审核" in task["task"] else "进度同步",
                            "suggested_time": "14:00-15:00" if "现场" in task.get("solution", "") else "灵活安排"
                        }
                        collaborations.append(collab_point)
                        print(f"   🔗 {member} ↔ {collaborator}: {task['task'][:25]}...")
        
        print(f"   ✅ 识别到 {len(collaborations)} 个协同点")
        return collaborations
    
    def identify_risks(self, assignments: Dict) -> List[Dict]:
        """识别风险和解决方案"""
        print("\n⚠️  识别潜在风险...")
        
        risks = []
        
        for member, tasks in assignments.items():
            for task in tasks:
                if task.get("potential_issues"):
                    risk = {
                        "task": task["task"],
                        "owner": member,
                        "issue": task["potential_issues"][0],
                        "severity": "高" if task["priority"] == "P0" else "中",
                        "solution": task.get("solution", "待制定"),
                        "escalation": "立即上报许洋" if task["priority"] == "P0" else "日报中说明"
                    }
                    risks.append(risk)
                    severity_icon = "🔴" if risk["severity"] == "高" else "🟡"
                    print(f"   {severity_icon} {risk['task'][:30]}... - {risk['issue']}")
        
        print(f"   ✅ 识别到 {len(risks)} 个潜在风险")
        return risks
    
    def format_plan_document(self, assignments: Dict, collaboration: List, risks: List) -> str:
        """格式化计划文档（适合钉钉发送）"""
        
        date_str = self.target_date
        weekday = datetime.strptime(date_str, "%Y-%m-%d").strftime("%A")
        weekday_cn = {"Monday": "周一", "Tuesday": "周二", "Wednesday": "周三", 
                      "Thursday": "周四", "Friday": "周五", "Saturday": "周六", 
                      "Sunday": "周日"}.get(weekday, "")
        
        doc = f"""# 📅 {date_str}（{weekday_cn}）每日工作计划

## 🎯 今日重点目标
1. **保时捷911项目**：推进模具制作阶段，确保关键路径任务按时完成
2. **Q2战略**：加速新客户拓展，完善营销内容策划

---

## 👥 个人任务分配

"""
        
        # 按成员输出任务
        priority_order = {"P0": 1, "P1": 2, "P2": 3}
        
        for member, tasks in sorted(assignments.items()):
            if not tasks:
                continue
            
            member_info = TEAM_MEMBERS[member]
            doc += f"### {member}（{member_info['role']}）\n\n"
            
            # 按优先级排序
            sorted_tasks = sorted(tasks, key=lambda x: priority_order.get(x["priority"], 99))
            
            for idx, task in enumerate(sorted_tasks, 1):
                priority_icon = {"P0": "🔴", "P1": "🟡", "P2": "🟢"}.get(task["priority"], "⚪")
                doc += f"{idx}. {priority_icon} **【{task['priority']}】** {task['task']}\n"
                doc += f"   - 预计耗时：{task['estimated_hours']}小时\n"
                doc += f"   - 重要性：{task['importance']}\n"
                
                if task.get("dependency") and task["dependency"] != "无":
                    doc += f"   - 前置依赖：{task['dependency']}\n"
                
                if task.get("potential_issues"):
                    doc += f"   - ⚠️ 可能问题：{task['potential_issues'][0]}\n"
                    doc += f"   - 💡 解决方式：{task['solution']}\n"
                
                doc += "\n"
            
            doc += "---\n\n"
        
        # 协同点
        if collaboration:
            doc += "## 🤝 今日协同安排\n\n"
            for idx, collab in enumerate(collaboration, 1):
                doc += f"{idx}. **{collab['primary']} ↔ {collab['secondary']}**\n"
                doc += f"   - 事项：{collab['task']}\n"
                doc += f"   - 类型：{collab['type']}\n"
                doc += f"   - 建议时间：{collab['suggested_time']}\n\n"
            doc += "---\n\n"
        
        # 风险预警
        if risks:
            doc += "## ⚠️  风险预警\n\n"
            for idx, risk in enumerate(risks, 1):
                severity_icon = "🔴" if risk["severity"] == "高" else "🟡"
                doc += f"{idx}. {severity_icon} **{risk['task']}**\n"
                doc += f"   - 责任人：{risk['owner']}\n"
                doc += f"   - 问题：{risk['issue']}\n"
                doc += f"   - 应对：{risk['solution']}\n"
                doc += f"   - 上报机制：{risk['escalation']}\n\n"
            doc += "---\n\n"
        
        # 使用说明
        doc += """## 📋 使用说明

**对于团队成员：**
- 查看自己的任务列表，按优先级执行
- 注意协同安排，提前沟通
- 遇到问题及时在群内反馈

**对于管理者（许洋）：**
- 上午10:00站会确认任务理解
- 下午16:00检查关键任务进度
- 红色风险任务需立即介入

**优化建议：**
如需调整任务分配或优先级，请直接回复修改意见，我将重新生成分配方案。

---

*生成时间：{now}*  
*下次自动生成：明日 08:00*
""".format(now=datetime.now().strftime("%Y-%m-%d %H:%M"))
        
        return doc
    
    def create_todos_in_dingtalk(self, assignments: Dict, dry_run: bool = False) -> bool:
        """在钉钉中创建待办事项"""
        print("\n📝 创建钉钉待办事项...")
        
        success_count = 0
        
        for member, tasks in assignments.items():
            if not tasks:
                continue
            
            for task in tasks:
                # 构建待办内容
                todo_content = f"[{task['priority']}] {task['task']}"
                due_time = f"{self.target_date} 18:00:00"
                
                if dry_run:
                    print(f"   [模拟] 为 {member} 创建待办: {todo_content}")
                    success_count += 1
                else:
                    try:
                        # 调用钉钉API创建待办
                        cmd = [
                            "dws", "todo", "create",
                            "--subject", todo_content,
                            "--description", f"重要性：{task['importance']}",
                            "--due-time", due_time,
                            "--format", "json"
                        ]
                        
                        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
                        
                        if result.returncode == 0:
                            print(f"   ✓ 已为 {member} 创建待办: {todo_content[:40]}...")
                            success_count += 1
                        else:
                            print(f"   ✗ 创建失败: {result.stderr}")
                    
                    except Exception as e:
                        print(f"   ✗ 异常: {str(e)}")
        
        print(f"\n   ✅ 成功创建 {success_count} 个待办事项")
        return success_count > 0
    
    def send_to_team(self, plan_document: str, dry_run: bool = False):
        """发送计划到团队群聊"""
        print("\n📨 发送工作计划到团队...")
        
        if dry_run:
            print("   [模拟] 将以下内容发送到团队群聊:")
            print(plan_document[:500] + "...")
        else:
            # TODO: 实现钉钉群消息发送
            print("   ⚠️  群消息发送功能待实现（需要群ID）")
            print("   建议：手动复制下方文档内容发送到团队群")


# ==================== 主程序 ====================

def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="每日工作智能分配系统")
    parser.add_argument("--date", type=str, help="目标日期 (YYYY-MM-DD)，默认为今天")
    parser.add_argument("--dry-run", action="store_true", help="模拟运行，不实际创建待办")
    parser.add_argument("--skip-todo", action="store_true", help="跳过钉钉待办创建")
    parser.add_argument("--output", type=str, default="daily_plan.md", help="输出文件名")
    
    args = parser.parse_args()
    
    # 创建工作分配器
    planner = DailyWorkPlanner(target_date=args.date)
    
    # 生成计划
    plan = planner.generate_plan()
    
    # 保存文档
    output_file = args.output
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(plan["document"])
    
    print(f"\n💾 计划文档已保存: {output_file}")
    
    # 创建钉钉待办
    if not args.skip_todo:
        planner.create_todos_in_dingtalk(plan["assignments"], dry_run=args.dry_run)
    
    # 显示完整文档
    print("\n" + "="*60)
    print("📄 完整工作计划文档")
    print("="*60 + "\n")
    print(plan["document"])
    
    print("\n✅ 每日工作计划生成完成！")
    print("\n下一步操作：")
    print("1. 审阅上方计划文档")
    print("2. 如有调整需求，告诉我修改意见")
    print("3. 确认后，我将创建钉钉待办并发送给团队")


if __name__ == "__main__":
    main()
