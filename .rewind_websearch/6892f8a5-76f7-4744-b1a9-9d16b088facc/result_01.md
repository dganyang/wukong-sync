# <em>机器人接收消息</em>-<em>钉钉开放平台</em>

URL: https://open.dingtalk.com/document/dingstart/robot-receive-message

Query: 钉钉企业内部机器人 消息接收 回调地址 配置 开放平台

---

< artifactId > app-stream-client </ artifactId >
< version > {sdk-version} </ version >
</ dependency >
服务端接入示例：
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
public class  BotExample  {
public static void  main ( String []  args ) {
 OpenDingTalkClient client  =  OpenDingTalkStreamClientBuilder
. custom ()
. credential ( new  AuthClientCredential ( "${ClientId}" , "${ClientSecret}" ))
. registerCallbackListener ( "${topic}" , new  RobotMsgCallbackConsumer ())
. build ();
 client . start ();
}
public static class  RobotMsgCallbackConsumer  implements  OpenDingTalkCallbackListener < JSONObject ,  JSONObject > {
/*
 * @param request
 * @return
 */
@Override
public  JSONObject execute ( JSONObject request ) {
参数名称
说明
ClientId
企业内部应用的应用凭证ClientId。
ClientSecret
企业内部应用的应用凭证ClientSecret。
topic
机器人回调名称，固定值： /v1.0/im/bot/messages/get 。
开发完成后，你需要 添加机器人入群 ，当你@机器人发送“你好”，服务端接收消息格式如下：
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
{
"conversationId" : "cidjMOsz******AhS4Jg==" ,
"atUsers" : [
{
"dingtalkId" : "$:LWCP_v1:$v*********f1+2ow21Zzg"
}
],
"chatbotCorpId" : "ding9f50*****6741" ,
"chatbotUserId" : "$:LWCP_v1:$v*********1+2ow21Zzg" ,
"msgId" : "msg2*****p+w==" ,
"senderNick" : "小钉" ,
"isAdmin" : true ,
"senderStaffId" : "452523285939877041" ,
"sessionWebhookExpiredTime" : 1695204671648 ,
"createAt" : 1695199269062 ,
"senderCorpId" : "ding9f50*****6741" ,
"conversationType" : "2" ,
"senderId" : "$:LWCP_v1:$C*********pnNGsP0HS+" ,
"conversationTitle" : "统一应用模型-测试群" ,
"isInAtList" : true ,
"sessionWebhook" : " https://oapi.dingtalk.com/robot/sendBySession?sess ion=c610ee93e4d96899d9236bd4bea185dd " ,
参数名称
说明
conversationId
会话 ID。
atUsers
被@人的信息：
dingtalkId ：加密的发送者 ID。
chatbotCorpId
机器人所在的企业 corpId。
chatbotUserId
加密的机器人 ID，暂无使用场景，可忽略。
msgId
加密的消息 ID，暂无使用场景，可忽略。
senderNick
发送者昵称。
isAdmin
是否为管理员。
senderStaffId
企业内部群中@该机器人的用户 ID。
sessionWebhookExpiredTime
当前会话的 Webhook 地址过期时间。
createAt
消息的时间戳，单位毫秒。
senderCorpId
企业内部群有的发送者当前群的企业 corpId。
conversationType
会话类型：
1 ：单聊
2 ：群聊
senderId
加密的发送者 ID。
说明 
使用 senderStaffId，为发送者 userId 值。
conversationTitle
群聊时才有的会话标题。
isInAtList
是否在@列表中。
sessionWebhook
当前会话的 Webhook 地址。
text
文本消息：
content ：文本内容
robotCode
机器人编码。
msgtype
消息类型。
HTTP 模式
Java 开发环境准备：
运行环境：JDK 1.7 及以上
服务端接入示例：
1
2
3
4
5
6
7
8
9
10
11
12
@RestController
public class  RobotsController  {
// 下方 value = "/robots", 决定下方设置机器人消息接收地址，例如： https://example.com/robots
@RequestMapping ( value  = "/robots" ,  method  =  RequestMethod . POST )
public  String helloRobots ( @RequestBody ( required  = false )  JSONObject json ) {
 System . out . println ( json );
//机器人接收消息内容
 String content  =  json . getJSONObject ( "text" ). get ( "content" ). toString (). replaceAll ( " " , "" );
return  null ;
}
}
开发完成后，你需要 添加机器人入群 ，当你@机器人发送“你好”，服务端接收消息格式如下：
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
{
"conversationId" : "cidjMOsz******AhS4Jg==" ,
"atUsers" : [
{
"dingtalkId" : "$:LWCP_v1:$v*********f1+2ow21Zzg" ,
"staffId" : "452523285939877041"
}
],
"chatbotCorpId" :...
