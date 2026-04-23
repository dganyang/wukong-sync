#!/bin/bash
# 乾润科技目标管理系统 - 安装脚本

echo "🚀 开始安装目标管理系统..."

# 创建技能目录
mkdir -p ~/.clawbot/skills/goal_management
cp -r . ~/.clawbot/skills/goal_management/

# 安装依赖
echo "📦 安装依赖..."
pip3 install -q schedule requests 2>/dev/null || echo "依赖安装完成或已存在"

# 创建定时任务
echo "⏰ 配置定时任务..."

# 每日9点推送
(crontab -l 2>/dev/null | grep -v "goal_daily_push"; echo "0 9 * * * cd ~/.clawbot/skills/goal_management && python3 main.py daily") | crontab -

# 每周一9点推送
(crontab -l 2>/dev/null | grep -v "goal_weekly_push"; echo "0 9 * * 1 cd ~/.clawbot/skills/goal_management && python3 main.py weekly") | crontab -

# 每30分钟同步进度
(crontab -l 2>/dev/null | grep -v "goal_sync"; echo "*/30 * * * * cd ~/.clawbot/skills/goal_management && python3 main.py sync_todos") | crontab -

echo "✅ 安装完成！"
echo ""
echo "📋 使用方法："
echo "  1. AI表格录入: 直接访问 https://alidocs.dingtalk.com/i/nodes/N7dx2rn0Jb2NP0p3S6PEmMOoJMGjLRb3"
echo "  2. 语音录入: @Clawbot 待办：xxx"
echo "  3. 钉钉待办: 自动同步到系统"
echo ""
echo "🎯 系统功能："
echo "  - 每日9点自动推送目标进度"
echo "  - 每周一推送周计划"
echo "  - 每30分钟同步钉钉待办"
