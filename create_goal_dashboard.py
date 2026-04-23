import json
from datetime import datetime

# 模拟数据：基于你的年度目标和近期会议记录
goals = [
    {
        "id": "G1",
        "name": "Q2 新客户增长破局 (目标: 90个)",
        "owner": "许洋",
        "current": 8,
        "total": 90,
        "status": "进行中"
    },
    {
        "id": "G2",
        "name": "保时捷 911 项目交付 (30天周期)",
        "owner": "许洋",
        "current": 12,
        "total": 100,
        "status": "高风险"
    },
    {
        "id": "G3",
        "name": "AI 营销系统搭建与上线",
        "owner": "哪吒",
        "current": 45,
        "total": 100,
        "status": "进行中"
    }
]

tasks = [
    {
        "id": "T1",
        "content": "确认保时捷 911 CNC 加工方案并报价",
        "goal_id": "G2",
        "priority": "P0",
        "deadline": "2026-04-05",
        "owner": "许洋",
        "points": 5
    },
    {
        "id": "T2",
        "content": "整理 Q1 流失客户名单并制定召回话术",
        "goal_id": "G1",
        "priority": "P0",
        "deadline": "2026-04-05",
        "owner": "许洋",
        "points": 3
    },
    {
        "id": "T3",
        "content": "优化听记待办提取脚本，增加项目关联功能",
        "goal_id": "G3",
        "priority": "P1",
        "deadline": "2026-04-06",
        "owner": "哪吒",
        "points": 10
    },
    {
        "id": "T4",
        "content": "拍摄并发布 2 条硅胶复模工艺科普视频",
        "goal_id": "G1",
        "priority": "P1",
        "deadline": "2026-04-07",
        "owner": "许洋",
        "points": 2
    }
]

html_content = f"""
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <title>许洋 & 哪吒 · 战略作战室</title>
    <style>
        body {{ font-family: 'PingFang SC', sans-serif; background-color: #f5f7fa; padding: 20px; }}
        .container {{ max-width: 1000px; margin: 0 auto; }}
        .header {{ text-align: center; margin-bottom: 30px; color: #333; }}
        .card {{ background: white; border-radius: 12px; padding: 20px; margin-bottom: 20px; box-shadow: 0 4px 12px rgba(0,0,0,0.05); }}
        .progress-bar {{ background: #e0e0e0; border-radius: 10px; height: 20px; width: 100%; overflow: hidden; }}
        .progress-fill {{ height: 100%; text-align: right; padding-right: 10px; color: white; font-size: 12px; line-height: 20px; transition: width 0.5s; }}
        .p0 {{ background-color: #ff4d4f; }} /* 红色 - 紧急 */
        .p1 {{ background-color: #faad14; }} /* 黄色 - 重要 */
        .p2 {{ background-color: #52c41a; }} /* 绿色 - 正常 */
        .task-item {{ border-left: 4px solid #ddd; padding: 10px; margin-bottom: 10px; display: flex; justify-content: space-between; align-items: center; }}
        .tag {{ padding: 2px 8px; border-radius: 4px; font-size: 12px; color: white; }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🚀 许洋 & 哪吒 · 战略作战室</h1>
            <p>最后更新: {datetime.now().strftime('%Y-%m-%d %H:%M')}</p>
        </div>

        <h2>🎯 核心目标追踪 (OKR)</h2>
"""

for goal in goals:
    percent = int((goal['current'] / goal['total']) * 100)
    color = "#1890ff" if percent < 50 else ("#52c41a" if percent < 80 else "#1890ff")
    if goal['status'] == '高风险': color = "#ff4d4f"
    
    html_content += f"""
        <div class="card">
            <div style="display:flex; justify-content:space-between;">
                <strong>{goal['name']}</strong>
                <span style="color:{color}">{percent}%</span>
            </div>
            <div class="progress-bar">
                <div class="progress-fill" style="width: {percent}%; background-color: {color};"></div>
            </div>
            <small>负责人: {goal['owner']} | 状态: {goal['status']}</small>
        </div>
    """

html_content += """
        <h2>🔥 紧急待办清单 (Action Items)</h2>
        <div class="card">
"""

for task in sorted(tasks, key=lambda x: x['priority']):
    p_class = f"p{task['priority'][1]}"
    html_content += f"""
            <div class="task-item" style="border-left-color: {'#ff4d4f' if task['priority']=='P0' else '#faad14'}">
                <div>
                    <span class="tag {p_class}">{task['priority']}</span>
                    <strong>{task['content']}</strong>
                    <br><small>截止: {task['deadline']} | 关联目标: {task['goal_id']} | +{task['points']} 进度分</small>
                </div>
                <button onclick="completeTask('{task['id']}')" style="padding:5px 10px; cursor:pointer;">完成</button>
            </div>
    """

html_content += """
        </div>
    </div>
    <script>
        function completeTask(id) {
            alert('任务 ' + id + ' 已完成！对应目标进度已自动更新。');
            // 实际应用中这里会调用后端 API 更新钉钉表格
        }
    </script>
</body>
</html>
"""

with open("goal_dashboard_preview.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("✅ 仪表盘 HTML 已生成：goal_dashboard_preview.html")
