#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
客户电话跟进 - 快速调用版本

使用方法：
直接告诉 AI 助手："处理客户电话 <听记链接>" + "补充信息"
AI 会自动调用此脚本完成所有操作
"""

import sys
import subprocess

def main():
    if len(sys.argv) < 2:
        print("=" * 60)
        print("📞 客户电话跟进自动化系统")
        print("=" * 60)
        print("\n使用方法:")
        print("  python3 customer_call_quick.py <听记 UUID> [补充信息]")
        print("\n示例:")
        print('  python3 customer_call_quick.py abc123xyz "客户说下周再联系"')
        print("\n或者直接在钉钉中告诉我:")
        print('  "处理这个客户电话：https://shanji.dingtalk.com/detail/xxx"')
        print('  "补充：客户是朋友介绍的，对价格敏感"')
        sys.exit(0)
    
    # 调用主脚本
    uuid = sys.argv[1]
    supplement = sys.argv[2] if len(sys.argv) > 2 else ""
    
    cmd = f"python3 customer_call_automation.py {uuid}"
    if supplement:
        cmd += f' "{supplement}"'
    
    subprocess.run(cmd, shell=True)

if __name__ == "__main__":
    main()
