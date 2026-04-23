#!/usr/bin/env python3
"""
晚间复盘提醒发送脚本
通过雅典娜机器人发送晚间复盘提醒消息
"""

import subprocess
import sys

ROBOT_CODE = "dingpkfbc5jr1txg4ql5"  # 雅典娜机器人
USER_ID = "manager7986"  # 许洋

MESSAGE = """## 晚间复盘提醒 (18:00)

### ⚠️ 逾期任务警告
- 🔴 **42个审批流程待处理**（物料采购单约15个、外发加工单约25个、供应商对账2个）
- 🔴 **钉盘优化任务** 2个未逾期

**立即处理！** 审批流程已超过截止时间，影响业务流转。

---

### 📊 今日复盘请求

请回复以下信息：

**1. 今日已完成**
- 机器人切换测试 ✅
- 目标管理系统优化 ✅
- 客户档案创建（日本陈小姐、北京盛世汽车、成都盈卡） ✅
- 女娲Skill封装 ✅
- 周报生成提交 ✅

**2. 今日未完成**
- 成都盈卡样品跟进
- 朋友圈互动
- AI获客系统训练（进度10%）
- 北京盛世汽车对接

**3. 明日计划预览**
- 成都盈卡样品闭环（关键里程碑）
- 宾利飞驰钢模数据对接（紧急）
- AI系统训练提升至30%
- 钉钉审批清理（42个待处理）

---

### 📝 请补充反馈

请按以下格式回复今日实际完成情况：
- 完成：XXX, YYY
- 未完成：ZZZ（原因：...）
- 明日新增：AAA

---
*原子目标引擎原则: 注意力聚焦 → 高杠杆产出*"""

def send_reminder():
    """发送提醒消息"""
    cmd = [
        "dws", "chat", "message", "send-by-bot",
        "--robot-code", ROBOT_CODE,
        "--users", USER_ID,
        "--title", "晚间复盘提醒",
        "--text", MESSAGE,
        "--format", "json"
    ]
    
    print("正在发送晚间复盘提醒...")
    print(f"机器人: {ROBOT_CODE}")
    print(f"接收人: {USER_ID}")
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        if result.returncode == 0:
            print("✅ 提醒消息发送成功")
            print(result.stdout)
            return True
        else:
            print(f"❌ 发送失败: {result.stderr}")
            return False
    except subprocess.TimeoutExpired:
        print("❌ 命令超时")
        return False
    except Exception as e:
        print(f"❌ 异常: {e}")
        return False

if __name__ == "__main__":
    success = send_reminder()
    sys.exit(0 if success else 1)