#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
客户电话跟进自动化系统 v1.0

功能：
1. 读取钉钉听记中的客户电话录音转写内容
2. 智能提取客户信息（姓名、公司、需求、联系方式、车型等）
3. 自动填入客户资料 AI 表格
4. 创建钉钉待办提醒，定时跟进客户

使用方法：
- 手动执行：python3 customer_call_automation.py <听记 UUID> [补充信息]
- 示例：python3 customer_call_automation.py abc123 "客户说下周再联系，对价格敏感"
"""

import json
import subprocess
import re
import sys
from datetime import datetime, timedelta
from typing import Dict, List, Optional


def run_dws_command(command: str) -> Optional[Dict]:
    """执行 DWS 命令并返回 JSON 结果"""
    try:
        result = subprocess.run(
            command, 
            shell=True, 
            capture_output=True, 
            text=True, 
            timeout=60
        )
        if result.returncode == 0:
            return json.loads(result.stdout)
    except Exception as e:
        print(f"命令执行失败：{e}")
    return None


def extract_customer_info(transcript: str, supplement: str = "") -> Dict:
    """
    从听记转写文本中提取客户信息
    
    提取字段：
    - 客户姓名
    - 公司名称
    - 联系电话
    - 微信/QQ
    - 车型/年份
    - 产品需求
    - 预算范围
    - 紧急程度
    - 备注信息
    """
    
    customer_info = {
        "customer_name": "",
        "company": "",
        "phone": "",
        "wechat": "",
        "car_model": "",
        "product_need": "",
        "budget": "",
        "urgency": "一般",
        "notes": "",
        "follow_up_date": ""
    }
    
    # 合并转写内容和补充信息
    full_text = transcript + "\n" + supplement
    
    # 提取电话号码（多种格式）
    phone_patterns = [
        r'(\d{3,4}[-\s]?\d{7,8})',
        r'(1[3-9]\d{9})',
        r'电话 [是][:：]?\s*(\d+)',
        r'手机 [是][:：]?\s*(\d+)'
    ]
    for pattern in phone_patterns:
        match = re.search(pattern, full_text)
        if match:
            customer_info["phone"] = match.group(1).replace(" ", "").replace("-", "")
            break
    
    # 提取微信
    wechat_patterns = [
        r'微信 [是][:：]?\s*([A-Za-z0-9_-]+)',
        r'微信号 [是][:：]?\s*([A-Za-z0-9_-]+)',
        r'V[是][:：]?\s*([A-Za-z0-9_-]+)'
    ]
    for pattern in wechat_patterns:
        match = re.search(pattern, full_text, re.IGNORECASE)
        if match:
            customer_info["wechat"] = match.group(1)
            break
    
    # 提取公司名称
    company_keywords = ["公司", "厂", "企业", "贸易", "实业", "科技", "有限"]
    for keyword in company_keywords:
        pattern = rf'([^\s,，.。]*{keyword}[^\s,，.。]*)'
        match = re.search(pattern, full_text)
        if match:
            customer_info["company"] = match.group(1)
            break
    
    # 如果没有找到完整公司名，尝试提取可能的组织名
    if not customer_info["company"]:
        org_pattern = r'我 (?:在 | 是 | 开 | 经营) ([^\s,，.。]{2,15})'
        match = re.search(org_pattern, full_text)
        if match:
            customer_info["company"] = match.group(1)
    
    # 提取客户姓名（较难，需要上下文）
    name_patterns = [
        r'我姓 ([赵钱孙李周吴郑王冯陈褚卫蒋沈韩杨朱秦尤许何吕施张孔曹严华金魏陶姜戚谢邹喻柏水窦章云苏潘葛奚范彭郎鲁韦昌马苗凤花方俞任袁柳酆鲍史唐费廉岑薛雷贺倪汤滕殷罗毕郝邬安常乐于时傅皮卡齐康伍余元卜顾孟平黄和穆萧尹姚邵湛汪祁毛禹狄米贝明臧计伏成戴谈宋茅庞熊纪舒屈项祝董梁杜阮蓝闵席季麻强贾路娄危江童颜郭梅盛林刁钟徐邱骆高夏蔡田樊胡凌霍虞万支柯昝管卢莫经房裘缪干解应宗丁宣邓郁单杭洪包诸左石崔吉钮龚程嵇邢滑裴陆荣翁荀羊於惠甄曲家封芮羿储晋汲邴糜松井卞樊赖卓蔺池乔阴胥能苍双闻莘党翟谭贡劳逄姬申扶堵冉宰郦雍却璩桑桂濮牛寿通边扈燕冀浦尚农温别庄晏柴瞿阎充慕连茹习宦艾鱼容向古易慎戈廖庾终暨居衡步都耿满弘匡国文寇广禄阙东欧殳沃利蔚越夔隆师巩厍聂晁勾敖融冷訾辛阚那简饶空曾毋沙乜养鞠须丰巢关蒯相查后荆红游竺权逯盖益桓公])',
        r'([赵钱孙李周吴郑王冯陈褚卫蒋沈韩杨朱秦尤许何吕施张孔曹严华金魏陶姜戚谢邹喻柏水窦章云苏潘葛奚范彭郎鲁韦昌马苗凤花方俞任袁柳酆鲍史唐费廉岑薛雷贺倪汤滕殷罗毕郝邬安常乐于时傅皮卡齐康伍余元卜顾孟平黄和穆萧尹姚邵湛汪祁毛禹狄米贝明臧计伏成戴谈宋茅庞熊纪舒屈项祝董梁杜阮蓝闵席季麻强贾路娄危江童颜郭梅盛林刁钟徐邱骆高夏蔡田樊胡凌霍虞万支柯昝管卢莫经房裘缪干解应宗丁宣邓郁单杭洪包诸左石崔吉钮龚程嵇邢滑裴陆荣翁荀羊於惠甄曲家封芮羿储晋汲邴糜松井卞樊赖卓蔺池乔阴胥能苍双闻莘党翟谭贡劳逄姬申扶堵冉宰郦雍却璩桑桂濮牛寿通边扈燕冀浦尚农温别庄晏柴瞿阎充慕连茹习宦艾鱼容向古易慎戈廖庾终暨居衡步都耿满弘匡国文寇广禄阙东欧殳沃利蔚越夔隆师巩厍聂晁勾敖融冷訾辛阚那简饶空曾毋沙乜养鞠须丰巢关蒯相查后荆红游竺权逯盖益桓公][A-Za-z0-9]{1,2})',
        r'客户 (?:叫 | 是 | 姓) ([^\s,，.。]{2,4})'
    ]
    for pattern in name_patterns:
        match = re.search(pattern, full_text)
        if match:
            customer_info["customer_name"] = match.group(1)
            break
    
    # 提取车型信息
    car_patterns = [
        r'(保时捷 [^\s,，.。]{3,10})',
        r'(奔驰 [^\s,，.。]{3,10})',
        r'(宝马 [^\s,，.。]{3,10})',
        r'(奥迪 [^\s,，.。]{3,10})',
        r'(路虎 [^\s,，.。]{3,10})',
        r'(法拉利 [^\s,，.。]{3,10})',
        r'(兰博基尼 [^\s,，.。]{3,10})',
        r'(迈凯伦 [^\s,，.。]{3,10})',
        r'(帕拉梅拉 [^\s,，.。]{3,10})',
        r'(911|991|992|Cayenne|Macan|Panamera)',
        r'([A-Z]{3}[-\s]?\d{3,5})'
    ]
    for pattern in car_patterns:
        match = re.search(pattern, full_text, re.IGNORECASE)
        if match:
            customer_info["car_model"] = match.group(1)
            break
    
    # 提取产品需求
    product_keywords = ["仪表台", "方向盘", "座椅", "内饰", "外观", "包围", "碳纤维", "真皮", "改装", "升级", "定制", "开模", "打样", "复模", "CNC", "3D 打印"]
    found_products = []
    for keyword in product_keywords:
        if keyword in full_text:
            found_products.append(keyword)
    if found_products:
        customer_info["product_need"] = "、".join(found_products)
    
    # 提取预算
    budget_patterns = [
        r'预算 [是][:：]?\s*(\d+(?:\.\d+)?\s*[万千万])',
        r'(\d+(?:\.\d+)?)\s*[万千万]',
        r'价格 [在][:：]?\s*(\d+(?:\.\d+)?\s*[万千万])'
    ]
    for pattern in budget_patterns:
        match = re.search(pattern, full_text, re.IGNORECASE)
        if match:
            customer_info["budget"] = match.group(1)
            break
    
    # 判断紧急程度
    urgency_keywords = {
        "很急": ["急", "尽快", "马上", "立刻", "赶紧", "快点"],
        "较急": ["本周", "这几天", "近期", "尽快安排"],
        "一般": ["考虑", "看看", "对比", "商量"],
        "不急": ["不着急", "慢慢来", "先了解", "以后再说"]
    }
    
    for level, keywords in urgency_keywords.items():
        for keyword in keywords:
            if keyword in full_text:
                customer_info["urgency"] = level
                break
    
    # 提取跟进时间
    followup_patterns = [
        r'(下周 [一二三四五六日]?)',
        r'(明天 [上下午]?)',
        r'(\d+ 月 \d+ 号?)',
        r'(\d+ 天 [后之后]?)',
        r'(周五 | 周六 | 周日 | 周一 | 周二 | 周三 | 周四)'
    ]
    for pattern in followup_patterns:
        match = re.search(pattern, full_text)
        if match:
            customer_info["follow_up_date"] = match.group(1)
            break
    
    # 如果没有明确的跟进时间，默认为 3 天后
    if not customer_info["follow_up_date"]:
        customer_info["follow_up_date"] = "3 天后"
    
    # 整理备注
    notes_parts = []
    if supplement:
        notes_parts.append(f"补充说明：{supplement}")
    if customer_info["urgency"] != "一般":
        notes_parts.append(f"紧急程度：{customer_info['urgency']}")
    
    customer_info["notes"] = "; ".join(notes_parts) if notes_parts else transcript[:200] + "..."
    
    return customer_info


def calculate_followup_datetime(follow_up_str: str) -> datetime:
    """将跟进时间描述转换为具体日期时间"""
    now = datetime.now()
    
    # 解析相对时间
    if "天后" in follow_up_str:
        days = int(re.search(r'(\d+)', follow_up_str).group(1))
        return now + timedelta(days=days)
    elif "周后" in follow_up_str:
        weeks = int(re.search(r'(\d+)', follow_up_str).group(1))
        return now + timedelta(weeks=weeks)
    elif "明天" in follow_up_str:
        return now + timedelta(days=1)
    elif "下周" in follow_up_str:
        days_until_next_week = 7 - now.weekday()
        day_match = re.search(r'[一二三四五六日]', follow_up_str)
        if day_match:
            day_map = {"一": 0, "二": 1, "三": 2, "四": 3, "五": 4, "六": 5, "日": 6}
            target_day = day_map.get(day_match.group())
            if target_day is not None:
                days_add = (target_day - now.weekday() + 7) % 7
                if days_add == 0:
                    days_add = 7
                return now + timedelta(days=days_add)
        return now + timedelta(days=days_until_next_week)
    elif re.search(r'\d+ 月 \d+', follow_up_str):
        match = re.search(r'(\d+) 月 (\d+)', follow_up_str)
        if match:
            month, day = int(match.group(1)), int(match.group(2))
            year = now.year
            try:
                return datetime(year, month, day, 9, 0)
            except:
                pass
    
    # 默认 3 天后上午 9 点
    return now + timedelta(days=3)


def find_or_create_customer_table() -> Optional[str]:
    """查找或创建客户资料表格"""
    # 搜索现有客户表格
    search_result = run_dws_command('dws aitable base search --query "客户资料" --format json')
    
    if search_result and 'result' in search_result:
        bases = search_result['result']
        for base in bases:
            if '客户' in base.get('name', ''):
                print(f"✓ 找到现有客户表格：{base['name']}")
                return base['id']
    
    # 创建新的客户资料表格
    print("正在创建客户资料表格...")
    create_result = run_dws_command('dws aitable base create --name "客户资料管理" --format json')
    
    if create_result and 'id' in create_result:
        base_id = create_result['id']
        
        # 创建数据表
        table_result = run_dws_command(f'dws aitable table create --base-id {base_id} --name "客户列表" --format json')
        
        if table_result and 'id' in table_result:
            table_id = table_result['id']
            
            # 添加字段
            fields_config = [
                ("客户姓名", "text"),
                ("公司名称", "text"),
                ("联系电话", "phone"),
                ("微信/QQ", "text"),
                ("车型", "text"),
                ("产品需求", "textarea"),
                ("预算范围", "text"),
                ("紧急程度", "single_select", ["很急", "较急", "一般", "不急"]),
                ("来源", "single_select", ["电话", "展会", "抖音", "转介绍", "其他"]),
                ("跟进状态", "single_select", ["待联系", "已联系", "报价中", "已成交", "已流失"]),
                ("下次跟进时间", "date"),
                ("备注", "textarea"),
                ("听记链接", "url")
            ]
            
            for field_config in fields_config:
                if len(field_config) == 2:
                    field_name, field_type = field_config
                    run_dws_command(f'dws aitable field create --table-id {table_id} --name "{field_name}" --type {field_type} --format json')
                else:
                    field_name, field_type, options = field_config
                    options_str = ",".join(options)
                    run_dws_command(f'dws aitable field create --table-id {table_id} --name "{field_name}" --type {field_type} --options "{options_str}" --format json')
            
            print(f"✓ 客户表格创建成功")
            return base_id
    
    return None


def add_customer_record(base_id: str, customer_info: Dict, minutes_uuid: str, minutes_url: str):
    """添加客户记录到表格"""
    # 获取表格 ID
    tables_result = run_dws_command(f'dws aitable table list --base-id {base_id} --format json')
    if not tables_result or 'result' not in tables_result:
        print("❌ 无法获取表格列表")
        return False
    
    table_id = tables_result['result'][0]['id'] if tables_result['result'] else None
    if not table_id:
        print("❌ 未找到数据表")
        return False
    
    # 获取字段信息
    fields_result = run_dws_command(f'dws aitable field list --table-id {table_id} --format json')
    if not fields_result or 'result' not in fields_result:
        print("❌ 无法获取字段列表")
        return False
    
    fields = {field['name']: field['id'] for field in fields_result['result']}
    
    # 计算跟进日期
    followup_dt = calculate_followup_datetime(customer_info.get("follow_up_date", "3 天后"))
    
    # 构建记录值
    record_values = {}
    
    field_mapping = {
        "客户姓名": customer_info.get("customer_name", ""),
        "公司名称": customer_info.get("company", ""),
        "联系电话": customer_info.get("phone", ""),
        "微信/QQ": customer_info.get("wechat", ""),
        "车型": customer_info.get("car_model", ""),
        "产品需求": customer_info.get("product_need", ""),
        "预算范围": customer_info.get("budget", ""),
        "紧急程度": customer_info.get("urgency", "一般"),
        "来源": "电话",
        "跟进状态": "待联系",
        "下次跟进时间": followup_dt.strftime("%Y-%m-%d"),
        "备注": customer_info.get("notes", ""),
        "听记链接": minutes_url
    }
    
    for field_name, value in field_mapping.items():
        if field_name in fields and value:
            record_values[fields[field_name]] = value
    
    # 添加记录
    if record_values:
        values_json = json.dumps(record_values, ensure_ascii=False)
        add_result = run_dws_command(f'dws aitable record create --table-id {table_id} --values \'{values_json}\' --format json')
        
        if add_result and 'id' in add_result:
            print(f"✓ 客户记录添加成功")
            return True
        else:
            print(f"❌ 添加记录失败：{add_result}")
            return False
    else:
        print("⚠️ 没有有效数据可添加")
        return False


def create_followup_todo(customer_name: str, followup_dt: datetime, notes: str):
    """创建钉钉待办提醒"""
    todo_text = f"跟进客户：{customer_name}"
    due_date = followup_dt.strftime("%Y-%m-%dT%H:%M:%S+08:00")
    
    # 创建待办
    escaped_notes = notes.replace('"', '\\"').replace('\n', '\\n')
    command = f'dws todo create --text "{todo_text}" --due "{due_date}" --description "{escaped_notes}" --format json'
    
    result = run_dws_command(command)
    
    if result and 'id' in result:
        print(f"✓ 待办提醒创建成功：{todo_text}")
        print(f"  截止时间：{followup_dt.strftime('%Y-%m-%d %H:%M')}")
        return True
    else:
        print(f"❌ 待办创建失败")
        return False


def get_minutes_transcription(uuid: str) -> tuple:
    """获取听记转写内容"""
    detail = run_dws_command(f"dws minutes get transcription --id {uuid} --format json")
    
    if not detail or 'result' not in detail:
        return None, None
    
    transcription = detail['result']
    title = detail.get('title', '')
    
    # 拼接所有发言内容
    full_text = ""
    for paragraph in transcription.get('paragraphList', []):
        text = paragraph.get('paragraph', '')
        if text:
            full_text += text + "\n"
    
    # 获取听记 URL
    minutes_url = f"https://shanji.dingtalk.com/detail/{uuid}"
    
    return full_text, minutes_url


def main(minutes_uuid: str, supplement: str = ""):
    """主函数"""
    print("=" * 80)
    print("📞 客户电话跟进自动化系统 v1.0")
    print("=" * 80)
    print(f"\n听记 UUID: {minutes_uuid}")
    if supplement:
        print(f"补充信息：{supplement}")
    print()
    
    # Step 1: 获取听记转写内容
    print("Step 1: 获取听记转写内容...")
    transcript, minutes_url = get_minutes_transcription(minutes_uuid)
    
    if not transcript:
        print("❌ 无法获取听记内容，请检查 UUID 是否正确")
        return
    
    print(f"✓ 获取成功，转写文本长度：{len(transcript)} 字符")
    print(f"  听记链接：{minutes_url}\n")
    
    # Step 2: 提取客户信息
    print("Step 2: 智能提取客户信息...")
    customer_info = extract_customer_info(transcript, supplement)
    
    print("\n提取到的客户信息:")
    for key, value in customer_info.items():
        if value:
            print(f"  • {key}: {value}")
    print()
    
    # Step 3: 查找或创建客户表格
    print("Step 3: 准备客户资料表格...")
    base_id = find_or_create_customer_table()
    
    if not base_id:
        print("❌ 无法创建或找到客户表格")
        return
    
    # Step 4: 添加客户记录
    print("\nStep 4: 添加客户记录到表格...")
    add_success = add_customer_record(base_id, customer_info, minutes_uuid, minutes_url)
    
    if not add_success:
        print("⚠️ 添加记录失败，但继续创建待办提醒")
    
    # Step 5: 创建跟进待办
    print("\nStep 5: 创建钉钉待办提醒...")
    followup_dt = calculate_followup_datetime(customer_info.get("follow_up_date", "3 天后"))
    todo_success = create_followup_todo(
        customer_info.get("customer_name", "未知客户"),
        followup_dt,
        customer_info.get("notes", "")
    )
    
    # 总结
    print("\n" + "=" * 80)
    print("✅ 处理完成！")
    print("=" * 80)
    print(f"\n客户姓名：{customer_info.get('customer_name', '未识别')}")
    print(f"公司名称：{customer_info.get('company', '未识别')}")
    print(f"联系电话：{customer_info.get('phone', '未识别')}")
    print(f"下次跟进：{followup_dt.strftime('%Y-%m-%d %H:%M')}")
    print(f"听记链接：{minutes_url}")
    
    if add_success:
        print(f"\n✓ 客户资料已保存到钉钉 AI 表格")
    if todo_success:
        print(f"✓ 跟进提醒已添加到钉钉待办")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("使用方法:")
        print("  python3 customer_call_automation.py <听记 UUID> [补充信息]")
        print("\n示例:")
        print('  python3 customer_call_automation.py abc123xyz "客户说下周再联系，对价格敏感"')
        sys.exit(1)
    
    uuid = sys.argv[1]
    supplement = sys.argv[2] if len(sys.argv) > 2 else ""
    
    main(uuid, supplement)
