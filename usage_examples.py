"""
Claude技能使用示例
展示如何使用不同的技能
"""

# 示例1: 使用困难对话技能
from skills.having_difficult_conversations import prepare_difficult_conversation

def example_difficult_conversation():
    """困难对话技能示例"""
    print("=== 困难对话技能示例 ===\n")
    
    # 准备绩效评估谈话
    conversation_prep = prepare_difficult_conversation(
        conversation_type="performance_review",
        employee_name="张三",
        topics=["代码质量有待提升", "项目交付时间延迟"],
        outcome="制定明确的改进计划"
    )
    
    print(f"准备{conversation_prep['conversation_type']} - 员工: {conversation_prep['employee']}")
    print(f"主题: {conversation_prep['main_topics']}")
    print(f"期望结果: {conversation_prep['desired_outcome']}\n")
    
    # 显示专家建议
    print("📋 专家建议:")
    for expert, insight in conversation_prep['expert_insights'].items():
        print(f"  - {insight['name']}: {insight['key_insight']}")
    
    # 显示准备清单
    print("\n📋 准备清单:")
    for category, items in conversation_prep['preparation_checklist'].items():
        print(f"\n{category}:")
        for item in items:
            print(f"  ✓ {item}")

# 示例2: 使用数据提取技能
from skills.data_extractor import extract_data

def example_data_extraction():
    """数据提取技能示例"""
    print("\n\n=== 数据提取技能示例 ===\n")
    
    # 创建示例JSON文件
    sample_json = {
        "employees": [
            {"name": "李四", "department": "技术", "rating": 4.5},
            {"name": "王五", "department": "产品", "rating": 4.2}
        ]
    }
    
    # 这里可以展示如何提取数据
    print(f"提取的数据结构: {type(sample_json)}")
    print(f"员工数量: {len(sample_json['employees'])}")

# 示例3: 使用项目初始化技能
from skills.project_init import init_project

def example_project_init():
    """项目初始化技能示例"""
    print("\n\n=== 项目初始化技能示例 ===\n")
    
    # 初始化Python项目
    project_path = init_project("我的数据分析项目", "python")
    
    print(f"✅ 项目已创建: {project_path}")
    print("项目结构已生成:")
    print("  - src/ (源代码目录)")
    print("  - tests/ (测试目录)")
    print("  - docs/ (文档目录)")
    print("  - requirements.txt (依赖文件)")
    print("  - README.md (项目说明)")
    print("  - .gitignore (Git忽略文件)")

# 主函数
if __name__ == "__main__":
    # 运行所有示例
    example_difficult_conversation()
    print("\n" + "="*50 + "\n")
    
    try:
        example_data_extraction()
        print("\n" + "="*50 + "\n")
        
        example_project_init()
    except ImportError as e:
        print(f"某些技能还未安装: {e}")
        print("请先确保所有技能文件都在 skills/ 目录下")
