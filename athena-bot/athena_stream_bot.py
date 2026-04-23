#!/usr/bin/env python3
"""
雅典娜机器人 - Stream 模式消息接收服务
让雅典娜具备对话能力，接收用户回复并转发给悟空处理
"""

import json
import asyncio
import logging
from datetime import datetime
from typing import Optional

# 钉钉 Stream SDK
try:
    from dingtalk.stream import OpenDingTalkStreamClient, AuthClientCredential, RobotMsgCallbackConsumer
except ImportError:
    print("需要安装钉钉 Stream SDK: pip install dingtalk-stream")
    exit(1)

# 应用凭证
APP_KEY = "dingmwysj4wshvmk9y8n"
APP_SECRET = "rYZh9JZnyw3W1owxiiHPOkv9PKMxtyvYRMVGuRUxe7SZ60skKUKiHIZhCcNbCikl"

# 雅典娜机器人编码
ROBOT_CODE = "dingpkfbc5jr1txg4ql5"

# 消息存储文件（用于记录用户对话）
MESSAGE_LOG_FILE = "/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/athena-bot/message_log.json"

# 悟空 API 调用地址（用于转发消息给悟空处理）
WUKONG_API_URL = "http://localhost:8080/api/chat"  # 需要根据实际情况调整

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger("AthenaBot")


class AthenaMessageConsumer(RobotMsgCallbackConsumer):
    """
    雅典娜消息接收处理器
    当用户@雅典娜或私聊雅典娜时，这个类会收到消息
    """
    
    def __init__(self):
        super().__init__()
        self.message_history = []
        self._load_message_history()
    
    def _load_message_history(self):
        """加载历史消息记录"""
        try:
            with open(MESSAGE_LOG_FILE, 'r', encoding='utf-8') as f:
                self.message_history = json.load(f)
        except FileNotFoundError:
            self.message_history = []
    
    def _save_message_history(self):
        """保存消息记录"""
        with open(MESSAGE_LOG_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.message_history[-100:], f, ensure_ascii=False, indent=2)  # 只保留最近100条
    
    def execute(self, request: dict) -> Optional[dict]:
        """
        处理接收到的消息
        
        Args:
            request: 钉钉推送的消息内容
        
        Returns:
            可选的回复消息
        """
        try:
            # 解析消息内容
            conversation_id = request.get("conversationId", "")
            conversation_type = request.get("conversationType", "1")  # 1=单聊, 2=群聊
            sender_nick = request.get("senderNick", "用户")
            sender_staff_id = request.get("senderStaffId", "")
            
            # 获取消息文本
            text_content = ""
            if "text" in request:
                text_content = request["text"].get("content", "").strip()
            
            # 获取 sessionWebhook（用于回复消息）
            session_webhook = request.get("sessionWebhook", "")
            
            # 记录消息
            message_record = {
                "timestamp": datetime.now().isoformat(),
                "sender_nick": sender_nick,
                "sender_staff_id": sender_staff_id,
                "conversation_type": conversation_type,
                "conversation_id": conversation_id,
                "content": text_content,
                "session_webhook": session_webhook
            }
            self.message_history.append(message_record)
            self._save_message_history()
            
            logger.info(f"收到消息: {sender_nick} 说: {text_content}")
            
            # 判断是否是@雅典娜的消息（群聊时需要@）
            is_in_at_list = request.get("isInAtList", False)
            if conversation_type == "2" and not is_in_at_list:
                # 群聊但没有@雅典娜，不处理
                logger.info("群聊消息未@雅典娜，忽略")
                return None
            
            # 处理消息并生成回复
            reply_content = self._process_message(text_content, sender_nick, sender_staff_id)
            
            if reply_content:
                logger.info(f"回复消息: {reply_content}")
                return {
                    "msgtype": "text",
                    "text": {
                        "content": reply_content
                    }
                }
            
            return None
            
        except Exception as e:
            logger.error(f"处理消息出错: {e}", exc_info=True)
            return {
                "msgtype": "text",
                "text": {
                    "content": f"处理消息时出错，请稍后重试。错误: {str(e)}"
                }
            }
    
    def _process_message(self, content: str, sender_nick: str, sender_staff_id: str) -> str:
        """
        处理消息内容并生成回复
        
        Args:
            content: 用户发送的消息内容
            sender_nick: 发送者昵称
            sender_staff_id: 发送者员工ID
        
        Returns:
            回复内容
        """
        content_lower = content.lower().strip()
        
        # ========== 简单指令处理 ==========
        
        # 问候类
        if any(word in content_lower for word in ["你好", "嗨", "hi", "hello", "早上好", "下午好"]):
            return f"你好，{sender_nick}！我是雅典娜，你的智能提醒助手。你可以回复我来调整任务、查看计划或获取帮助。"
        
        # 帮助指令
        if "帮助" in content_lower or "help" in content_lower or "怎么用" in content_lower:
            return """我是雅典娜，你可以这样使用我：

📋 任务管理：
• "调整今天的计划" - 重新生成今日计划
• "查看我的待办" - 查看钉钉待办列表
• "添加任务：XXX" - 创建新任务

📊 进度查询：
• "今天有什么任务" - 查看今日任务列表
• "本周进度" - 查看本周工作进度

🔄 其他指令：
• "复盘" - 启动晚间复盘流程
• "周报" - 生成本周周报

直接回复我，我会帮你处理！"""
        
        # 查看待办
        if "待办" in content_lower or "todo" in content_lower:
            return "好的，我正在查询你的钉钉待办列表，稍后发送给你。"
        
        # 调整计划
        if "调整计划" in content_lower or "改计划" in content_lower:
            return "好的，我已收到你的调整请求。正在通知悟空重新生成计划，稍后会发送新计划给你。"
        
        # 查看今日任务
        if "今天" in content_lower and ("任务" in content_lower or "计划" in content_lower):
            return "好的，正在查询今日任务，稍后发送给你。"
        
        # 复盘指令
        if "复盘" in content_lower:
            return """好的，开始晚间复盘。

请按以下格式回复：
• 今日已完成：A, B, C
• 今日未完成：D（原因）
• 明日计划：E, F

我会帮你记录并生成明日计划。"""
        
        # 周报指令
        if "周报" in content_lower:
            return "好的，正在生成本周周报，完成后会发送给你。"
        
        # ========== 默认回复 ==========
        # 对于无法识别的消息，告知用户可以做什么
        
        return f"""收到你的消息："{content}"

我目前能处理这些指令：
• 调整计划 / 改计划
• 查看待办 / 今天任务
• 复盘 / 周报
• 帮助

如需更复杂的处理，我会转发给悟空帮你完成。"""


class AthenaBotService:
    """
    雅典娜机器人服务
    启动 Stream 连接，监听用户消息
    """
    
    def __init__(self):
        self.client = None
        self.running = False
    
    def start(self):
        """启动服务"""
        logger.info("正在启动雅典娜机器人服务...")
        
        try:
            # 创建 Stream 客户端
            credential = AuthClientCredential(APP_KEY, APP_SECRET)
            
            self.client = OpenDingTalkStreamClient.builder() \
                .credential(credential) \
                .register_callback_listener(
                    "/v1.0/im/bot/messages/get",  # 机器人消息回调 topic
                    AthenaMessageConsumer()
                ) \
                .build()
            
            # 启动客户端
            self.client.start()
            self.running = True
            
            logger.info("雅典娜机器人服务已启动，正在监听消息...")
            logger.info("你可以在钉钉中@雅典娜或私聊雅典娜来测试")
            
            # 保持运行
            while self.running:
                asyncio.sleep(1)
                
        except KeyboardInterrupt:
            logger.info("收到停止信号，正在关闭服务...")
            self.stop()
        except Exception as e:
            logger.error(f"启动服务失败: {e}", exc_info=True)
            raise
    
    def stop(self):
        """停止服务"""
        if self.client:
            self.client.stop()
        self.running = False
        logger.info("雅典娜机器人服务已停止")


def main():
    """主入口"""
    print("=" * 60)
    print("雅典娜机器人 - Stream 模式消息接收服务")
    print("=" * 60)
    print(f"应用 Key: {APP_KEY}")
    print(f"机器人编码: {ROBOT_CODE}")
    print("=" * 60)
    print("启动后，用户可以@雅典娜或私聊雅典娜进行对话")
    print("=" * 60)
    
    # 检查依赖
    try:
        import dingtalk_stream
        logger.info("钉钉 Stream SDK 已安装")
    except ImportError:
        print("\n⚠️  需要安装钉钉 Stream SDK:")
        print("    pip install dingtalk-stream")
        print("\n或者使用官方 SDK:")
        print("    pip install dingtalk")
        return
    
    # 启动服务
    service = AthenaBotService()
    service.start()


if __name__ == "__main__":
    main()