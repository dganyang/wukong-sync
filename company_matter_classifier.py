#!/usr/bin/env python3
"""
公司事项自动分类管理系统
支持：
1. 根据事项内容自动归类到大类和小类
2. 新增大类和小类
3. 从钉钉听记提取待办并自动分类
4. 生成思维导图式报告
"""

import json
import sys
import os
from typing import Dict, List, Optional, Tuple
from datetime import datetime

# 分类体系配置
CATEGORY_SYSTEM = {
    "生产工艺优化": {
        "keywords": ["工艺", "模具", "CNC", "加工", "生产", "技术", "质量", "设备", "材料", "配方", "参数", "调试", "良率", "效率"],
        "subcategories": ["模具设计", "加工工艺", "设备维护", "质量控制", "材料研发", "生产效率"]
    },
    "营销工作": {
        "keywords": ["客户", "销售", "报价", "市场", "推广", "抖音", "展会", "获客", "跟进", "签约", "回款", "渠道", "品牌", "宣传"],
        "subcategories": ["客户拓展", "报价管理", "市场推广", "展会活动", "私域运营", "品牌建设"]
    },
    "流程管理优化": {
        "keywords": ["流程", "制度", "规范", "标准化", "SOP", "审批", "协同", "沟通", "会议", "文档", "归档", "数字化", "系统"],
        "subcategories": ["流程梳理", "制度建设", "数字化工具", "文档管理", "会议效率", "跨部门协同"]
    },
    "人事": {
        "keywords": ["招聘", "培训", "绩效", "考勤", "薪酬", "福利", "团队", "人员", "入职", "离职", "考核", "激励"],
        "subcategories": ["招聘配置", "培训发展", "绩效管理", "薪酬福利", "团队建设", "员工关系"]
    },
    "管理杂事": {
        "keywords": ["行政", "后勤", "采购", "费用", "报销", "办公", "环境", "安全", "证照", "资质", "其他", "临时"],
        "subcategories": ["行政管理", "后勤保障", "采购管理", "财务管理", "安全管理", "其他事务"]
    }
}


class CompanyMatterClassifier:
    """公司事项分类器"""
    
    def __init__(self):
        self.category_system = CATEGORY_SYSTEM
    
    def classify_matter(self, matter_text: str) -> Tuple[str, Optional[str], float]:
        """
        自动分类事项
        
        Args:
            matter_text: 事项描述文本
            
        Returns:
            (大类, 小类, 置信度)
        """
        scores = {}
        
        for category, config in self.category_system.items():
            score = 0
            text_lower = matter_text.lower()
            
            # 关键词匹配得分
            for keyword in config["keywords"]:
                if keyword in text_lower:
                    score += 2
            
            scores[category] = score
        
        # 找到最高分的大类
        if not scores or max(scores.values()) == 0:
            return "管理杂事", "其他事务", 0.3
        
        best_category = max(scores, key=scores.get)
        confidence = min(scores[best_category] / 10.0, 1.0)
        
        # 推断小类（基于更细致的关键词或默认第一个）
        subcategory = self._infer_subcategory(matter_text, best_category)
        
        return best_category, subcategory, confidence
    
    def _infer_subcategory(self, matter_text: str, category: str) -> str:
        """推断小类"""
        if category not in self.category_system:
            return "其他"
        
        config = self.category_system[category]
        text_lower = matter_text.lower()
        
        # 简单的子类别关键词映射
        subcategory_keywords = {
            "模具设计": ["模具", "3D", "图纸", "设计", "DFM"],
            "加工工艺": ["CNC", "复模", "加工", "工艺", "参数"],
            "客户拓展": ["新客户", "获客", "开发", "拓展", "线索"],
            "报价管理": ["报价", "核价", "成本", "价格"],
            "招聘配置": ["招聘", "面试", "入职", "人员"],
            "行政管理": ["行政", "办公", "后勤", "采购"],
        }
        
        for subcat, keywords in subcategory_keywords.items():
            if subcat in config["subcategories"]:
                for kw in keywords:
                    if kw in text_lower:
                        return subcat
        
        # 默认返回该大类的第一个小类
        return config["subcategories"][0] if config["subcategories"] else "其他"
    
    def add_category(self, category_name: str, keywords: List[str], 
                     subcategories: List[str]) -> bool:
        """
        新增大类
        
        Args:
            category_name: 大类名称
            keywords: 关键词列表
            subcategories: 小类列表
            
        Returns:
            是否成功
        """
        if category_name in self.category_system:
            print(f"⚠️  大类 '{category_name}' 已存在")
            return False
        
        self.category_system[category_name] = {
            "keywords": keywords,
            "subcategories": subcategories
        }
        print(f"✅ 已新增大类: {category_name}")
        return True
    
    def add_subcategory(self, category_name: str, subcategory_name: str) -> bool:
        """
        为指定大类新增小类
        
        Args:
            category_name: 大类名称
            subcategory_name: 小类名称
            
        Returns:
            是否成功
        """
        if category_name not in self.category_system:
            print(f"❌ 大类 '{category_name}' 不存在")
            return False
        
        if subcategory_name in self.category_system[category_name]["subcategories"]:
            print(f"⚠️  小类 '{subcategory_name}' 已存在于 '{category_name}'")
            return False
        
        self.category_system[category_name]["subcategories"].append(subcategory_name)
        print(f"✅ 已在 '{category_name}' 下新增小类: {subcategory_name}")
        return True
    
    def get_category_tree(self) -> Dict:
        """获取完整的分类树结构"""
        return self.category_system
    
    def generate_mindmap_report(self, matters: List[Dict]) -> str:
        """
        生成思维导图式报告
        
        Args:
            matters: 事项列表，每个事项包含 {'name': str, 'category': str, 'subcategory': str, ...}
            
        Returns:
            Markdown格式的思维导图报告
        """
        # 按大类分组
        grouped = {}
        for matter in matters:
            cat = matter.get("大类", "未分类")
            if cat not in grouped:
                grouped[cat] = {}
            
            subcat = matter.get("小类", "未分类")
            if subcat not in grouped[cat]:
                grouped[cat][subcat] = []
            
            grouped[cat][subcat].append(matter)
        
        # 生成Markdown报告
        report = f"# 公司事项分类总览\n\n"
        report += f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        report += f"**事项总数**: {len(matters)}\n\n"
        report += "---\n\n"
        
        for category, subcats in sorted(grouped.items()):
            total_count = sum(len(items) for items in subcats.values())
            report += f"## 📁 {category} ({total_count}项)\n\n"
            
            for subcat, items in sorted(subcats.items()):
                report += f"### 📂 {subcat} ({len(items)}项)\n\n"
                
                for item in items:
                    status_icon = {
                        "待处理": "⏳",
                        "进行中": "🔄",
                        "已完成": "✅",
                        "已延期": "⚠️"
                    }.get(item.get("状态", ""), "📌")
                    
                    priority_icon = {
                        "高": "🔴",
                        "中": "🟡",
                        "低": "🟢"
                    }.get(item.get("优先级", ""), "⚪")
                    
                    report += f"- {status_icon} {priority_icon} **{item['事项名称']}**"
                    
                    if item.get("负责人"):
                        report += f" - @{item['负责人']}"
                    
                    if item.get("截止时间"):
                        report += f" | 📅 {item['截止时间']}"
                    
                    report += "\n"
                
                report += "\n"
            
            report += "---\n\n"
        
        return report


def main():
    """主函数 - 演示用法"""
    classifier = CompanyMatterClassifier()
    
    print("=" * 60)
    print("公司事项自动分类管理系统")
    print("=" * 60)
    
    # 演示1: 自动分类
    print("\n【演示1】自动分类测试")
    test_matters = [
        "优化保时捷911内饰模具的CNC加工工艺参数",
        "跟进抖音账号运营，提升客户转化率",
        "建立客户接待标准化流程和SOP文档",
        "招聘新的模具设计师，完善团队配置",
        "采购办公室打印纸和文具用品",
    ]
    
    for matter in test_matters:
        category, subcategory, confidence = classifier.classify_matter(matter)
        print(f"\n事项: {matter}")
        print(f"  → 大类: {category}")
        print(f"  → 小类: {subcategory}")
        print(f"  → 置信度: {confidence:.1%}")
    
    # 演示2: 查看分类树
    print("\n\n【演示2】当前分类体系")
    tree = classifier.get_category_tree()
    for category, config in tree.items():
        print(f"\n📁 {category}")
        print(f"   关键词: {', '.join(config['keywords'][:5])}...")
        print(f"   小类: {', '.join(config['subcategories'])}")
    
    # 演示3: 新增分类
    print("\n\n【演示3】新增分类示例")
    classifier.add_category(
        "研发创新",
        ["研发", "创新", "新技术", "专利", "实验", "原型"],
        ["技术研发", "产品创新", "专利申请", "实验验证"]
    )
    
    classifier.add_subcategory("生产工艺优化", "自动化改造")
    
    print("\n更新后的分类体系:")
    tree = classifier.get_category_tree()
    for category in tree:
        print(f"  - {category}: {', '.join(tree[category]['subcategories'])}")
    
    # 演示4: 生成思维导图报告
    print("\n\n【演示4】生成思维导图报告")
    sample_matters = [
        {"事项名称": "优化CNC加工参数", "大类": "生产工艺优化", "小类": "加工工艺", "负责人": "黄师傅", "状态": "进行中", "优先级": "高", "截止时间": "2026-04-10"},
        {"事项名称": "抖音账号内容策划", "大类": "营销工作", "小类": "私域运营", "负责人": "杨楠", "状态": "待处理", "优先级": "中", "截止时间": "2026-04-15"},
        {"事项名称": "建立客户接待SOP", "大类": "流程管理优化", "小类": "制度建设", "负责人": "许洋", "状态": "进行中", "优先级": "高", "截止时间": "2026-04-20"},
    ]
    
    report = classifier.generate_mindmap_report(sample_matters)
    print(report)
    
    # 保存报告
    report_file = "/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/公司事项分类报告.md"
    with open(report_file, 'w', encoding='utf-8') as f:
        f.write(report)
    
    print(f"\n✅ 报告已保存至: {report_file}")


if __name__ == "__main__":
    main()
