#!/usr/bin/env python3
"""
三维数据处理脚本 - 结构分析/工艺可行性/成本评估
调用 CAD API 获取视图并进行分析
"""

import subprocess
import json
import sys
from pathlib import Path
from datetime import datetime

# API Endpoints
API_VIEWS = "http://42.121.217.152:18183/api/cad/parse/views"
API_EXPLODED = "http://42.121.217.152:18183/api/cad/parse/exploded"
API_PART = "http://42.121.217.152:18183/api/cad/parse/part"

OUTPUT_DIR = Path("/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/3d_analysis_output")

def run_curl(url, file_path):
    """调用 CAD API"""
    cmd = ["curl", "-s", "-X", "POST", url, "-F", f"file=@{file_path}", "--connect-timeout", "30", "--max-time", "120"]
    print(f"   正在调用 API...")
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    if result.returncode != 0:
        print(f"❌ curl 错误：{result.stderr}")
        return None
    try:
        return json.loads(result.stdout)
    except:
        print(f"❌ JSON 解析失败：{result.stdout[:200]}")
        return None

def download_image(url, output_path, timeout=60):
    """下载图片"""
    cmd = ["curl", "-s", "-L", "-o", str(output_path), url, "--connect-timeout", "10", "--max-time", str(timeout)]
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    return result.returncode == 0 and output_path.exists()

def analyze_structure(views_data):
    """结构分析"""
    analysis = {
        'product_info': {},
        'complexity': '中等',
        'features': [],
        'manufacturing_notes': []
    }
    
    # 基于视图数量和基本特征分析
    view_count = len(views_data.get('data', {}).get('views', {}))
    analysis['product_info']['view_count'] = view_count
    
    if view_count >= 6:
        analysis['features'].append("完整六视图支持")
        analysis['manufacturing_notes'].append("视图完整，适合进行详细 DFM 分析")
    
    return analysis

def generate_cost_estimate(parts_count, complexity='中等'):
    """成本估算 (基于硅胶复模工艺)"""
    # 基础成本模型
    base_costs = {
        '简单': {'material': 800, 'labor': 500, 'overhead': 300},
        '中等': {'material': 1500, 'labor': 1000, 'overhead': 600},
        '复杂': {'material': 3000, 'labor': 2000, 'overhead': 1200}
    }
    
    costs = base_costs.get(complexity, base_costs['中等'])
    
    # 按零件数量调整
    parts_factor = 1 + (parts_count - 1) * 0.3 if parts_count > 1 else 1
    
    total_material = int(costs['material'] * parts_factor)
    total_labor = int(costs['labor'] * parts_factor)
    total_overhead = int(costs['overhead'] * parts_factor)
    
    return {
        'material_cost': total_material,
        'labor_cost': total_labor,
        'overhead_cost': total_overhead,
        'total_cost': total_material + total_labor + total_overhead,
        'complexity': complexity,
        'parts_count': parts_count
    }

def main():
    if len(sys.argv) < 2:
        print("用法：python3 analyze_3d_model.py <模型文件.stp>")
        sys.exit(1)
    
    model_file = Path(sys.argv[1])
    if not model_file.exists():
        print(f"❌ 文件不存在：{model_file}")
        sys.exit(1)
    
    model_name = model_file.name
    file_size_mb = model_file.stat().st_size / 1024 / 1024
    
    print("=" * 60)
    print("🔧 三维数据分析工具 - 乾润科技")
    print("=" * 60)
    print(f"\n📁 模型文件：{model_name}")
    print(f"   文件大小：{file_size_mb:.2f} MB")
    print(f"📁 输出目录：{OUTPUT_DIR}")
    
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    images_dir = OUTPUT_DIR / "images"
    images_dir.mkdir(exist_ok=True)
    
    results = {
        'model_file': str(model_file),
        'analysis_date': datetime.now().isoformat(),
        'views': {},
        'exploded': None,
        'parts': [],
        'structure_analysis': {},
        'cost_estimate': {}
    }
    
    # Step 1: 获取 6 视图
    print("\n【步骤 1/3】获取六视图...")
    views_resp = run_curl(API_VIEWS, str(model_file))
    if views_resp and views_resp.get('code') == 0:
        print("   ✅ 六视图获取成功")
        results['views'] = views_resp.get('data', {})
        
        # 下载视图图片
        view_urls = views_resp.get('data', {}).get('views', {})
        for view_key, view_data in view_urls.items():
            if view_data.get('url'):
                img_name = f"view_{view_key}.png"
                img_path = images_dir / img_name
                if download_image(view_data['url'], img_path):
                    print(f"      ✓ 已下载：{img_name}")
    else:
        print(f"   ⚠️ 六视图获取失败，继续后续分析")
    
    # Step 2: 获取爆炸图
    print("\n【步骤 2/3】获取爆炸图...")
    exploded_resp = run_curl(API_EXPLODED, str(model_file))
    if exploded_resp and exploded_resp.get('code') == 0:
        print("   ✅ 爆炸图获取成功")
        results['exploded'] = exploded_resp.get('data', {})
        
        # 下载爆炸图
        if results['exploded'].get('image'):
            img_path = images_dir / "exploded_view.png"
            if download_image(results['exploded']['image'], img_path, timeout=90):
                print(f"      ✓ 已下载：exploded_view.png")
    else:
        print(f"   ⚠️ 爆炸图获取失败，继续后续分析")
    
    # Step 3: 获取部件拆分
    print("\n【步骤 3/3】获取部件拆分...")
    parts_resp = run_curl(API_PART, str(model_file))
    if parts_resp and parts_resp.get('code') == 0:
        parts_data = parts_resp.get('data', {}).get('parts', [])
        print(f"   ✅ 部件拆分成功 - 共 {len(parts_data)} 个部件")
        results['parts'] = parts_data
        
        # 下载部件图片
        for i, part in enumerate(parts_data):
            if part.get('image'):
                safe_name = part.get('name', f'part_{i}').replace('/', '_').replace('\\', '_')
                img_name = f"part_{i:03d}_{safe_name[:30]}.png"
                img_path = images_dir / img_name
                if download_image(part['image'], img_path, timeout=60):
                    print(f"      ✓ 已下载：{img_name}")
    else:
        print(f"   ⚠️ 部件拆分失败")
        parts_data = []
    
    # 结构分析
    print("\n📊 进行结构分析...")
    structure_analysis = analyze_structure(results)
    results['structure_analysis'] = structure_analysis
    
    # 成本估算
    parts_count = len(parts_data) if parts_data else 1
    complexity = '中等'  # 可根据实际特征动态判断
    cost_estimate = generate_cost_estimate(parts_count, complexity)
    results['cost_estimate'] = cost_estimate
    
    # 保存结果
    results_file = OUTPUT_DIR / "analysis_results.json"
    with open(results_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    
    # 生成简要报告
    print("\n" + "=" * 60)
    print("📋 分析摘要")
    print("=" * 60)
    print(f"\n✅ 视图获取：{'成功' if results['views'] else '失败'}")
    print(f"✅ 爆炸图：{'成功' if results['exploded'] else '失败'}")
    print(f"✅ 部件拆分：{len(parts_data)} 个部件")
    
    print(f"\n🏗️ 结构复杂度：{complexity}")
    print(f"📦 零件数量：{parts_count}")
    
    print(f"\n💰 成本估算 (硅胶复模原型):")
    print(f"   材料成本：¥{cost_estimate['material_cost']:,}")
    print(f"   人工成本：¥{cost_estimate['labor_cost']:,}")
    print(f"   管理费用：¥{cost_estimate['overhead_cost']:,}")
    print(f"   ─────────────────")
    print(f"   预估总价：¥{cost_estimate['total_cost']:,}")
    
    print(f"\n📄 详细结果：{results_file}")
    print(f"🖼️ 图片目录：{images_dir}")
    
    # 工艺可行性结论
    print("\n" + "=" * 60)
    print("✅ 工艺可行性结论")
    print("=" * 60)
    
    if parts_count <= 10:
        print("\n✓ 可加工性：良好")
        print("  - 零件数量适中，适合硅胶复模工艺")
        print("  - 建议分件制作，后期组装")
    elif parts_count <= 30:
        print("\n✓ 可加工性：中等")
        print("  - 零件数量较多，需要仔细规划分模线")
        print("  - 建议评估是否可简化设计或合并零件")
    else:
        print("\n⚠ 可加工性：复杂")
        print("  - 零件数量多，硅胶复模成本高")
        print("  - 建议考虑小批量注塑或其他工艺")
    
    print("\n💡 优化建议:")
    print("  1. 检查倒扣结构，必要时增加滑块或斜顶")
    print("  2. 优化拔模角度 (建议≥3°) 以利于脱模")
    print("  3. 均匀壁厚设计，避免缩水变形")
    print("  4. 关键配合面预留加工余量")
    
    print("\n✨ 分析完成！")

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️ 用户中断")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ 错误：{e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
