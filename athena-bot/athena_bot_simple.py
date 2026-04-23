#!/usr/bin/env python3
"""
雅典娜机器人 - Stream 模式消息接收服务（简化版）
让雅典娜具备对话能力
"""

import json
import asyncio
import logging
from datetime import datetime

# 钉钉 Stream SDK
import dingtalk_stream

# 应用凭证
APP_KEY = "dingmwysj4wshvmk9y8n"
APP_SECRET = "rYZh9JZnyw3W1owxiiHPOkv9PKMxtyvYRMVGuRUxe7SZ60skKUKiHIZhCcNbCikl"

# 消息存储文件
MESSAGE_LOG_FILE = "/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/athena-bot/message_log.json"

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger("AthenaBot")


class AthenaMessageHandler:
    """雅典娜消息处理器"""
    
    def __init__(self):
        self.message_history = []
        self._load_history()
    
    def _load_history(self):
        """加载历史消息"""
        try:
            with open(MESSAGE_LOG_FILE, 'r', encoding='utf-8') as f:
                self.message_history = json.load(f)
        except FileNotFoundError:
            self.message_history = []
    
    def _save_history(self):
        """保存消息记录"""
        with open(MESSAGE_LOG_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.message_history[-100:], f, ensure_ascii=False, indent=2)
    
    async def handle_message(self, message: dict) -> dict:
        """
        处理接收到的消息
        
        Args:
            message: 钉钉推送的消息
        
        Returns:
            回复消息
        """
        try:
            # 解析消息
            conversation_type = message.get("conversationType", "1")
            sender_nick = message.get("senderNick", "用户")
            text_content = message.get("text", {}).get("content", "").strip()
            is_in_at_list = message.get("isInAtList", False)
            
            # 记录消息
            record = {
                "timestamp": datetime.now().isoformat(),
                "sender": sender_nick,
                "content": text_content,
                "conversation_type": conversation_type
            }
            self.message_history.append(record)
            self._save_history()
            
            logger.info(f"收到消息 [{sender_nick}]: {text_content}")
            
            # 群聊但没有@雅典娜，忽略
            if conversation_type == "2" and not is_in_at_list:
                logger.info("群聊未@雅典娜，忽略")
                return None
            
            # 生成回复
            reply = self._generate_reply(text_content, sender_nick)
            
            if reply:
                logger.info(f"回复: {reply}")
                return {
                    "msgtype": "text",
                    "text": {"content": reply}
                }
            
            return None
            
        except Exception as e:
            logger.error(f"处理消息出错: {e}")
            return {
                "msgtype": "text",
                "text": {"content": f"处理出错: {str(e)}"}
            }
    
    def _generate_reply(self, content: str, sender: str) -> str:
        """生成回复内容"""
        content_lower = content.lower().strip()
        
        # 问候
        if any(w in content_lower for w in ["你好", "嗨", "hi", "hello"]):
            return f"你好，{sender}！我是雅典娜。你可以回复我调整任务、查看计划。回复"帮助"查看更多。"
        
        # 帮助
        if "帮助" in content_lower or "help" in content_lower:
            return """我是雅典娜，支持以下指令：

📋 任务管理：
• "调整计划" - 重新生成计划
• "查看待办" - 查看钉钉待办
• "今天任务" - 查看今日任务

📊 进度：
• "复盘" - 启动复盘
• "周报" - 生成周报

直接回复我即可！"""
        
        # 调整计划
        if "调整" in content_lower and "计划" in content_lower:
            return "收到！正在通知悟空重新生成计划，稍后发送给你。"
        
        # 查看待办
        if "待办" in content_lower:
            return "正在查询你的钉钉待办，稍后发送。"
        
        # 今日任务
        if "今天" in content_lower and ("任务" in content_lower or "计划" in content_lower):
            return "正在查询今日任务，稍后发送。"
        
        # 复盘
        if "复盘" in content_lower:
            return """好的，开始复盘。请回复：

• 今日已完成：A, B
• 今日未完成：C（原因）
• 明日计划：D, E"""
        
        # 周报
        if "周报" in content_lower:
            return "正在生成周报，完成后发送给你。"
        
        # 默认回复
        return f"收到："{content}"。回复"帮助"查看我能做什么，或直接告诉我你的需求。"


async def main():
    """主函数"""
    print("=" * 50)
    print("雅典娜机器人 - Stream 消息接收服务")
    print("=" * 50)
    print(f"AppKey: {APP_KEY}")
    print("=" * 50)
    
    # 创建消息处理器
    handler = AthenaMessageHandler()
    
    # 创建 Stream 客户端
    client = dingtalk_stream.DingTalkStreamClient(
        credential=dingtalk_stream.AuthClientCredential(APP_KEY, APP_SECRET)
    )
    
    # 注册机器人消息回调
    client.register_robot_message_callback(
        topic="/v1.0/im/bot/messages/get",
        callback=handler.handle_message
    )
    
    logger.info("雅典娜机器人服务启动，正在监听消息...")
    print("\n✅ 服务已启动！你可以在钉钉中@雅典娜或私聊测试")
    print("按 Ctrl+C 停止服务\n")
    
    # 启动客户端
    await client.start()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n服务已停止")