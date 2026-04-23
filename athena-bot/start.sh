#!/bin/bash
# 雅典娜机器人启动脚本

echo "正在启动雅典娜机器人..."

cd "$(dirname "$0")"

# 检查依赖
python3 -c "import dingtalk_stream" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "安装依赖..."
    pip3 install dingtalk-stream
fi

# 启动服务
echo "启动消息接收服务..."
python3 athena_bot_final.py