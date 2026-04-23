#!/bin/bash
# 乾润科技 - 悟空 AI 工作区自动同步脚本 (Push)
# 功能：监控 /workspace/ 变动并推送到远程 Git 仓库

# 配置区域
REMOTE_URL="https://github.com/yourname/wukong-sync.git" # 请替换为你的实际仓库地址
WORKSPACE_DIR="/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace"
LOG_FILE="$WORKSPACE_DIR/sync_log.txt"

# 进入工作区
cd "$WORKSPACE_DIR" || exit

# 初始化 Git (如果尚未初始化)
if [ ! -d ".git" ]; then
    git init
    git remote add origin "$REMOTE_URL"
fi

# 添加所有变动文件 (过滤系统缓存)
git add .

# 检查是否有变动
if git diff --cached --quiet; then
    echo "$(date): 无变动，跳过同步。" >> "$LOG_FILE"
    exit 0
fi

# 提交并推送
git commit -m "Auto-sync: $(date '+%Y-%m-%d %H:%M:%S')"
git push origin main

echo "$(date): 同步成功。" >> "$LOG_FILE"
