#!/usr/bin/env python3
"""
钉钉群聊图片和视频导出工具

用法:
    python export_group_media.py --query "群名称" --time "2026-03-01 00:00:00"
    python export_group_media.py --group "群 ID" --time "2026-03-01 00:00:00" --output media.json
"""

import sys
import json
import subprocess
import argparse
import re
from typing import List, Any, Optional, Dict
from datetime import datetime


def run_dws(args: List[str], dry_run: bool = False) -> Optional[Any]:
    """执行 dws 命令并返回 JSON 结果"""
    cmd = ['dws'] + args
    if dry_run:
        print(f"[dry-run] {' '.join(cmd)}")
        return None
    try:
        result = subprocess.run(
            cmd, capture_output=True, text=True, timeout=120
        )
        if result.returncode != 0:
            print(f"错误：{result.stderr.strip()}", file=sys.stderr)
            return None
        return json.loads(result.stdout)
    except (subprocess.TimeoutExpired, json.JSONDecodeError,
            FileNotFoundError) as e:
        print(f"错误：{e}", file=sys.stderr)
        return None


def search_group(query: str, dry_run: bool = False) -> Optional[str]:
    """搜索群聊并返回 openConversationId"""
    data = run_dws([
        'chat', 'search',
        '--query', query, '--format', 'json',
    ], dry_run=dry_run)
    if dry_run:
        return '<CONV_ID>'
    if not data:
        return None
    
    groups = (data if isinstance(data, list)
              else data.get('result', {}).get('value', []))
    if not groups:
        print(f"未找到群聊：{query}")
        return None
    
    g = groups[0]
    name = g.get('title') or g.get('name', '未知')
    conv_id = g.get('openConversationId') or g.get('id')
    member_count = g.get('memberCount', '?')
    print(f"✓ 找到群聊：{name} ({member_count}人)")
    return conv_id


def extract_media_info(content: str) -> Dict[str, Any]:
    """从消息内容中提取媒体信息"""
    media_info = {
        'has_image': False,
        'has_video': False,
        'has_file': False,
        'has_link': False,
        'images': [],
        'videos': [],
        'files': [],
        'links': []
    }
    
    # 提取图片 ![image](@mediaId)
    image_pattern = r'!\[image\]\(([@\w]+)\)'
    images = re.findall(image_pattern, content)
    if images:
        media_info['has_image'] = True
        media_info['images'] = images
    
    # 提取视频 ![video](@mediaId)
    video_pattern = r'!\[video\]\(([@\w]+)\)'
    videos = re.findall(video_pattern, content)
    if videos:
        media_info['has_video'] = True
        media_info['videos'] = videos
    
    # 提取 DingTalk 链接
    link_pattern = r'\[([^\]]+)\]\((dingtalk://[^)]+)\)'
    links = re.findall(link_pattern, content)
    if links:
        media_info['has_link'] = True
        media_info['links'] = [{'text': text, 'url': url} for text, url in links]
    
    # 提取 HTTPS 链接
    https_pattern = r'\[([^\]]+)\]\((https://[^)]+)\)'
    https_links = re.findall(https_pattern, content)
    if https_links:
        media_info['has_link'] = True
        media_info['links'].extend([{'text': text, 'url': url} for text, url in https_links])
    
    return media_info


def classify_message(message: Dict) -> str:
    """判断消息类型"""
    content = message.get('content', '')
    
    # 检查是否包含媒体标记
    if '![image]' in content:
        return 'image'
    elif '![video]' in content:
        return 'video'
    elif 'dingtalk://' in content or 'https://' in content:
        # 检查是否是文件卡片
        if '文件' in content or 'attachment' in content.lower():
            return 'file'
        return 'link'
    else:
        return 'text'


def main():
    parser = argparse.ArgumentParser(
        description='导出钉钉群聊中的图片和视频'
    )
    parser.add_argument('--group', help='群聊 openconversation_id')
    parser.add_argument('--query', help='按群名搜索')
    parser.add_argument(
        '--time', required=True,
        help='起始时间 yyyy-MM-dd HH:mm:ss',
    )
    parser.add_argument(
        '--no-forward', action='store_true',
        help='拉给定时间之前的消息 (默认拉给定时间之后)',
    )
    parser.add_argument(
        '--limit', type=int, default=0,
        help='返回条数 (不传则不限制)',
    )
    parser.add_argument('--output', default='', help='输出 JSON 文件')
    parser.add_argument('--media-only', action='store_true', 
                       help='只导出包含媒体（图片/视频）的消息')
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()

    # 获取群 ID
    conv_id = args.group
    if not conv_id:
        if not args.query:
            print('错误：需要 --group 或 --query 参数')
            sys.exit(1)
        print(f'🔍 搜索群聊：{args.query}')
        conv_id = search_group(args.query, args.dry_run)
        if not conv_id and not args.dry_run:
            sys.exit(1)

    # 拉取消息
    print(f'📥 拉取消息 (起始：{args.time})...')
    cmd_args = [
        'chat', 'message', 'list',
        '--group', conv_id or '<CONV_ID>',
        '--time', args.time,
        '--format', 'json',
    ]
    if args.no_forward:
        cmd_args.append('--forward=false')
    if args.limit > 0:
        cmd_args.extend(['--limit', str(args.limit)])
    
    data = run_dws(cmd_args, dry_run=args.dry_run)

    if args.dry_run:
        return
    if not data:
        print('未拉取到消息')
        return

    messages = (data if isinstance(data, list)
                else data.get('result', {}).get('messages', []))

    # 处理消息
    print(f'📊 分析 {len(messages)} 条消息...')
    
    export_data = {
        'exportTime': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'groupId': conv_id,
        'groupName': args.query or conv_id,
        'timeRange': args.time,
        'totalMessages': len(messages),
        'mediaStats': {
            'images': 0,
            'videos': 0,
            'links': 0,
            'files': 0,
            'text': 0
        },
        'messages': []
    }

    for msg in messages:
        content = msg.get('content', '')
        sender = msg.get('sender') or msg.get('senderNick', '未知')
        create_time = msg.get('createTime') or msg.get('createAt', '')
        
        # 提取媒体信息
        media_info = extract_media_info(content)
        msg_type = classify_message(msg)
        
        # 更新统计
        if msg_type == 'image':
            export_data['mediaStats']['images'] += 1
        elif msg_type == 'video':
            export_data['mediaStats']['videos'] += 1
        elif msg_type == 'link':
            export_data['mediaStats']['links'] += 1
        elif msg_type == 'file':
            export_data['mediaStats']['files'] += 1
        else:
            export_data['mediaStats']['text'] += 1
        
        # 如果只需要媒体消息，跳过纯文本
        if args.media_only and msg_type == 'text':
            continue
        
        # 构建导出记录
        record = {
            'sender': sender,
            'createTime': create_time,
            'messageType': msg_type,
            'content': content,
            'media': media_info
        }
        
        export_data['messages'].append(record)

    # 输出结果
    total_exported = len(export_data['messages'])
    print(f'\n📈 统计信息:')
    print(f'  总消息数：{export_data["totalMessages"]}')
    print(f'  🖼️  图片：{export_data["mediaStats"]["images"]} 条')
    print(f'  🎬 视频：{export_data["mediaStats"]["videos"]} 条')
    print(f'  🔗 链接：{export_data["mediaStats"]["links"]} 条')
    print(f'  📎 文件：{export_data["mediaStats"]["files"]} 条')
    print(f'  💬 文本：{export_data["mediaStats"]["text"]} 条')
    
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            json.dump(export_data, f, ensure_ascii=False, indent=2)
        print(f'\n✓ 已导出 {total_exported} 条消息到 {args.output}')
    else:
        # 简要预览
        print(f'\n📋 最近 5 条媒体消息:')
        media_msgs = [m for m in export_data['messages'] if m['messageType'] in ['image', 'video']]
        for msg in media_msgs[:5]:
            preview = msg['content'][:60].replace('\n', ' ')
            print(f"  [{msg['createTime']}] {msg['sender']} ({msg['messageType']}): {preview}...")


if __name__ == '__main__':
    main()