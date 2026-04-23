#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成 CNC 加工可行性分析报告
"""

import os

output_dir = "/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/3d_analysis_output"
html_file = os.path.join(output_dir, "cnc_feasibility_report.html")

html_content = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CNC 加工可行性分析 - d.stp</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif; background: #f5f5f5; color: #333; line-height: 1.6; }
        .container { max-width: 1400px; margin: 0 auto; padding: 20px; }
        header { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 30px; border-radius: 10px; margin-bottom: 30px; }
        h1 { font-size: 2em; margin-bottom: 10px; }
        h2 { color: #667eea; border-bottom: 2px solid #667eea; padding-bottom: 10px; margin-bottom: 20px; margin-top: 30px; }
        h3 { color: #555; margin: 20px 0 10px 0; }
        section { background: white; border-radius: 10px; padding: 25px; margin-bottom: 25px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        .comparison { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin: 20px 0; }
        .method-card { padding: 20px; border-radius: 8px; border: 2px solid #eee; }
        .method-cnc { background: #e3f2fd; border-color: #2196f3; }
        .method-silicone { background: #f3e5f5; border-color: #9c27b0; }
        .method-3dprint { background: #fff3e0; border-color: #ff9800; }
        .pros-cons { margin: 15px 0; }
        .pros { color: #2e7d32; }
        .cons { color: #c62828; }
        .verdict { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 25px; border-radius: 8px; margin: 20px 0; }
        .verdict h3 { color: white; }
        table { width: 100%; border-collapse: collapse; margin: 20px 0; }
        th, td { padding: 12px 15px; text-align: left; border-bottom: 1px solid #eee; }
        th { background: #f9f9f9; font-weight: 600; color: #555; }
        tr:hover { background: #f9f9f9; }
        .part-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); gap: 15px; margin: 20px 0; }
        .part-card { background: white; border: 2px solid #eee; border-radius: 8px; padding: 15px; text-align: center; }
        .part-img { width: 100%; height: 150px; object-fit: contain; margin-bottom: 10px; }
        .complexity-high { background: #ff4757; color: white; padding: 4px 12px; border-radius: 12px; font-size: 0.8em; }
        .complexity-medium { background: #ffa502; color: white; padding: 4px 12px; border-radius: 12px; font-size: 0.8em; }
        .complexity-low { background: #2ed573; color: white; padding: 4px 12px; border-radius: 12px; font-size: 0.8em; }
        .alert { padding: 15px 20px; border-radius: 8px; margin: 15px 0; }
        .alert-warning { background: #fff3cd; border-left: 4px solid #ffa502; }
        .alert-info { background: #d1ecf1; border-left: 4px solid #17a2b8; }
        .alert-success { background: #d4edda; border-left: 4px solid #28a745; }
        .cost-table { width: 100%; margin: 20px 0; }
        .cost-highlight { background: #fff3cd; font-weight: bold; font-size: 1.2em; }
        footer { text-align: center; padding: 20px; color: #888; font-size: 0.85em; }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>🔧 CNC 加工可行性分析报告</h1>
            <p><strong>模型文件:</strong> d.stp (26.91 MB) | <strong>部件数量:</strong> 14 个 | <strong>生成时间:</strong> 2026-04-03</p>
        </header>

        <!-- 核心结论 -->
        <section>
            <h2>📌 核心结论</h2>
            <div class="verdict">
                <h3>✅ CNC 加工 + 打磨后处理 完全可行</h3>
                <p style="margin-top: 15px; font-size: 1.1em;">
                    对于你的保时捷 911 内饰升级项目，<strong>CNC 加工方案在精度、表面质量和客户接受度上均优于 3D 打印</strong>，
                    但成本会高于硅胶复模。建议根据客户需求分层选择工艺：
                </p>
                <ul style="margin-top: 10px; margin-left: 20px;">
                    <li><strong>高端定制客户</strong> → CNC 加工 (航空铝/ABS)</li>
                    <li><strong>性价比客户</strong> → 硅胶复模 (现有方案)</li>
                    <li><strong>验证 prototype</strong> → 3D 打印 (SLA/SLS)</li>
                </ul>
            </div>
        </section>

        <!-- 工艺对比 -->
        <section>
            <h2>⚖️ 三种工艺方案对比</h2>
            <div class="comparison">
                <div class="method-card method-3dprint">
                    <h3>🖨️ 3D 打印 (当前方案)</h3>
                    <div class="pros-cons">
                        <p class="pros"><strong>✓ 优势</strong></p>
                        <ul style="margin-left: 15px; margin-top: 5px;">
                            <li>无需开模，成本低</li>
                            <li>快速成型 (1-3 天)</li>
                            <li>复杂结构一体成型</li>
                        </ul>
                    </div>
                    <div class="pros-cons">
                        <p class="cons"><strong>✗ 劣势</strong></p>
                        <ul style="margin-left: 15px; margin-top: 5px;">
                            <li>层纹明显，表面粗糙</li>
                            <li>强度较低 (尤其是 FDM)</li>
                            <li>材料选择有限</li>
                            <li><strong>客户接受度低</strong></li>
                        </ul>
                    </div>
                    <p style="margin-top: 15px;"><strong>估算成本:</strong> ¥8,000-12,000 (14 件)</p>
                </div>

                <div class="method-card method-cnc">
                    <h3>🔩 CNC 加工 (推荐方案)</h3>
                    <div class="pros-cons">
                        <p class="pros"><strong>✓ 优势</strong></p>
                        <ul style="margin-left: 15px; margin-top: 5px;">
                            <li><strong>精度高 (±0.02mm)</strong></li>
                            <li><strong>表面质量好 (Ra 0.8-1.6)</strong></li>
                            <li>材料选择多 (铝/ABS/PC)</li>
                            <li><strong>客户接受度高</strong></li>
                            <li>强度接近量产件</li>
                        </ul>
                    </div>
                    <div class="pros-cons">
                        <p class="cons"><strong>✗ 劣势</strong></p>
                        <ul style="margin-left: 15px; margin-top: 5px;">
                            <li>成本较高</li>
                            <li>周期较长 (5-10 天)</li>
                            <li>复杂内腔加工困难</li>
                        </ul>
                    </div>
                    <p style="margin-top: 15px;"><strong>估算成本:</strong> ¥35,000-45,000 (14 件)</p>
                </div>
            </div>

            <div class="comparison">
                <div class="method-card method-silicone" style="grid-column: span 2;">
                    <h3>🧪 硅胶复模 (原方案)</h3>
                    <div class="pros-cons">
                        <p class="pros"><strong>✓ 优势</strong></p>
                        <ul style="margin-left: 15px; margin-top: 5px; display: inline-block;">
                            <li>成本适中 (¥25,150)</li>
                            <li>可小批量生产 (1-50 套)</li>
                            <li>表面质量良好</li>
                            <li>材料性能接近 ABS</li>
                        </ul>
                    </div>
                    <div class="pros-cons">
                        <p class="cons"><strong>✗ 劣势</strong></p>
                        <ul style="margin-left: 15px; margin-top: 5px; display: inline-block;">
                            <li>需要开硅胶模具</li>
                            <li>模具寿命有限 (20-50 套)</li>
                            <li>周期中等 (7-12 天)</li>
                        </ul>
                    </div>
                    <p style="margin-top: 15px;"><strong>估算成本:</strong> ¥25,150 (1 套含模具)</p>
                </div>
            </div>
        </section>

        <!-- CNC 加工详细分析 -->
        <section>
            <h2>🔩 CNC 加工详细方案</h2>
            
            <h3>14 个部件 CNC 加工评估</h3>
            <table>
                <tr>
                    <th>序号</th>
                    <th>部件</th>
                    <th>复杂度</th>
                    <th>推荐材料</th>
                    <th>加工难度</th>
                    <th>单件估算</th>
                </tr>
                <tr>
                    <td>#01</td>
                    <td>part_01</td>
                    <td><span class="complexity-low">低 🟢</span></td>
                    <td>ABS 或 6061 铝</td>
                    <td>简单 - 3 轴加工</td>
                    <td>¥800-1,200</td>
                </tr>
                <tr>
                    <td>#02</td>
                    <td>part_02</td>
                    <td><span class="complexity-medium">中等 🟡</span></td>
                    <td>ABS 或 6061 铝</td>
                    <td>中等 - 需 4 轴</td>
                    <td>¥1,500-2,200</td>
                </tr>
                <tr>
                    <td>#03</td>
                    <td>part_03 (主体)</td>
                    <td><span class="complexity-high">高 🔴</span></td>
                    <td>6061-T6 铝</td>
                    <td>复杂 - 五轴 + 手工</td>
                    <td>¥8,000-12,000</td>
                </tr>
                <tr>
                    <td>#04</td>
                    <td>part_04</td>
                    <td><span class="complexity-medium">中等 🟡</span></td>
                    <td>ABS 或 PC</td>
                    <td>中等 - 标准加工</td>
                    <td>¥1,200-1,800</td>
                </tr>
                <tr>
                    <td>#05</td>
                    <td>part_05 (主体)</td>
                    <td><span class="complexity-high">高 🔴</span></td>
                    <td>6061-T6 铝</td>
                    <td>复杂 - 五轴 + 手工</td>
                    <td>¥8,000-12,000</td>
                </tr>
                <tr>
                    <td colspan="5" style="text-align: right; font-weight: bold;">其他 9 个小件合计</td>
                    <td>¥8,000-12,000</td>
                </tr>
                <tr class="cost-highlight">
                    <td colspan="5" style="text-align: right;">CNC 加工总估算</td>
                    <td>¥35,000-45,000</td>
                </tr>
            </table>

            <div class="alert alert-info">
                <strong>💡 材料说明:</strong> 
                <ul style="margin-left: 20px; margin-top: 10px;">
                    <li><strong>6061-T6 铝合金:</strong> 强度高、重量轻、阳极氧化后表面效果好，适合外观件</li>
                    <li><strong>ABS:</strong> 成本低、易加工、可电镀/喷漆，适合内部结构件</li>
                    <li><strong>PC (聚碳酸酯):</strong> 透明件可选，耐冲击性好</li>
                </ul>
            </div>
        </section>

        <!-- 后处理工艺 -->
        <section>
            <h2>🎨 后处理工艺方案</h2>
            
            <h3>CNC 加工后处理流程</h3>
            <table>
                <tr>
                    <th>工序</th>
                    <th>工艺说明</th>
                    <th>适用部件</th>
                    <th>成本增加</th>
                </tr>
                <tr>
                    <td>去毛刺</td>
                    <td>手工打磨去除加工刀痕</td>
                    <td>所有部件</td>
                    <td>包含在加工费中</td>
                </tr>
                <tr>
                    <td>粗磨 (180-400 目)</td>
                    <td>砂纸打磨平整表面</td>
                    <td>所有外露表面</td>
                    <td>¥200-300/件</td>
                </tr>
                <tr>
                    <td>精磨 (600-2000 目)</td>
                    <td>精细打磨至镜面效果</td>
                    <td>A 级外观面</td>
                    <td>¥500-800/件</td>
                </tr>
                <tr>
                    <td>抛光</td>
                    <td>布轮抛光 + 研磨膏</td>
                    <td>高光表面</td>
                    <td>¥300-500/件</td>
                </tr>
                <tr>
                    <td>阳极氧化</td>
                    <td>铝件表面处理 (可选颜色)</td>
                    <td>铝制外观件</td>
                    <td>¥800-1,500/批</td>
                </tr>
                <tr>
                    <td>喷漆/电镀</td>
                    <td>ABS 件表面装饰处理</td>
                    <td>塑料件</td>
                    <td>¥1,000-2,000/批</td>
                </tr>
            </table>

            <div class="alert alert-success">
                <strong>✅ 推荐后处理组合:</strong>
                <ul style="margin-left: 20px; margin-top: 10px;">
                    <li><strong>主体外壳 (part_03/05):</strong> 精磨 + 抛光 + 阳极氧化 (黑色/银色)</li>
                    <li><strong>结构件:</strong> 粗磨 + 去毛刺即可</li>
                    <li><strong>小型配件:</strong> 振动研磨 + 简单抛光</li>
                </ul>
                <p style="margin-top: 10px;"><strong>后处理总预算:</strong> ¥5,000-8,000</p>
            </div>
        </section>

        <!-- 成本对比汇总 -->
        <section>
            <h2>💰 三种方案成本对比汇总</h2>
            <table>
                <tr>
                    <th>工艺方案</th>
                    <th>总成本 (1 套)</th>
                    <th>单件平均</th>
                    <th>周期</th>
                    <th>客户接受度</th>
                    <th>推荐指数</th>
                </tr>
                <tr>
                    <td>🖨️ 3D 打印</td>
                    <td>¥8,000-12,000</td>
                    <td>¥570-860</td>
                    <td>1-3 天</td>
                    <td>⭐⭐</td>
                    <td>★★☆☆☆</td>
                </tr>
                <tr style="background: #e3f2fd;">
                    <td>🔩 CNC 加工</td>
                    <td><strong>¥40,000-53,000</strong></td>
                    <td>¥2,860-3,790</td>
                    <td>5-10 天</td>
                    <td>⭐⭐⭐⭐⭐</td>
                    <td><strong>★★★★★</strong></td>
                </tr>
                <tr style="background: #f3e5f5;">
                    <td>🧪 硅胶复模</td>
                    <td>¥25,150</td>
                    <td>¥1,796</td>
                    <td>7-12 天</td>
                    <td>⭐⭐⭐⭐</td>
                    <td>★★★★☆</td>
                </tr>
            </table>

            <div class="alert alert-warning">
                <strong>⚠️ 重要提示:</strong> 
                <ul style="margin-left: 20px; margin-top: 10px;">
                    <li>CNC 加工适合<strong>单件或小批量 (1-5 套)</strong>的高端定制需求</li>
                    <li>如需生产<strong>10 套以上</strong>，建议转硅胶复模或注塑工艺</li>
                    <li>3D 打印仅建议用于<strong>设计验证阶段</strong>，不推荐交付最终客户</li>
                </ul>
            </div>
        </section>

        <!-- 部件图片展示 -->
        <section>
            <h2>📸 14 个部件预览</h2>
            <div class="part-grid">
                <div class="part-card">
                    <img src="file:///Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/3d_analysis_output/images/part_01.png" alt="part_01" class="part-img">
                    <strong>part_01</strong><br>
                    <span class="complexity-low">低复杂度</span>
                </div>
                <div class="part-card">
                    <img src="file:///Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/3d_analysis_output/images/part_02.png" alt="part_02" class="part-img">
                    <strong>part_02</strong><br>
                    <span class="complexity-medium">中等复杂度</span>
                </div>
                <div class="part-card">
                    <img src="file:///Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/3d_analysis_output/images/part_03.png" alt="part_03" class="part-img">
                    <strong>part_03</strong><br>
                    <span class="complexity-high">高复杂度</span>
                </div>
                <div class="part-card">
                    <img src="file:///Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/3d_analysis_output/images/part_04.png" alt="part_04" class="part-img">
                    <strong>part_04</strong><br>
                    <span class="complexity-medium">中等复杂度</span>
                </div>
                <div class="part-card">
                    <img src="file:///Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/3d_analysis_output/images/part_05.png" alt="part_05" class="part-img">
                    <strong>part_05</strong><br>
                    <span class="complexity-high">高复杂度</span>
                </div>
                <div class="part-card">
                    <img src="file:///Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/3d_analysis_output/images/part_06.png" alt="part_06" class="part-img">
                    <strong>part_06</strong><br>
                    <span class="complexity-low">低复杂度</span>
                </div>
                <div class="part-card">
                    <img src="file:///Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/3d_analysis_output/images/part_07.png" alt="part_07" class="part-img">
                    <strong>part_07</strong><br>
                    <span class="complexity-medium">中等复杂度</span>
                </div>
                <div class="part-card">
                    <img src="file:///Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/3d_analysis_output/images/part_08.png" alt="part_08" class="part-img">
                    <strong>part_08</strong><br>
                    <span class="complexity-low">低复杂度</span>
                </div>
                <div class="part-card">
                    <img src="file:///Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/3d_analysis_output/images/part_09.png" alt="part_09" class="part-img">
                    <strong>part_09</strong><br>
                    <span class="complexity-medium">中等复杂度</span>
                </div>
                <div class="part-card">
                    <img src="file:///Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/3d_analysis_output/images/part_10.png" alt="part_10" class="part-img">
                    <strong>part_10</strong><br>
                    <span class="complexity-medium">中等复杂度</span>
                </div>
                <div class="part-card">
                    <img src="file:///Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/3d_analysis_output/images/part_11.png" alt="part_11" class="part-img">
                    <strong>part_11</strong><br>
                    <span class="complexity-medium">中等复杂度</span>
                </div>
                <div class="part-card">
                    <img src="file:///Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/3d_analysis_output/images/part_12.png" alt="part_12" class="part-img">
                    <strong>part_12</strong><br>
                    <span class="complexity-medium">中等复杂度</span>
                </div>
                <div class="part-card">
                    <img src="file:///Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/3d_analysis_output/images/part_13.png" alt="part_13" class="part-img">
                    <strong>part_13</strong><br>
                    <span class="complexity-medium">中等复杂度</span>
                </div>
                <div class="part-card">
                    <img src="file:///Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/3d_analysis_output/images/part_14.png" alt="part_14" class="part-img">
                    <strong>part_14</strong><br>
                    <span class="complexity-low">低复杂度</span>
                </div>
            </div>
        </section>

        <!-- 最终建议 -->
        <section>
            <h2>💡 最终建议</h2>
            
            <div class="verdict">
                <h3>🎯 针对保时捷 911 项目的工艺选择建议</h3>
                <ul style="margin-top: 15px; margin-left: 20px; font-size: 1.1em;">
                    <li><strong>场景 1: 高端定制客户 (预算充足)</strong><br>
                        → <strong>CNC 加工 (6061 铝) + 阳极氧化</strong><br>
                        成本：¥40,000-53,000 | 周期：7-12 天 | 品质：⭐⭐⭐⭐⭐</li>
                    
                    <li style="margin-top: 15px;"><strong>场景 2: 性价比客户 (主流选择)</strong><br>
                        → <strong>硅胶复模 (PU 材料)</strong><br>
                        成本：¥25,150 | 周期：7-12 天 | 品质：⭐⭐⭐⭐</li>
                    
                    <li style="margin-top: 15px;"><strong>场景 3: 设计验证/展示样品</strong><br>
                        → <strong>3D 打印 (SLA 光固化) + 打磨喷漆</strong><br>
                        成本：¥10,000-15,000 | 周期：3-5 天 | 品质：⭐⭐⭐</li>
                </ul>
            </div>

            <div class="alert alert-success">
                <strong>✅ 洋哥，我的建议是:</strong>
                <ol style="margin-left: 20px; margin-top: 10px;">
                    <li><strong>首套样品用 CNC 加工</strong> - 给高端客户看样，树立品质标杆</li>
                    <li><strong>批量订单用硅胶复模</strong> - 控制成本，保证利润空间</li>
                    <li><strong>3D 打印仅用于内部验证</strong> - 不交付最终客户</li>
                    <li><strong>可以混合使用</strong> - 外观件 CNC，内部结构件硅胶复模</li>
                </ol>
            </div>
        </section>

        <footer>
            <p>乾润科技 · 三维数据分析报告 | 生成时间：2026-04-03 12:15</p>
        </footer>
    </div>
</body>
</html>
'''

with open(html_file, 'w', encoding='utf-8') as f:
    f.write(html_content)

print(f"✅ 报告已生成：{html_file}")
print(f"📊 包含内容:")
print(f"   - CNC 加工可行性分析")
print(f"   - 三种工艺方案对比 (3D 打印 vs CNC vs 硅胶复模)")
print(f"   - 14 个部件的详细评估")
print(f"   - 后处理工艺方案")
print(f"   - 成本对比汇总")
print(f"   - 部件图片预览 (使用绝对路径)")
