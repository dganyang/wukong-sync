# <em>MiniMax</em> Speech-AI 语音合成 <em>API</em>|<em>MiniMax</em>

URL: https://www.minimaxi.com/models/speech

Query: MiniMax API 算粒不足 quota exceeded 错误原因

---

全新升级 让AI开口说话
业界领先的语音合成技术，支持 17+ 种语言、100+ 预置音色。毫秒级延迟，情感可控，声音克隆一键生成。
48kHz 采样率
语音合成性能深度分析
MiniMax 语音服务在质量、速度和成本上全面领先
0 25 50 75 100 响应速度 → 0 25 50 75 100 价格 ↑
价格 VS 响应速度
高性价比的语音合成服务
中文 英文 日语 韩语 0 25 50 75 100
多语言语音表现
支持 20+ 语言的高质量合成
0 25 50 75 100 TTS ASR 克隆 实时对话
全场景覆盖能力
涵盖 TTS, ASR, 克隆及实时对话
如何开始使用语音服务
无论是语音合成、语音识别还是实时对话，MiniMax 语音服务都能满足您的需求。
01
热门
语音合成 API
将文本转换为自然语音，支持多种音色、语速、情感调节。低延迟、高并发。
02
语音识别 API
高精度语音转文字，支持实时流式识别和音频文件转写，准确率业界领先。
查看文档
03
声音克隆
只需少量音频样本，快速克隆独特音色。适用于虚拟主播、有声读物等场景。
了解更多
04
实时语音对话
超低延迟的实时语音交互，支持中断、情感识别。打造自然流畅的对话体验。
查看文档
语音能力展示
体验 MiniMax 语音技术
高质量语音合成与识别，支持多种场景应用
文本转语音
自然流畅的语音合成
复制prompt
语音克隆
个性化音色定制
复制prompt
实时对话
AI 语音交互
复制prompt
语音识别
高精度转写服务
复制prompt
MiniMax 语音技术优势
基于自研大模型的语音技术，在自然度、表现力、多语言支持等方面达到业界领先水平。
自然流畅
特点  01
基于大规模语音数据训练，合成语音自然流畅，接近真人发音，支持多种情感表达。
情感合成 韵律自然
多语言支持
特点  02
支持中文、英文、日语、韩语等多种语言，以及各地方言。跨语言场景无缝切换。
低延迟响应
特点  03
流式合成技术，首包延迟低于 200ms，支持实时对话场景，用户体验流畅自然。
高度可定制
特点  04
支持音色克隆、语速调节、情感控制等多种定制能力，满足个性化需求。
音色克隆 情感控制
开发者工具
广泛的平台支持
Web SDK iOS SDK Android SDK Python Node.js Go Java Unity Unreal Engine WebSocket
Web SDK iOS SDK Android SDK Python Node.js Go Java Unity Unreal Engine WebSocket
语音合成 API
简单易用的 API 接口，支持流式输出和多种音频格式。
PYTHON
import requests
url = " https://api.minimaxi.com/v1/t2a_v2 "
payload = {
" model " : " speech-01-turbo " ,
" text " : " 你好，欢迎使用 MiniMax 语音服务 " ,
" voice_setting " : {
" voice_id " : " female-shaonv " ,
" speed " : 1.0 ,
" vol " : 1.0
}
}
headers = { " Authorization " : " Bearer <token> " }
response = requests.post ( url , json = payload , headers = headers )
# 保存音频文件
with open ( " output.mp3 " , " wb " ) as f:
f.write ( response.content )
v2.1 API Connected
tts_example.py
