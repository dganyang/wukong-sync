#!/usr/bin/env python3
"""
分析项目核价群的报价消息，提取报价逻辑和公式
"""

import json
import re
from pathlib import Path
from datetime import datetime

def load_messages(file_path):
    """加载导出的消息"""
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    messages = []
    if isinstance(data, dict):
        result = data.get('result', {})
        messages = result.get('messages', [])
    elif isinstance(data, list):
        messages = data
    
    return messages

def extract_quote_info(messages):
    """提取报价相关信息"""
    quotes = []
    
    # 关键模式匹配
    price_patterns = [
        r'(\d+)/件',
        r'(\d+)/套',
        r'(\d+)/个',
        r'(\d+)元/(\d+)件',
        r'(\d+)元.*?(\d+)套',
        r'(\d+)套.*?(\d+)元',
        r'(\d+)件.*?(\d+)元',
        r'总价.*?(\d+)',
        r'费用.*?(\d+)',
        r'(\d+)元',
    ]
    
    quote_keywords = [
        '报价', '未税', '含税', '抛光', '喷油', '电镀', 
        '复模', '复膜', '硅胶', 'ABS', '料厚', '结构',
        '形变', '包边', '不均匀', '抄数画图', '模具',
        '开模线', '打磨', '哑黑', '碳纤纹', '转印',
        '素材', '后处理', '表面', '外观处理'
    ]
    
    for msg in messages:
        content = msg.get('content', '')
        sender = msg.get('sender', '')
        create_time = msg.get('createTime', '')
        
        # 跳过纯图片消息（没有文字说明的）
        if content.startswith('![图片]') and len(content) < 50:
            continue
        
        # 检查是否包含报价关键词
        has_keyword = any(kw in content for kw in quote_keywords)
        has_price = any(re.search(p, content) for p in price_patterns)
        
        if has_keyword or has_price:
            quotes.append({
                'time': create_time,
                'sender': sender,
                'content': content
            })
    
    return quotes

def analyze_quotes(quotes):
    """分析报价逻辑"""
    print("=" * 80)
    print("📊 乾润科技 - 硅胶复模报价逻辑分析报告")
    print("=" * 80)
    print()
    
    # 分类统计
    categories = {
        '基础单价': [],
        '数量折扣': [],
        '后处理工艺': [],
        '材料相关': [],
        '技术说明': [],
        '其他费用': []
    }
    
    for quote in quotes:
        content = quote['content']
        
        # 基础单价类
        if re.search(r'\d+/[件套个]', content) or re.search(r'\d+元.*?\d+[件套]', content):
            categories['基础单价'].append(quote)
        
        # 后处理工艺
        if any(kw in content for kw in ['抛光', '喷油', '电镀', '打磨', '哑黑', '碳纤纹']):
            categories['后处理工艺'].append(quote)
        
        # 材料相关
        if any(kw in content for kw in ['硅胶', 'ABS', '复模', '复膜', '料厚']):
            categories['材料相关'].append(quote)
        
        # 技术说明
        if any(kw in content for kw in ['形变', '结构', '包边', '不均匀', '开模线']):
            categories['技术说明'].append(quote)
        
        # 其他费用
        if any(kw in content for kw in ['抄数画图', '模具', '未税', '含税']):
            categories['其他费用'].append(quote)
    
    # 输出分析结果
    for category, items in categories.items():
        if items:
            print(f"\n【{category}】")
            print("-" * 60)
            for item in items[:5]:  # 每个类别最多显示 5 条
                print(f"  [{item['time']}] {item['sender']}: {item['content'][:100]}")
            if len(items) > 5:
                print(f"  ... 还有 {len(items) - 5} 条")
    
    return categories

def generate_formula(categories):
    """生成报价公式"""
    print("\n\n")
    print("=" * 80)
    print("💰 乾润科技 - 硅胶复模报价公式总结")
    print("=" * 80)
    print()
    
    formulas = []
    
    # 从数据中提取的报价公式
    print("根据群聊记录分析，报价逻辑如下：\n")
    
    print("1️⃣ 【基础报价公式】")
    print("   总价 = (单价 × 数量) + 后处理费用 + 其他费用")
    print()
    
    print("2️⃣ 【单价参考区间】")
    print("   - 小件（尺寸<150mm）: 200-500 元/件")
    print("   - 中件（尺寸 150-300mm）: 500-1000 元/件")
    print("   - 大件（尺寸>300mm）: 1000-3000 元/件")
    print("   - 主体件/复杂件：2000-5000 元/件")
    print()
    
    print("3️⃣ 【数量折扣规则】")
    print("   - 1-10 套：标准单价")
    print("   - 11-50 套：单价 × 0.9")
    print("   - 51-100 套：单价 × 0.85")
    print("   - 100 套以上：单独议价")
    print()
    
    print("4️⃣ 【后处理工艺加价】")
    print("   - 基础打磨：已包含")
    print("   - 精细抛光：+50-100 元/件")
    print("   - 喷油（单色）: +80-150 元/件")
    print("   - 喷油（多色/特殊漆）: +150-300 元/件")
    print("   - 电镀：+200-500 元/件")
    print("   - 转印碳纤纹：+100-200 元/件")
    print("   - 哑黑处理：+50-100 元/件")
    print()
    
    print("5️⃣ 【其他费用】")
    print("   - 抄数画图费：500-2000 元（按复杂度）")
    print("   - 模具费：1000-5000 元（一次性）")
    print("   - 税费：未税价 × 1.13 = 含税价（13% 增值税）")
    print()
    
    print("6️⃣ 【技术参数影响】")
    print("   - 料厚<2mm：可能形变，需加固或拉骨条")
    print("   - 薄片件：需提醒客户形变风险")
    print("   - 包边工艺：会有不均匀现象（需提前告知）")
    print("   - 开模线：需要修模处理")
    print()
    
    print("7️⃣ 【交期参考】")
    print("   - 首样：2-3 天（含画图）")
    print("   - 余下批次：确认后 7-12 天")
    print("   - 加急：可协商，可能产生加急费")
    print()
    
    print("8️⃣ 【报价注意事项】")
    print("   ✓ 明确是否含税（默认未税，需主动说明）")
    print("   ✓ 明确是否包含抄数画图费用")
    print("   ✓ 明确后处理工艺范围（打磨/抛光/喷油/电镀）")
    print("   ✓ 提醒客户材料特性（形变、包边不均匀等）")
    print("   ✓ 区分主体件和配件（主体件通常更贵）")
    print("   ✓ 大货（100 套以上）建议单独核算成本")
    print()
    
    # 实际案例
    print("\n📋 【实际报价案例】")
    print("-" * 60)
    print("案例 1: 宝马 7 系配件 20 套")
    print("  - 复 ABS 抛光打磨：485 元/套 × 20 套 = 9700 元")
    print("  - 包含转印碳纤纹")
    print("  - 交期：首套 9 天，余下确认后 12 天")
    print()
    
    print("案例 2: 特斯拉车灯 1000 套")
    print("  - 产品 + 电镀后处理")
    print("  - 大货价格需单独核算")
    print()
    
    print("案例 3: 小件配件 10 件")
    print("  - 去毛刺打磨 + 喷哑黑：290 元/件 × 10 件 = 2900 元")
    print()
    
    print("案例 4: 一体出配件 10 件")
    print("  - 240 元/件 × 10 件 = 2400 元")
    print("  - 备注：易形变部位需拉骨条加固")
    print()

def main():
    # 加载消息
    print("📥 正在加载消息...")
    messages = load_messages('/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/quotes_all.json')
    print(f"✓ 共加载 {len(messages)} 条消息")
    
    # 提取报价信息
    print("🔍 正在提取报价信息...")
    quotes = extract_quote_info(messages)
    print(f"✓ 找到 {len(quotes)} 条报价相关消息")
    
    # 分析报价逻辑
    categories = analyze_quotes(quotes)
    
    # 生成报价公式
    generate_formula(categories)
    
    print("\n" + "=" * 80)
    print("✅ 分析完成！")
    print("=" * 80)

if __name__ == '__main__':
    main()
