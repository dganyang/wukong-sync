#!/bin/bash
# 乾润科技·沙箱同步初始化脚本
# 用途：将沙箱 /workspace 初始化为 Git 仓库并推送到远程

echo "🚀 开始配置沙箱自动同步..."

# 1. 进入工作区
cd /workspace

# 2. 初始化 Git (如果尚未初始化)
if [ ! -d ".git" ]; then
    git init
    echo "✅ Git 仓库已初始化"
else
    echo "⚠️ Git 仓库已存在，跳过初始化"
fi

# 3. 配置用户信息 (请替换为你的真实邮箱)
git config user.email "xuyang@qianrun-tech.com"
git config user.name "XuYang"

# 4. 添加远程仓库 (请替换为你的实际仓库地址)
# 注意：首次运行前，请手动修改下一行的 URL
REMOTE_URL="https://github.com/YourUsername/Qianrun-Workspace.git"

if ! git remote get-url origin > /dev/null 2>&1; then
    git remote add origin $REMOTE_URL
    echo "✅ 远程仓库已关联: $REMOTE_URL"
else
    echo "⚠️ 远程仓库已关联，如需修改请手动执行: git remote set-url origin <新地址>"
fi

# 5. 提交当前所有文件
git add .
git commit -m "Auto-sync from Wukong Sandbox: $(date '+%Y-%m-%d %H:%M:%S')"

# 6. 推送到远程 (首次推送需设置上游分支)
git push -u origin main

echo "🎉 同步完成！请在本地执行 'git pull' 获取最新文件。"