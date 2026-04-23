#!/usr/bin/env python3
"""
3D 模具截图工具 - 工作区适配版
使用 CAD 图纸解析 API 获取 6 视图图片
"""

import subprocess
import json
import sys
from pathlib import Path
from datetime import datetime

# ============ 配置 ============
OUTPUT_BASE = Path("/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/3d_analysis_output")
OUTPUT_DIR = OUTPUT_BASE / "截图"
API_URL = "http://42.121.217.152:18183/api/cad/parse/views"
# ===============================

VIEW_NAMES = {
    'front': '03_前视图',
    'back': '06_后视图',
    'left': '04_左视图',
    'right': '05_右视图',
    'top': '02_顶视图',
    'iso': '01_等轴测图'
}

def run_curl(model_path):
    """调用 CAD 解析 API"""
    cmd = [
        'curl', '-X', 'POST', API_URL,
        '-H', 'Content-Type: multipart/form-data',
        '-F', f'file=@{model_path}'
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"❌ API 调用失败：{result.stderr}")
        return None
    return json.loads(result.stdout)

def download_view(view_key, view_data, output_dir):
    """下载单个视图"""
    if not view_data.get('url'):
        print(f"⚠️  {view_key} 无 URL")
        return None
    
    filename = f"{VIEW_NAMES.get(view_key, view_key)}.png"
    filepath = output_dir / filename
    
    cmd = ['curl', '-L', view_data['url'], '-o', str(filepath)]
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if result.returncode == 0 and filepath.exists():
        print(f"✅ 已下载：{filename}")
        return filename
    else:
        print(f"❌ 下载失败：{filename}")
        return None

def main():
    if len(sys.argv) < 2:
        print("用法：python3 capture_screenshots.py <模型文件.stp>")
        sys.exit(1)
    
    model_file = Path(sys.argv[1])
    if not model_file.exists():
        print(f"❌ 文件不存在：{model_file}")
        sys.exit(1)
    
    print(f"📁 输出目录：{OUTPUT_DIR}")
    print(f"   文件大小：{model_file.stat().st_size/1024/1024:.2f} MB")
    
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    
    response = run_curl(str(model_file))
    if not response or response.get('code') != 0:
        print(f"❌ API 返回错误：{response}")
        sys.exit(1)
    
    views = response.get('data', {}).get('views', {})
    screenshots_info = {'model': str(model_file), 'timestamp': datetime.now().isoformat(), 'views': {}}
    
    for view_key, view_data in views.items():
        filename = download_view(view_key, view_data, OUTPUT_DIR)
        if filename:
            screenshots_info['views'][view_key] = {'filename': filename, **view_data}
    
    info_file = OUTPUT_DIR / "screenshots_info.json"
    with open(info_file, 'w', encoding='utf-8') as f:
        json.dump(screenshots_info, f, ensure_ascii=False, indent=2)
    
    print(f"\n✅ 完成！共下载 {len(screenshots_info['views'])} 张视图")
    print(f"📄 信息文件：{info_file}")

if __name__ == '__main__':
    main()
