# 开发一个<em>钉钉机器人</em>-<em>钉钉开放平台</em>

URL: https://open.dingtalk.com/document/tutorial/create-a-robot

Query: 钉钉企业内部机器人 消息接收 回调地址 配置 开放平台

---

重要 
为提升用户的使用体验，本文档已停止使用并不再更新，请查看最新文档 创建企业内部应用机器人 。
简介
企业机器人是钉钉为用户提供的组织内部使用的机器人，为组织数字化转型业务服务。本教程指导你为企业或组织开发一个内部机器人，企业内的其他成员可以在不同的群中添加该机器人，实现消息问答。
说明 
本教程仅实现最简单的文字问答功能，如果你是较为资深的开发者，可直接移步 群机器人概述 查看群机器人功能、也可以直接查看机器人的 消息类型与数据格式 。
本教程最终实现的效果如下图。
准备工作
在开始本教程前，确保你已经完成了以下准备工作：
已经完成了钉钉开发者的注册与激活并拥有了子管理员和开发者权限。若尚未完成，请参考 成为钉钉开发者 。
已经安装了Java开发环境。若未安装，请访问 Oracle官网 下载。
已经安装了Java项目构建工具Maven。若未安装，请访问 Apache Maven 下载。
已经安装了项目管理工具Git。若未安装，请访问 Git官网 下载。
已下载并安装了 IntelliJ IDEA 开发工具。若未安装，请访问 IntelliJ IDEA 下载。
创建机器人应用
在本部分，你将在开发者后台创建一个机器人应用，并完成基础配置。
登录 钉钉开发者后台 。选择 应用开发 > 企业内部开发 > 机器人 ，单击 创建应用 。
填写基本信息，参考以下信息配置机器人应用，然后单击 确定创建 ：
应用类型 ：选择 机器人 。
应用名称 ：输入机器人名称。
本教程设置为： 钉小蜜 。
应用描述 ：输入机器人的描述。
本教程设置为： 测试机器人 。
应用图标 ：使用默认图标。
填写完成后，单击 创建 ，即可成功创建机器人，如下图所示。
开发和部署后端服务
在本部分，你将开发和部署一个机器人后端服务。
打开命令行工具，执行以下命令，下载服务端代码。
1
git clone  https://github.com/open-dingtalk/org-mini-program- tutorial-java.git
使用 IntelliJ IDEA 打开下载的代码工程。
单击IDEA上方 File ，然后单击 Open 。
选择刚刚下载的服务端代码，然后单击 OK 。
在 src/main/java/com/dingtalk 文件夹下，新建一个Java类 RobotsController.java 。
在 RobotsController.java 类中加入以下代码。
在代码中实现了简单的问好功能。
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
package com . dingtalk ;
import  com . alibaba . fastjson . JSONObject ;
import  com . dingtalk . api . DefaultDingTalkClient ;
import  com . dingtalk . api . DingTalkClient ;
import  com . dingtalk . api . request . OapiRobotSendRequest ;
import  com . dingtalk . api . response . OapiRobotSendResponse ;
import  com . taobao . api . ApiException ;
import  org . springframework . web . bind . annotation . RequestBody ;
import  org . springframework . web . bind . annotation . RequestMapping ;
import  org . springframework . web . bind . annotation . RequestMethod ;
import  org . springframework . web . bind . annotation . RestController ;
@ RestController
/**
 * 实现了机器人的简单问答功能
 */
public  class RobotsController {
 private static final  String Hello = "你好" ;
参考以下操作，部署后端服务。
打开 src/main/java/com/dingtalk/Application.java 文件。
如下图所示，启动后端服务。
在浏览器中访问 http://localhost:8080/welcome 检查服务是否启动成功。
显示如下页面表示启动成功。
配置内网穿透
如果你还没有公网域名，在本部分，你可以使用钉钉内网穿透工具，映射一个本地的公网域名使用。
打开命令行工具，执行以下命令，下载内网穿透工具。
1
git clone  https://github.com/open-dingtalk/pierced.git
执行以下命令，启动内网穿透。
Windows执行以下命令：
说明 
Windows需使用cmd工具打开命令行。
1
2
cd windows_64
ding -config=ding.cfg -subdomain=abcde 8080
MAC执行以下命令：
1
2
3
cd mac_64
chmod 777 ./ding
./ding -config=./ding.cfg -subdomain=abcde 8080
重要 
启动内网穿透时，请不要直接使用abcde字符串，如果需要使用默认端口8080， 需确保在同一内网环境下该字符串唯一且未重复使用 ，如果重复，启动后可能会出现访问端口不一致问题。
启动完客户端后，你访问 http://abcde.vaiwan.cn/xxxxx 都会映射到 http://127.0.0.1:8080/xxxxx 。
重启后端服务。
添加机器人
在本部分，你将完成机器人最后的配置并测试机器人功能。
登录 钉钉开发者后台 。选择 应用开发 > 企业内部开发 > 机器人 。
单击已创建的机器人，进入详情页，然后单击 开发管理 。
根据以下内容配置开发信息，然后单击保存。
服务器出口IP ：填写本企业服务器的公网IP。
本教程设置为 127.0.0.1 。
消息接收地址：填写一个公网可访问的本企业HTTP服务地址，用于接收POST过来的消息。
本教程设置为配置内网穿透时，映射的本地公网域名 http://abcde.vaiwan.cn/ 。
单击 版本管理与发布 ，然后单击 调试 。
打开手机钉钉扫描弹出的二维码，加入此机器人的测试群。
发送@消息给机器人。
效果如下：
测试通过后，单击 上线 发布机器人。发布后，企业内部群里就可以添加机器人进行使用。
企业成员使用路径：进入要使用机器人的群 -  群设置  -  智能群助手  -  添加机器人 ，在企业机器人列表中即可找到。
恭喜
你已完成本教程的全部内容！
现在你已...
