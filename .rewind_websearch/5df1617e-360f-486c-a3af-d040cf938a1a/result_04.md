# <em>MiniMax</em>-阿里云官网

URL: https://www.alibabacloud.com/help/zh/model-studio/minimax-api

Query: MiniMax API endpoint 模型名称 2024 2025

---

本文档介绍如何调用阿里云百炼部署的 MiniMax 模型推理服务。
重要 
本文档仅适用于中国内地地域。如需使用模型，需从中国内地地域 获取 API Key 。
快速开始
API 使用前提：已 获取 API Key 并完成 配置 API Key 到环境变量 。如果通过 SDK 调用，需要 安装 SDK 。
OpenAI兼容
DashScope
Python
Node.js
HTTP
示例代码
import  os  from  openai  import  OpenAI  client = OpenAI(     api_key=os.getenv( "DASHSCOPE_API_KEY" ),     base_url= "https://dashscope.aliyuncs.com/compatible-mode/v1" , )  completion = client.chat.completions.create(     model= "MiniMax-M2.5" ,     messages=[{ "role" :  "user" ,  "content" :  "你是谁" }],     stream= True , )  reasoning_content =  "" # 完整思考过程  answer_content =  "" # 完整回复  is_answering =  False # 是否进入回复阶段 print ( "\n"  +  "="  *  20  +  "思考过程"  +  "="  *  20  +  "\n" )   for  chunk  in  completion:      if  chunk.choices:         delta = chunk.choices[ 0 ].delta          # 只收集思考内容 if hasattr (delta,  "reasoning_content" )  and  delta.reasoning_content  is not None :              if not  is_answering:                  print (delta.reasoning_content, end= "" , flush= True )             reasoning_content += delta.reasoning_content          # 收到content，开始进行回复 if hasattr (delta,  "content" )  and  delta.content:              if not  is_answering:                  print ( "\n"  +  "="  *  20  +  "完整回复"  +  "="  *  20  +  "\n" )                 is_answering =  True print (delta.content, end= "" , flush= True )             answer_content += delta.content
====================思考过程====================  用户用中文问"你是谁"，意思是"你是谁？"或"Who are you?"  我应该用中文回复，介绍自己是一个AI助手。 ====================完整回复====================  你好！我是 MiniMax-M2.5，一个AI助手。我可以帮助你回答问题、提供信息、进行对话等。有什么我可以帮你的吗？
模型
多轮对话
深度思考
Function Calling
结构化输出
联网搜索
前缀续写
上下文缓存
MiniMax-M2.5
支持
支持
支持
不支持
支持
不支持
支持
仅支持隐式缓存
参数默认值
模型
temperature
top_p
presence_penalty
模型
temperature
top_p
presence_penalty
MiniMax-M2.5
1.0
0.95
0.0
模型列表与计费
MiniMax-M2.5 模型擅长编程、办公、文本摘要等任务，且输出速度快，推荐使用。
模型上下文长度与价格信息请参见 模型列表 。
按照模型的输入与输出 Token 数量计费。
错误码
如果模型调用失败并返回报错信息，请参见 错误信息 进行解决。
