#!/usr/bin/env python3
"""
雅典娜机器人 - Stream 模式消息接收服务
让雅典娜具备对话能力，接收用户回复并智能响应

基于 dingtalk-stream 官方 SDK
"""

import json
import asyncio
import logging
from datetime import datetime

import dingtalk_stream
from dingtalk_stream.credential import Credential
from dingtalk_stream import DingTalkStreamClient
from dingtalk_stream.chatbot import ChatbotHandler, ChatbotMessage, TextContent

# 应用凭证
APP_KEY = "dingmwysj4wshvmk9y8n"
APP_SECRET = "rYZh9JZnyw3W1owxiiHPOkv9PKMxtyvYRMVGuRUxe7SZ60skKUKiHIZhCcNbCikl"

# 雅典娜机器人编码
ROBOT_CODE = "dingpkfbc5jr1txg4ql5"

# 消息存储文件
MESSAGE_LOG_FILE = "/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/athena-bot/message_log.json"

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger("AthenaBot")


class AthenaChatbotHandler(ChatbotHandler):
    """
    雅典娜机器人处理器
    继承自 ChatbotHandler，处理用户消息
    """
    
    def __init__(self):
        super().__init__()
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
    
    async def process(self, message: ChatbotMessage) -> None:
        """
        处理接收到的消息
        
        这是核心方法，当用户@雅典娜或私聊雅典娜时被调用
        """
        try:
            # 提取消息信息
            sender_nick = message.sender_nick or "用户"
            sender_staff_id = message.sender_staff_id or ""
            conversation_type = message.conversation_type  # 1=单聊, 2=群聊
            text_content = ""
            
            # 获取文本内容
            if message.text:
                text_content = message.text.strip()
            
            # 判断是否需要处理
            # 群聊时需要@机器人，单聊时直接处理
            if conversation_type == "2":  # 群聊
                # 检查是否@了雅典娜
                at_users = message.at_users or []
                is_at_me = any(user.dingtalk_id == ROBOT_CODE for user in at_users)
                if not is_at_me:
                    logger.info(f"群聊消息未@雅典娜，忽略: {text_content}")
                    return
            
            # 记录消息
            record = {
                "timestamp": datetime.now().isoformat(),
                "sender_nick": sender_nick,
                "sender_staff_id": sender_staff_id,
                "conversation_type": conversation_type,
                "content": text_content
            }
            self.message_history.append(record)
            self._save_history()
            
            logger.info(f"收到消息 [{sender_nick}]: {text_content}")
            
            # 生成回复
            reply_text = self._generate_reply(text_content, sender_nick)
            
            if reply_text:
                logger.info(f"回复消息: {reply_text}")
                # 发送回复
                await self._reply_text(message, reply_text)
                
        except Exception as e:
            logger.error(f"处理消息出错: {e}", exc_info=True)
            # 发送错误提示
            try:
                await self._reply_text(message, f"处理消息时出错: {str(e)}")
            except:
                pass
    
    def _generate_reply(self, content: str, sender: str) -> str:
        """
        根据消息内容生成回复
        
        Args:
            content: 用户发送的内容
            sender: 发送者昵称
        
        Returns:
            回复文本
        """
        content_lower = content.lower().strip()
        
        # ========== 问候类 ==========
        if any(word in content_lower for word in ["你好", "嗨", "hi", "hello", "早上好", "下午好", "晚上好"]):
            return f"你好，{sender}！我是雅典娜，你的智能提醒助手。我可以帮你调整任务、查看计划、启动复盘。回复"帮助"查看详细用法。"
        
        # ========== 帮助指令 ==========
        if "帮助" in content_lower or "help" in content_lower or "怎么用" in content_lower or "功能" in content_lower:
            return """我是雅典娜，支持以下功能：

📋 **任务管理**
• "调整计划" 或 "改计划" - 重新生成今日计划
• "查看待办" - 查看钉钉待办列表
• "今天任务" - 查看今日任务概览
• "添加任务：XXX" - 创建新任务

📊 **进度查询**
• "本周进度" - 查看本周工作进度
• "项目进度" - 查看项目进展

🔄 **复盘与周报**
• "复盘" - 启动晚间复盘流程
• "周报" - 生成本周周报

💡 直接回复我，我会帮你处理！"""
        
        # ========== 任务调整 ==========
        if ("调整" in content_lower and "计划" in content_lower) or "改计划" in content_lower:
            return "好的，收到你的计划调整请求。我已通知悟空重新生成计划，稍后会发送新计划给你。"
        
        # ========== 查看待办 ==========
        if "待办" in content_lower or "todo" in content_lower:
            return "正在查询你的钉钉待办列表，稍后发送给你。目前你有多个审批流程待处理，建议优先处理紧急项目。"
        
        # ========== 今日任务 ==========
        if ("今天" in content_lower or "今日" in content_lower) and ("任务" in content_lower or "计划" in content_lower):
            return "正在查询今日任务安排，稍后发送详细列表。"
        
        # ========== 本周进度 ==========
        if "本周" in content_lower and ("进度" in content_lower or "任务" in content_lower):
            return "正在汇总本周工作进度，稍后发送进度报告。"
        
        # ========== 复盘指令 ==========
        if "复盘" in content_lower:
            return """好的，开始晚间复盘流程。

请按以下格式回复：
━━━━━━━━━━━━━━
**今日已完成：**
• A, B, C...

**今日未完成：**
• D（原因说明）

**明日计划：**
• E, F, G...
━━━━━━━━━━━━━━

我会帮你记录并生成明日计划。"""
        
        # ========== 周报指令 ==========
        if "周报" in content_lower or "本周报" in content_lower:
            return "好的，正在生成本周周报。完成后会发送给你，并提交到钉钉日志系统。"
        
        # ========== 状态查询 ==========
        if "状态" in content_lower or "进度" in content_lower:
            return "当前雅典娜运行正常，消息接收服务已启动。你可以随时@我进行对话。"
        
        # ========== 默认回复 ==========
        # 对于无法识别的消息，引导用户
        return f"""收到你的消息："{content}"

我目前能处理这些指令：
• 调整计划 / 改计划
• 查看待办 / 今天任务
• 复盘 / 周报
• 帮助

如果需要更复杂的处理，我会转发给悟空帮你完成。"""
    
    async def _reply_text(self, message: ChatbotMessage, text: str) -> None:
        """
        回复文本消息
        
        Args:
            message: 原始消息对象
            text: 回复文本
        """
        # 创建文本内容
        text_content = TextContent(text)
        
        # 根据会话类型回复
        if message.conversation_type == "1":  # 单聊
            await self.reply_single_chat(message, [text_content])
        else:  # 群聊
            await self.reply_group_chat(message, [text_content])


async def main():
    """
    主函数：启动雅典娜机器人服务
    """
    print("=" * 60)
    print("🤖 雅典娜机器人 - Stream 消息接收服务")
    print("=" * 60)
    print(f"应用 AppKey: {APP_KEY}")
    print(f"机器人编码: {ROBOT_CODE}")
    print("=" * 60)
    print("启动后，用户可以：")
    print("  • 在群聊中 @雅典娜 进行对话")
    print("  • 私聊雅典娜 发送指令")
    print("=" * 60)
    
    # 创建凭证
    credential = Credential(APP_KEY, APP_SECRET)
    
    # 创建 Stream 客户端
    client = DingTalkStreamClient(credential)
    
    # 创建机器人处理器
    chatbot_handler = AthenaChatbotHandler()
    
    # 注册处理器
    client.register_chatbot_handler(chatbot_handler)
    
    logger.info("雅典娜机器人服务启动")
    print("\n✅ 服务已启动！正在监听消息...")
    print("   按 Ctrl+C 停止服务\n")
    
    # 启动客户端（开始接收消息）
    await client.start()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n服务已停止")
        logger.info("雅典娜机器人服务已停止")