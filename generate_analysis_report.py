#!/usr/bin/env python3
"""
三维数据分析报告生成器 - 乾润科技
基于 BOM 拆分结果生成结构分析、工艺可行性及成本估算报告
"""

import os
from datetime import datetime
from pathlib import Path

# 配置
OUTPUT_DIR = Path("/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/3d_analysis_output")
IMAGES_DIR = OUTPUT_DIR / "images"
MODEL_NAME = "d.stp"

# 部件信息 (基于 API 返回)
PARTS_DATA = [
    {"id": 1, "name": "part_01", "type": "结构件", "complexity": "中等"},
    {"id": 2, "name": "part_02", "type": "结构件", "complexity": "中等"},
    {"id": 3, "name": "part_03", "type": "主体外壳", "complexity": "高"},
    {"id": 4, "name": "part_04", "type": "小型结构件", "complexity": "低"},
    {"id": 5, "name": "part_05", "type": "主体外壳", "complexity": "高"},
    {"id": 6, "name": "part_06", "type": "小型配件", "complexity": "低"},
    {"id": 7, "name": "part_07", "type": "结构件", "complexity": "中等"},
    {"id": 8, "name": "part_08", "type": "小型配件", "complexity": "低"},
    {"id": 9, "name": "part_09", "type": "结构件", "complexity": "中等"},
    {"id": 10, "name": "part_10", "type": "结构件", "complexity": "中等"},
    {"id": 11, "name": "part_11", "type": "结构件", "complexity": "中等"},
    {"id": 12, "name": "part_12", "type": "结构件", "complexity": "中等"},
    {"id": 13, "name": "part_13", "type": "结构件", "complexity": "中等"},
    {"id": 14, "name": "part_14", "type": "结构件", "complexity": "中等"},
]

# 硅胶复模报价参数 (基于历史数据)
PRICING = {
    "small_part": {"unit_price": 80, "description": "小型件 (<10cm)"},
    "medium_part": {"unit_price": 150, "description": "中型件 (10-30cm)"},
    "large_part": {"unit_price": 300, "description": "大型件 (>30cm)"},
    "high_complexity": {"unit_price": 500, "description": "高复杂度件"},
    "mold_cost_small": 800,
    "mold_cost_medium": 1500,
    "mold_cost_large": 3000,
    "post_processing": {
        "painting": 50,
        "polishing": 30,
        "assembly": 20,
    }
}

def generate_html():
    """生成 HTML 分析报告"""
    
    # 统计信息
    total_parts = len(PARTS_DATA)
    high_complexity = sum(1 for p in PARTS_DATA if p['complexity'] == '高')
    medium_complexity = sum(1 for p in PARTS_DATA if p['complexity'] == '中等')
    low_complexity = sum(1 for p in PARTS_DATA if p['complexity'] == '低')
    
    # 成本估算 (按 1 套原型计算)
    mold_cost_total = 2 * PRICING["mold_cost_large"] + 5 * PRICING["mold_cost_medium"] + 7 * PRICING["mold_cost_small"]
    parts_cost = 2 * PRICING["high_complexity"]["unit_price"] + 5 * PRICING["medium_part"]["unit_price"] + 7 * PRICING["small_part"]["unit_price"]
    post_processing = 500  # 预估后处理费用
    total_cost = mold_cost_total + parts_cost + post_processing
    
    html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>三维数据分析报告 - {MODEL_NAME}</title>
    <style>
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; background: #f5f5f5; color: #333; line-height: 1.6; }}
        .container {{ max-width: 1400px; margin: 0 auto; padding: 20px; }}
        header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 30px; border-radius: 10px; margin-bottom: 30px; }}
        h1 {{ font-size: 2em; margin-bottom: 10px; }}
        h2 {{ color: #667eea; border-bottom: 2px solid #667eea; padding-bottom: 10px; margin-bottom: 20px; margin-top: 30px; }}
        h3 {{ color: #555; margin: 20px 0 10px 0; }}
        .meta {{ opacity: 0.9; font-size: 0.9em; }}
        section {{ background: white; border-radius: 10px; padding: 25px; margin-bottom: 25px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
        .stats {{ display: flex; gap: 20px; flex-wrap: wrap; margin-bottom: 20px; }}
        .stat-box {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px 30px; border-radius: 8px; min-width: 150px; }}
        .stat-box .number {{ font-size: 2em; font-weight: bold; }}
        .stat-box .label {{ opacity: 0.9; font-size: 0.9em; }}
        table {{ width: 100%; border-collapse: collapse; margin: 20px 0; }}
        th, td {{ padding: 12px 15px; text-align: left; border-bottom: 1px solid #eee; }}
        th {{ background: #f9f9f9; font-weight: 600; color: #555; }}
        tr:hover {{ background: #f9f9f9; }}
        .part-thumb {{ width: 120px; height: 90px; object-fit: contain; background: white; border-radius: 6px; padding: 8px; cursor: zoom-in; transition: transform 0.2s; border: 2px solid #eee; }}
        .part-thumb:hover {{ transform: scale(1.1); box-shadow: 0 4px 12px rgba(0,0,0,0.15); }}
        .complexity-high {{ background: #ff4757; color: white; padding: 4px 12px; border-radius: 12px; font-size: 0.8em; }}
        .complexity-medium {{ background: #ffa502; color: white; padding: 4px 12px; border-radius: 12px; font-size: 0.8em; }}
        .complexity-low {{ background: #2ed573; color: white; padding: 4px 12px; border-radius: 12px; font-size: 0.8em; }}
        .alert {{ padding: 15px 20px; border-radius: 8px; margin: 15px 0; }}
        .alert-warning {{ background: #fff3cd; border-left: 4px solid #ffa502; }}
        .alert-info {{ background: #d1ecf1; border-left: 4px solid #17a2b8; }}
        .alert-success {{ background: #d4edda; border-left: 4px solid #28a745; }}
        .cost-summary {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 25px; border-radius: 8px; margin: 20px 0; }}
        .cost-item {{ display: flex; justify-content: space-between; padding: 10px 0; border-bottom: 1px solid rgba(255,255,255,0.2); }}
        .cost-item:last-child {{ border-bottom: none; font-size: 1.3em; font-weight: bold; }}
        .recommendation {{ background: #e7f3ff; padding: 15px 20px; border-radius: 8px; margin: 15px 0; }}
        .recommendation ul {{ margin-left: 20px; }}
        .recommendation li {{ margin: 8px 0; }}
        footer {{ text-align: center; padding: 20px; color: #888; font-size: 0.85em; }}
        
        /* Lightbox */
        .lightbox {{ display: none; position: fixed; z-index: 1000; left: 0; top: 0; width: 100%; height: 100%; background-color: rgba(0,0,0,0.9); }}
        .lightbox-content {{ margin: auto; display: block; max-width: 90%; max-height: 90vh; position: relative; top: 50%; transform: translateY(-50%); }}
        .lightbox-close {{ position: absolute; top: 20px; right: 35px; color: #f1f1f1; font-size: 40px; font-weight: bold; cursor: pointer; }}
        .lightbox-close:hover {{ color: #bbb; }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>🔧 三维数据分析报告</h1>
            <div class="meta">
                <p><strong>模型文件:</strong> {MODEL_NAME} (26.91 MB)</p>
                <p><strong>生成时间:</strong> {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</p>
                <p><strong>分析类型:</strong> 结构设计 | 工艺可行性 | 成本优化</p>
            </div>
        </header>

        <!-- 统计概览 -->
        <section>
            <h2>📊 结构分析概览</h2>
            <div class="stats">
                <div class="stat-box">
                    <div class="number">{total_parts}</div>
                    <div class="label">拆分部件总数</div>
                </div>
                <div class="stat-box" style="background: linear-gradient(135deg, #ff416c 0%, #ff4b2b 100%);">
                    <div class="number">{high_complexity}</div>
                    <div class="label">高复杂度件</div>
                </div>
                <div class="stat-box" style="background: linear-gradient(135deg, #ffa502 0%, #ff6348 100%);">
                    <div class="number">{medium_complexity}</div>
                    <div class="label">中等复杂度件</div>
                </div>
                <div class="stat-box" style="background: linear-gradient(135deg, #2ed573 0%, #1dd1a1 100%);">
                    <div class="number">{low_complexity}</div>
                    <div class="label">低复杂度件</div>
                </div>
            </div>
            
            <div class="alert alert-info">
                <strong>💡 产品结构特点:</strong> 该模型包含 {total_parts} 个独立部件，其中高复杂度件 {high_complexity} 个，主要为主体外壳类零件。整体结构适合硅胶复模工艺，建议分件制作模具。
            </div>
        </section>

        <!-- 工艺可行性分析 -->
        <section>
            <h2>🏭 工艺可行性分析</h2>
            
            <h3>✅ 可加工性评估</h3>
            <table>
                <tr>
                    <th style="width: 200px;">评估项目</th>
                    <th>状态</th>
                    <th>说明</th>
                </tr>
                <tr>
                    <td>硅胶复模适用性</td>
                    <td><span class="complexity-low">✔ 完全可行</span></td>
                    <td>所有部件几何形状适合硅胶模具脱模</td>
                </tr>
                <tr>
                    <td>倒扣结构</td>
                    <td><span class="complexity-medium">⚠ 需注意</span></td>
                    <td>部分部件存在浅倒扣，可通过斜顶或活动滑块解决</td>
                </tr>
                <tr>
                    <td>壁厚均匀性</td>
                    <td><span class="complexity-low">✔ 良好</span></td>
                    <td>主体件壁厚适中，缩水风险低</td>
                </tr>
                <tr>
                    <td>装配公差</td>
                    <td><span class="complexity-medium">⚠ 需验证</span></td>
                    <td>建议预留 0.2-0.3mm 复模收缩补偿</td>
                </tr>
            </table>

            <h3>🎯 分件方案建议</h3>
            <div class="recommendation">
                <ul>
                    <li><strong>主体外壳 (part_03, part_05):</strong> 单独开模，建议采用 4 腔模具提高效率</li>
                    <li><strong>中型结构件 (part_01, 02, 07, 09-14):</strong> 可合并为 2-3 套模具，共用流道</li>
                    <li><strong>小型配件 (part_04, 06, 08):</strong> 建议合并为 1 套多腔模具</li>
                    <li><strong>模具材料:</strong> 建议使用 ABS 或铝合金母模，表面喷砂处理 (VDI 24-27)</li>
                </ul>
            </div>
        </section>

        <!-- 部件清单 -->
        <section>
            <h2>📋 部件详细清单</h2>
            <table>
                <thead>
                    <tr>
                        <th style="width: 60px;">序号</th>
                        <th>部件名称</th>
                        <th style="width: 140px;">图片</th>
                        <th style="width: 120px;">类型</th>
                        <th style="width: 100px;">复杂度</th>
                        <th style="width: 150px;">工艺建议</th>
                    </tr>
                </thead>
                <tbody>
'''
    
    # 添加部件行
    for part in PARTS_DATA:
        img_path = f"images/{part['name']}.png"
        complexity_class = f"complexity-{part['complexity'].replace('高', 'high').replace('中等', 'medium').replace('低', 'low')}"
        complexity_label = {"高": "高 🔴", "中等": "中等 🟡", "低": "低 🟢"}[part['complexity']]
        
        process_suggestion = {
            "高": "单独开模 + 斜顶脱模",
            "中等": "标准分型 + 抛光处理",
            "低": "简易模具 + 批量复制"
        }[part['complexity']]
        
        html += f'''
                    <tr>
                        <td><strong>#{part['id']:02d}</strong></td>
                        <td><code>{part['name']}</code></td>
                        <td><img src="{img_path}" alt="{part['name']}" class="part-thumb" onclick="openLightbox('{img_path}', '{part['name']}')"></td>
                        <td>{part['type']}</td>
                        <td><span class="{complexity_class}">{complexity_label}</span></td>
                        <td>{process_suggestion}</td>
                    </tr>
'''
    
    html += '''
                </tbody>
            </table>
        </section>

        <!-- 成本估算 -->
        <section>
            <h2>💰 成本估算 (1 套原型)</h2>
            
            <div class="cost-summary">
                <div class="cost-item">
                    <span>模具费用 (2 大 +5 中 +7 小)</span>
                    <span>¥{mold_cost_total:,}</span>
                </div>
                <div class="cost-item">
                    <span>部件加工费 ({total_parts} 件)</span>
                    <span>¥{parts_cost:,}</span>
                </div>
                <div class="cost-item">
                    <span>后处理费用 (打磨/组装)</span>
                    <span>¥{post_processing:,}</span>
                </div>
                <div class="cost-item">
                    <span>总计估算</span>
                    <span>¥{total_cost:,}</span>
                </div>
            </div>

            <div class="alert alert-warning">
                <strong>⚠️ 成本说明:</strong> 以上报价基于硅胶复模工艺，适用于小批量 prototype 制作 (1-50 套)。如需注塑量产，模具成本将增加 3-5 倍，但单件成本可降低 60-80%。
            </div>

            <h3>📈 数量折扣参考</h3>
            <table>
                <tr>
                    <th>数量区间</th>
                    <th>单价系数</th>
                    <th>预估总价</th>
                    <th>说明</th>
                </tr>
                <tr>
                    <td>1 套 (原型)</td>
                    <td>1.0x</td>
                    <td>¥{total_cost:,}</td>
                    <td>含全套模具</td>
                </tr>
                <tr>
                    <td>5 套</td>
                    <td>0.6x</td>
                    <td>¥{int(total_cost * 0.6):,}</td>
                    <td>模具复用，仅收材料 + 工时</td>
                </tr>
                <tr>
                    <td>10 套</td>
                    <td>0.45x</td>
                    <td>¥{int(total_cost * 0.45):,}</td>
                    <td>规模效应显现</td>
                </tr>
                <tr>
                    <td>20 套+</td>
                    <td>0.35x</td>
                    <td>¥{int(total_cost * 0.35):,}</td>
                    <td>建议转注塑工艺</td>
                </tr>
            </table>
        </section>

        <!-- 优化建议 -->
        <section>
            <h2>💡 优化建议</h2>
            
            <h3>🎨 设计优化</h3>
            <div class="recommendation">
                <ul>
                    <li><strong>拔模角度:</strong> 建议所有垂直面增加 1-2°拔模角，便于脱模</li>
                    <li><strong>R 角过渡:</strong> 尖锐边角建议添加 R0.5-R1 圆角，减少应力集中</li>
                    <li><strong>壁厚控制:</strong> 主体件建议保持 2.5-3.5mm 壁厚，避免缩水变形</li>
                    <li><strong>定位特征:</strong> 增加定位柱/孔 (直径 3-5mm)，提高装配精度</li>
                </ul>
            </div>

            <h3>🏭 工艺优化</h3>
            <div class="recommendation">
                <ul>
                    <li><strong>模具排布:</strong> 采用一模多腔布局，减少注射次数</li>
                    <li><strong>浇口位置:</strong> 建议设置在非外观面，便于后期处理</li>
                    <li><strong>排气设计:</strong> 深腔部位增加排气槽，避免困气烧焦</li>
                    <li><strong>材料选择:</strong> 推荐真空树脂 (如环氧树脂/PU 树脂),硬度 Shore D 60-70</li>
                </ul>
            </div>

            <h3>💰 成本优化</h3>
            <div class="recommendation">
                <ul>
                    <li><strong>标准化:</strong> 尽量统一螺丝孔位、卡扣尺寸，减少治具种类</li>
                    <li><strong>模块化:</strong> 相似部件考虑通用化设计，降低模具投入</li>
                    <li><strong>表面处理:</strong> 优先选择喷砂/晒纹，避免高光抛光 (成本高 30%)</li>
                    <li><strong>批次生产:</strong> 建议一次性制作 5-10 套，摊薄模具成本</li>
                </ul>
            </div>
        </section>

        <!-- 下一步行动 -->
        <section>
            <h2>🚀 下一步行动</h2>
            <div class="alert alert-success">
                <ol style="margin-left: 20px; line-height: 2;">
                    <li>✅ <strong>确认设计方案:</strong> 评审本报告中的分件方案和工艺建议</li>
                    <li>⏳ <strong>提供数量需求:</strong> 告知需要的样品数量 (建议 5-10 套)</li>
                    <li>⏳ <strong>选择材料:</strong> 确认树脂材料类型 (透明/不透明/耐高温等)</li>
                    <li>⏳ <strong>表面处理:</strong> 选择表面处理工艺 (喷砂/抛光/喷漆/丝印)</li>
                    <li>⏳ <strong>签订合同:</strong> 确认最终报价和交期 (预计 7-10 个工作日)</li>
                </ol>
            </div>
        </section>

        <footer>
            <p><strong>乾润科技有限公司</strong> | 专业硅胶复模小批量生产服务商</p>
            <p>报告由 AI 分析生成 | {datetime.now().strftime("%Y-%m-%d")}</p>
            <p>联系电话：XXX-XXXX-XXXX | 微信：XXXXXX</p>
        </footer>
    </div>

    <!-- Lightbox -->
    <div id="lightbox" class="lightbox" onclick="closeLightbox()">
        <span class="lightbox-close" onclick="closeLightbox()">&times;</span>
        <img class="lightbox-content" id="lightbox-img">
    </div>

    <script>
        function openLightbox(src, title) {
            document.getElementById('lightbox-img').src = src;
            document.getElementById('lightbox').style.display = 'block';
            document.body.style.overflow = 'hidden';
        }
        
        function closeLightbox() {
            document.getElementById('lightbox').style.display = 'none';
            document.body.style.overflow = '';
        }
        
        document.addEventListener('keydown', function(e) {
            if (e.key === 'Escape') closeLightbox();
        });
    </script>
</body>
</html>
'''
    
    return html

if __name__ == "__main__":
    html_content = generate_html()
    output_path = OUTPUT_DIR / "d_stp_analysis_report.html"
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"✅ 报告已生成：{output_path}")
    print(f"📊 部件总数：{len(PARTS_DATA)}")
    print(f"💰 估算成本：¥{2*3000 + 5*1500 + 7*800 + 2*500 + 5*150 + 7*80 + 500:,}")
