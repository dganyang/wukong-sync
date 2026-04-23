# <em>企业机器人</em>撤回<em>内部</em>群<em>消息</em>-钉钉

URL: https://developers.dingtalk.com/document/development/enterprise-chatbot-withdraws-internal-group-messages

Query: 钉钉企业内部机器人 消息接收 回调地址 配置 开放平台

---

企业机器人撤回内部群消息
调用本接口可用于实现企业机器人撤回内部群消息。
接口功能介绍
本接口适用于批量撤回群聊机器人消息发送错误的场景。
撤回群聊消息前，机器人发送了多条消息，如下图所示： 
调用接口撤回两条消息（“群聊测试消息1”和“群聊测试消息3”），接口调用成功后，如下图所示： 
说明 
撤回机器人发送的消息，在聊天框中没有提示。
权限
要调用此API，需要以下权限之一。
应用类型
是否支持
权限
API Explorer调试
企业内部应用
支持
企业内机器人发送消息权限
API Explorer
第三方企业应用
支持
企业内机器人发送消息权限
API Explorer
第三方个人应用
暂不支持
企业内机器人发送消息权限
暂不支持
请求方法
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
POST /v1.0/robot/groupMessages/recall HTTP/1.1
Host:api.dingtalk.com
x-acs-dingtalk-access-token:String
Content-Type:application/json
{
 "openConversationId" : "String",
 "robotCode" : "String",
 "processQueryKeys" : [ "String" ]
}
Header参数
名称
类型
是否必填
描述
x-acs-dingtalk-access-token
String
是
调用该接口的访问凭证，通过以下获取：
企业内部应用，调用 获取企业内部应用的accessToken 接口获取。
第三方企业应用，调用 获取第三方应用授权企业的accessToken 接口获取。
Body参数
名称
类型
是否必填
描述
openConversationId
String
是
群ID，可通过客户端  chooseChat 获取群会话 openConversationId。
需要与 机器人发送群聊消息 接口时使用的openConversationId一致。
robotCode
String
是
机器人的编码，可参考 机器人 ID 。
需要与 机器人发送群聊消息 接口时使用的robotCode一致。
processQueryKeys
Array of String
是
消息ID列表，可通过 机器人发送群聊消息 接口返回参数processQueryKey字段中获取。
返回参数
名称
类型
描述
successResult
Array of String
撤回成功的消息ID列表。
failedResult
Map<String, String>
撤回失败的消息ID列表及原因。
示例
请求示例
HTTP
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
POST /v1.0/robot/groupMessages/recall HTTP/1.1
Host:api.dingtalk.com
x-acs-dingtalk-access-token:e9d6cxxx
Content-Type:application/json
{
 "openConversationId" : "cidfCSxxxx",
 "robotCode" : "dingxxxx",
 "processQueryKeys" : [ "b5fe11095fxxxx" ]
}
Java
Python
HTTP/ 1.1 200  OK
Content-Type : application/json
{
"successResult" : [ "b5fe11095fxxxx" ],
"failedResult" : { }
}
错误码
HttpCode
错误码
错误信息
说明
400
invalid.openConversationId
%s
无效的openConversationId，请检查openConversationId是否正确
400
invalidParameter.robotCode
%s
无效的robotCode，请检查机器人是否在群内
400
invalidParameter.processQueryKeys.overMax
%s
processQueryKeys超过数量上限20，请将processQueryKeys拆分成多个长度不超过20的数组，分批次调用此接口
400
not.allowed.robotCode
%s
未被授权的robotCode
400
invalidParameter.param.invalid
%s
参数不合法，请检查参数是否为空
400
invalidParameter.robotCode.notExsit
%s
机器人不存在，请检查会话内是否安装了robotCode对应的机器人
400
miss.chatbotId
%s
缺少robotCode
400
invalidParameter.processQueryKey.missing
%s
缺少processQueryKey
400
invalid.processQueryKey
%s
无效的processQueryKey，请检查processQueryKey是否正确
400
miss.openConversationId
%s
缺少openConversationId
400
bot.stopped
%s
群机器人已经停用
400
template.not.existed
%s
机器人模板不存在
400
template.stopped
%s
机器人模板已经停用
500
system.error
%s
未知的系统错误
