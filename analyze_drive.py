#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
钉盘文件分析脚本
功能：
1. 递归扫描钉盘所有文件
2. 识别重复文件（基于文件名和大小）
3. 找出大容量文件并标注路径
4. 生成分析报告
"""

import subprocess
import json
import sys
from collections import defaultdict

def run_dws_command(args):
    """执行 dws 命令并返回 JSON 结果"""
    cmd = ['dws'] + args + ['--format', 'json']
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"命令执行失败：{' '.join(cmd)}", file=sys.stderr)
        print(f"错误：{result.stderr}", file=sys.stderr)
        return None
    
    try:
        data = json.loads(result.stdout)
        if data.get('success') and data.get('result'):
            return data['result']
        else:
            print(f"API 错误：{data.get('errorMsg', '未知错误')}", file=sys.stderr)
            return None
    except json.JSONDecodeError:
        print(f"JSON 解析失败：{result.stdout}", file=sys.stderr)
        return None

def scan_directory(parent_id=None, space_id=None, depth=0, max_depth=10):
    """递归扫描目录"""
    if depth > max_depth:
        return []
    
    args = ['drive', 'list', '--max', '50']
    if parent_id:
        args.extend(['--parent-id', parent_id])  # 使用 fileId 作为 parent-id
    if space_id:
        args.extend(['--space-id', space_id])
    
    result = run_dws_command(args)
    if not result:
        return []
    
    items = result.get('items', [])
    all_files = []
    
    for item in items:
        if item.get('type') == 'FOLDER':
            # 递归扫描子文件夹 - 使用 fileId 作为 parent-id
            sub_files = scan_directory(
                parent_id=item.get('fileId'),  # 改用 fileId
                space_id=item.get('spaceId', space_id),
                depth=depth + 1,
                max_depth=max_depth
            )
            all_files.extend(sub_files)
        elif item.get('type') == 'FILE':
            # 收集文件信息
            file_info = {
                'name': item.get('name'),
                'path': item.get('path', '/' + item.get('name')),
                'file_id': item.get('fileId'),
                'dentry_id': item.get('dentryId'),
                'size': item.get('fileSize', 0),
                'extension': item.get('extension', ''),
                'create_time': item.get('createTime'),
                'modify_time': item.get('modifyTime'),
                'space_id': item.get('spaceId', space_id)
            }
            all_files.append(file_info)
    
    return all_files

def find_duplicates(files):
    """查找重复文件（基于文件名和大小）"""
    # 按文件名 + 大小组合分组
    groups = defaultdict(list)
    for f in files:
        key = f"{f['name']}_{f['size']}"
        groups[key].append(f)
    
    # 返回有重复的组
    duplicates = {k: v for k, v in groups.items() if len(v) > 1}
    return duplicates

def format_size(size_bytes):
    """格式化文件大小"""
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.1f} KB"
    elif size_bytes < 1024 * 1024 * 1024:
        return f"{size_bytes / (1024 * 1024):.2f} MB"
    else:
        return f"{size_bytes / (1024 * 1024 * 1024):.2f} GB"

def analyze_files(files):
    """分析文件并生成报告"""
    print("=" * 80)
    print("钉盘文件分析报告")
    print("=" * 80)
    print(f"\n扫描文件总数：{len(files)}")
    
    # 计算总大小
    total_size = sum(f['size'] for f in files)
    print(f"文件总大小：{format_size(total_size)}")
    
    # 1. 找出大容量文件（>10MB）
    print("\n" + "=" * 80)
    print("📦 大容量文件（>10MB）")
    print("=" * 80)
    
    large_files = [f for f in files if f['size'] > 10 * 1024 * 1024]
    large_files.sort(key=lambda x: x['size'], reverse=True)
    
    if large_files:
        print(f"\n发现 {len(large_files)} 个大容量文件：\n")
        for i, f in enumerate(large_files[:20], 1):  # 显示前 20 个
            print(f"{i}. {f['name']}")
            print(f"   大小：{format_size(f['size'])}")
            print(f"   路径：{f['path']}")
            print(f"   修改时间：{f['modify_time']}")
            print()
    else:
        print("\n✅ 未发现大于 10MB 的文件")
    
    # 2. 找出重复文件
    print("\n" + "=" * 80)
    print("🔄 重复文件检测")
    print("=" * 80)
    
    duplicates = find_duplicates(files)
    
    if duplicates:
        print(f"\n发现 {len(duplicates)} 组重复文件：\n")
        for key, dup_files in list(duplicates.items())[:10]:  # 显示前 10 组
            file_name = dup_files[0]['name']
            file_size = format_size(dup_files[0]['size'])
            print(f"• {file_name} ({file_size}) - 重复 {len(dup_files)} 次")
            for f in dup_files:
                print(f"  - {f['path']}")
            print()
        
        # 计算可释放空间
        waste_space = sum(sum(f['size'] for f in group[1:]) for group in duplicates.values())
        print(f"💡 删除所有重复文件可释放空间：{format_size(waste_space)}")
    else:
        print("\n✅ 未发现重复文件")
    
    # 3. 按文件类型统计
    print("\n" + "=" * 80)
    print("📊 文件类型分布")
    print("=" * 80)
    
    type_stats = defaultdict(lambda: {'count': 0, 'size': 0})
    for f in files:
        ext = f['extension'] or '无扩展名'
        type_stats[ext]['count'] += 1
        type_stats[ext]['size'] += f['size']
    
    print(f"\n{'类型':<15} {'数量':>8} {'总大小':>15}")
    print("-" * 40)
    for ext, stats in sorted(type_stats.items(), key=lambda x: x[1]['size'], reverse=True)[:15]:
        print(f"{ext:<15} {stats['count']:>8} {format_size(stats['size']):>15}")
    
    # 4. 生成建议
    print("\n" + "=" * 80)
    print("💡 优化建议")
    print("=" * 80)
    
    recommendations = []
    
    if large_files:
        top_5_size = sum(f['size'] for f in large_files[:5])
        recommendations.append(
            f"1. 重点审查前 5 个大文件（共{format_size(top_5_size)}），评估是否可删除或转移到本地存储"
        )
    
    if duplicates:
        recommendations.append(
            f"2. 清理 {len(duplicates)} 组重复文件，预计可释放 {format_size(waste_space)} 空间"
        )
    
    # 检查临时文件
    temp_files = [f for f in files if '临时' in f['name'] or 'backup' in f['name'].lower() or '副本' in f['name']]
    if temp_files:
        recommendations.append(
            f"3. 发现 {len(temp_files)} 个临时/备份文件，建议审查后清理"
        )
    
    if not recommendations:
        recommendations.append("钉盘空间使用情况良好，无需特别优化")
    
    for rec in recommendations:
        print(f"\n{rec}")
    
    # 5. 导出详细数据
    output_file = 'drive_analysis.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump({
            'summary': {
                'total_files': len(files),
                'total_size': total_size,
                'large_files_count': len(large_files),
                'duplicate_groups': len(duplicates)
            },
            'large_files': large_files,
            'duplicates': {k: v for k, v in list(duplicates.items())[:20]},
            'all_files': files
        }, f, ensure_ascii=False, indent=2)
    
    print(f"\n📄 详细数据已导出到：{output_file}")
    print("=" * 80)

if __name__ == '__main__':
    print("开始扫描钉盘...")
    files = scan_directory()
    
    if files:
        print(f"扫描完成，共发现 {len(files)} 个文件")
        analyze_files(files)
    else:
        print("未扫描到任何文件，请检查网络连接或钉钉授权状态")
