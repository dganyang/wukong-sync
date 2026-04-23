#!/usr/bin/env python3
"""
自动生成周报脚本
每周五下午 16:20 执行，从钉钉听记、AI 表格、聊天、文档中提取本周工作内容
生成周报并提交到钉钉日志

用法:
    python generate_weekly_report.py [--dry-run] [--week-start YYYY-MM-DD]
"""

import sys
import json
import subprocess
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional
import argparse


def run_dws(args: List[str], dry_run: bool = False) -> Optional[Any]:
    """执行 dws 命令并返回 JSON 结果"""
    cmd = ['dws'] + args + ['--format', 'json']
    
    if dry_run:
        print(f"[dry-run] {' '.join(cmd)}")
        return None
    
    try:
        result = subprocess.run(
            cmd, capture_output=True, text=True, timeout=120
        )
        if result.returncode != 0:
            print(f"⚠️  命令失败：{' '.join(cmd[:5])}...", file=sys.stderr)
            print(f"   错误：{result.stderr.strip()}", file=sys.stderr)
            return None
        return json.loads(result.stdout)
    except (subprocess.TimeoutExpired, json.JSONDecodeError, FileNotFoundError) as e:
        print(f"⚠️  执行错误：{e}", file=sys.stderr)
        return None


def get_week_range(reference_date: Optional[datetime] = None) -> tuple:
    """获取本周一和周日的日期"""
    if reference_date is None:
        reference_date = datetime.now()
    
    # 本周一（周一为 0）
    monday = reference_date - timedelta(days=reference_date.weekday())
    monday = monday.replace(hour=0, minute=0, second=0)
    
    # 本周日
    sunday = monday + timedelta(days=6)
    sunday = sunday.replace(hour=23, minute=59, second=59)
    
    return monday, sunday


def to_iso(dt: datetime) -> str:
    """转换为 ISO-8601 格式"""
    return dt.strftime('%Y-%m-%dT%H:%M:%S+08:00')


def fetch_minutes(monday: datetime, sunday: datetime, dry_run: bool = False) -> List[Dict]:
    """获取本周听记列表及摘要"""
    print("\n📋 正在获取本周听记...")
    
    data = run_dws([
        'minutes', 'list', 'all',
        '--start', to_iso(monday),
        '--end', to_iso(sunday),
        '--max', '50'
    ], dry_run=dry_run)
    
    if not data:
        print("  ⚠️  未获取到听记数据")
        return []
    
    minutes_list = data if isinstance(data, list) else data.get('result', [])
    if not minutes_list:
        print("  ✅ 本周暂无听记")
        return []
    
    print(f"  📝 找到 {len(minutes_list)} 篇听记")
    
    # 获取每篇听记的摘要
    summaries = []
    for m in minutes_list[:10]:  # 最多处理 10 篇
        task_uuid = m.get('taskUuid') or m.get('id', '')
        if not task_uuid:
            continue
        
        summary_data = run_dws(['minutes', 'get', 'summary', '--id', task_uuid], dry_run=dry_run)
        if summary_data:
            summaries.append({
                'title': m.get('title', '听记'),
                'time': m.get('startTime', ''),
                'summary': summary_data.get('summary', '') if isinstance(summary_data, dict) else str(summary_data)
            })
    
    return summaries


def fetch_aitable_data(dry_run: bool = False) -> List[Dict]:
    """获取 AI 表格中的任务进度数据"""
    print("\n📊 正在获取 AI 表格数据...")
    
    # 搜索项目相关的表格
    bases = run_dws(['aitable', 'base', 'search', '--query', '项目'], dry_run=dry_run)
    
    if not bases:
        print("  ⚠️  未找到项目相关的 AI 表格")
        return []
    
    base_list = bases if isinstance(bases, list) else bases.get('result', [])
    if not base_list:
        print("  ✅ 未找到相关表格")
        return []
    
    print(f"  📁 找到 {len(base_list)} 个相关表格")
    
    # 获取每个表格的任务数据
    tasks_summary = []
    for base in base_list[:3]:  # 最多处理 3 个表格
        base_id = base.get('baseId') or base.get('id', '')
        if not base_id:
            continue
        
        # 获取表格详情
        base_info = run_dws(['aitable', 'base', 'get', '--base-id', base_id], dry_run=dry_run)
        if not base_info:
            continue
        
        tables = base_info.get('tables', [])
        for table in tables:
            table_id = table.get('tableId') or table.get('id', '')
            if not table_id:
                continue
            
            # 查询记录
            records_data = run_dws([
                'aitable', 'record', 'query',
                '--base-id', base_id,
                '--table-id', table_id,
                '--limit', '50'
            ], dry_run=dry_run)
            
            if records_data:
                records = records_data if isinstance(records_data, list) else records_data.get('result', [])
                if records:
                    tasks_summary.append({
                        'base_name': base_info.get('baseName', '表格'),
                        'table_name': table.get('tableName', '数据表'),
                        'total_records': len(records),
                        'sample_records': records[:5]  # 取前 5 条作为示例
                    })
    
    return tasks_summary


def fetch_docs(monday: datetime, sunday: datetime, dry_run: bool = False) -> List[Dict]:
    """获取本周创建的文档"""
    print("\n📄 正在获取本周文档...")
    
    # 注意：doc list 命令可能需要调整参数
    # 这里使用简化的方式，实际可能需要根据具体 API 调整
    print("  ⚠️  文档获取功能待完善（需要 doc list API 支持）")
    return []


def generate_report_content(minutes_data: List[Dict], tasks_data: List[Dict], 
                           docs_data: List[Dict], week_start: datetime, 
                           week_end: datetime) -> str:
    """生成周报内容"""
    
    report = f"""## 📅 本周工作总结 ({week_start.strftime('%m.%d')} - {week_end.strftime('%m.%d')})

"""
    
    # 一、本周主要工作
    report += "### 一、本周主要工作\n\n"
    
    if minutes_data:
        report += "**会议与讨论：**\n"
        for i, m in enumerate(minutes_data, 1):
            title = m.get('title', '会议')
            # 简化标题，去掉时间戳
            if '听记' in title or ':' in title:
                title = title.split(':')[-1].strip()
            report += f"- {title}\n"
        report += "\n"
    else:
        report += "**会议与讨论：** 本周无会议记录\n\n"
    
    if tasks_data:
        report += "**项目进展：**\n"
        for t in tasks_data:
            base_name = t.get('base_name', '项目')
            total = t.get('total_records', 0)
            report += f"- {base_name}：共 {total} 项任务\n"
        report += "\n"
    else:
        report += "**项目进展：** 暂无项目数据\n\n"
    
    # 二、任务进度
    report += "### 二、任务进度\n\n"
    
    if tasks_data:
        for t in tasks_data:
            base_name = t.get('base_name', '项目')
            table_name = t.get('table_name', '任务表')
            total = t.get('total_records', 0)
            report += f"**{base_name} - {table_name}**\n"
            report += f"- 任务总数：{total}\n"
            
            # 分析任务状态（如果有状态字段）
            sample = t.get('sample_records', [])
            if sample:
                report += "- 部分任务：\n"
                for rec in sample[:3]:
                    cells = rec.get('cells', {})
                    # 尝试提取任务名称
                    task_name = "未知任务"
                    status = "进行中"
                    for key, val in cells.items():
                        if isinstance(val, str) and len(val) < 50:
                            task_name = val
                            break
                    report += f"  - {task_name}\n"
            report += "\n"
    else:
        report += "暂无详细任务数据\n\n"
    
    # 三、下周计划
    report += "### 三、下周工作计划\n\n"
    report += "1. 跟进本周未完成事项\n"
    report += "2. 推进重点项目进度\n"
    report += "3. 处理临时紧急任务\n\n"
    
    # 四、需要协调的事项
    report += "### 四、需要协调与支持\n\n"
    report += "暂无特殊事项\n"
    
    return report


def get_report_template_id(template_name: str = "周报") -> Optional[str]:
    """获取日志模板 ID"""
    print("\n📋 正在获取日志模板...")
    
    templates = run_dws(['report', 'template', 'list'])
    if not templates:
        print("  ⚠️  无法获取日志模板列表")
        return None
    
    template_list = templates if isinstance(templates, list) else templates.get('result', [])
    
    # 查找周报模板
    for t in template_list:
        name = t.get('templateName') or t.get('name', '')
        if template_name in name:
            template_id = t.get('templateId') or t.get('id', '')
            print(f"  ✅ 找到模板：{name}")
            return template_id
    
    # 如果没有找到周报模板，使用第一个模板
    if template_list:
        template_id = template_list[0].get('templateId') or template_list[0].get('id', '')
        print(f"  ⚠️  未找到「周报」模板，使用默认模板：{template_list[0].get('templateName', '未知')}")
        return template_id
    
    return None


def get_template_details(template_id: str) -> Optional[Dict]:
    """获取模板详情（字段定义）"""
    # 注意：需要通过 template detail 命令获取字段结构
    # 这里简化处理，使用通用字段格式
    return {
        'templateId': template_id,
        'fields': [
            {'key': '本周工作', 'sort': '0', 'type': '1'},
            {'key': '任务进度', 'sort': '1', 'type': '1'},
            {'key': '下周计划', 'sort': '2', 'type': '1'}
        ]
    }


def submit_report(content: str, template_id: str, dry_run: bool = False) -> bool:
    """提交周报"""
    print("\n📤 正在提交周报...")
    
    # 构建日志内容（根据模板字段调整）
    # 注意：实际需要根据 template detail 返回的字段结构来构建
    contents = json.dumps([
        {
            'key': '本周工作',
            'sort': '0',
            'content': content,
            'contentType': 'markdown',
            'type': '1'
        }
    ], ensure_ascii=False)
    
    if dry_run:
        print(f"[dry-run] dws report create --template-id {template_id} --contents '{contents}'")
        return True
    
    result = run_dws([
        'report', 'create',
        '--template-id', template_id,
        '--contents', contents
    ], dry_run=dry_run)
    
    if result:
        report_id = result.get('reportId') or result.get('id', '')
        print(f"  ✅ 周报提交成功！ID: {report_id}")
        return True
    else:
        print("  ⚠️  周报提交失败")
        return False


def main():
    parser = argparse.ArgumentParser(description='自动生成周报')
    parser.add_argument('--dry-run', action='store_true', help='模拟运行，不实际提交')
    parser.add_argument('--week-start', type=str, help='指定周起始日期 (YYYY-MM-DD)')
    args = parser.parse_args()
    
    print("=" * 60)
    print("🤖 乾润科技 AI 周报生成器")
    print("=" * 60)
    
    # 确定本周范围
    if args.week_start:
        try:
            reference_date = datetime.strptime(args.week_start, '%Y-%m-%d')
        except ValueError:
            print(f"⚠️  日期格式错误：{args.week_start}")
            reference_date = datetime.now()
    else:
        reference_date = datetime.now()
    
    monday, sunday = get_week_range(reference_date)
    print(f"\n📅 统计周期：{monday.strftime('%Y-%m-%d')} (周一) - {sunday.strftime('%Y-%m-%d')} (周日)")
    
    # 1. 获取听记数据
    minutes_data = fetch_minutes(monday, sunday, dry_run=args.dry_run)
    
    # 2. 获取 AI 表格数据
    tasks_data = fetch_aitable_data(dry_run=args.dry_run)
    
    # 3. 获取文档数据
    docs_data = fetch_docs(monday, sunday, dry_run=args.dry_run)
    
    # 4. 生成周报内容
    print("\n📝 正在生成周报内容...")
    report_content = generate_report_content(
        minutes_data, tasks_data, docs_data, monday, sunday
    )
    
    print("\n" + "=" * 60)
    print("📋 周报预览:")
    print("=" * 60)
    print(report_content)
    print("=" * 60)
    
    # 5. 获取模板并提交
    if not args.dry_run:
        template_id = get_report_template_id("周报")
        
        if template_id:
            success = submit_report(report_content, template_id, dry_run=args.dry_run)
            if success:
                print("\n✅ 周报生成完成！")
                sys.exit(0)
        else:
            print("\n⚠️  无法获取日志模板，周报未提交")
            print("💡 建议：请先在钉钉中创建一个「周报」日志模板")
            sys.exit(1)
    else:
        print("\n[dry-run] 模拟运行完成，未实际提交周报")
        sys.exit(0)


if __name__ == '__main__':
    main()
