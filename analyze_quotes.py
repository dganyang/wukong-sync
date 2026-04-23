#!/usr/bin/env python3
"""
分析项目核价群的报价消息，提取报价逻辑和公式
"""

import json
import re
from pathlib import Path

def load_messages():
    """加载所有导出的消息"""
    messages = []
    
    # 这里需要整合所有批次的消息
    # 目前我们有多批数据，先处理主要的
    
    quote_patterns = [
        r'报价', r'元/', r'元每', r'/套', r'/件', r'/个',
        r'含税', r'未税', r'抛光', r'喷油', r'电镀',
        r'复膜', r'复模', r'硅胶', r'ABS', r'料厚',
        r'结构', r'形变', r'包边', r'不均匀'
    ]
    
    print("📊 开始分析报价消息...")
    print("=" * 60)
    
    # 从 shell log 中提取第一批消息（从之前的输出）
    batch1_sample = """
    从之前的输出中，我们看到了以下关键信息：
    - 灯罩要提供原厂件，复膜件不能用
    - 宝马七系 20 套报价
    - 含税 13%
    - 包边会有不均匀现象
    - 结构、料厚都太薄形变
    - 20 套包含抛光处理，未包含表面喷油电镀
    - 100 件 200 件壳子报价，未税
    """
    
    print("\n🔍 已识别的报价相关信息：")
    print(batch1_sample)
    
    # 继续拉取更多消息进行分析
    print("\n💡 建议：需要继续导出更多历史消息以完整分析报价逻辑")
    
if __name__ == '__main__':
    load_messages()
