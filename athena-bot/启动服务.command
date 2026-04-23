#!/bin/bash
# macOS 双击启动脚本

cd "/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/athena-bot"

echo "=========================================="
echo "  雅典娜机器人 - 对话服务启动"
echo "=========================================="
echo ""

# 检查依赖
python3 -c "import dingtalk_stream" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "正在安装依赖..."
    pip3 install dingtalk-stream
    echo ""
fi

echo "启动消息接收服务..."
echo ""
python3 athena_bot_final.py

echo ""
echo "服务已停止运行"
read -p "按任意键退出..."