#!/usr/bin/env python3
"""
获取目标管理系统Base信息
"""

import json
import subprocess

BASE_ID = "N7dx2rn0Jb2NP0p3S6PEmMOoJMGjLRb3"

def run_dws_command(cmd: str) -> dict:
    """执行dws命令并返回JSON结果"""
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            timeout=60
        )
        if result.returncode == 0:
            return json.loads(result.stdout)
        else:
            print(f"Error: {result.stderr}")
            return {}
    except Exception as e:
        print(f"Command failed: {e}")
        return {}

def get_base_info():
    """获取Base信息"""
    cmd = f'dws aitable base get --base-id {BASE_ID} --format json'
    return run_dws_command(cmd)

if __name__ == "__main__":
    result = get_base_info()
    print(json.dumps(result, indent=2, ensure_ascii=False))
