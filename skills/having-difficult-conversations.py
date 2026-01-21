"""
Claude Skill: Having Difficult Conversations
基于43位产品领导者经验的困难对话技巧（78个洞察）

使用场景：
- 困难对话 (difficult conversation)
- 艰难对话 (hard conversation)  
- 艰难反馈 (tough feedback)
- 绩效对话 (performance conversation)
- 解雇谈话 (firing)

分类：领导力 (Leadership)
"""

from typing import Dict, List, Optional
from datetime import datetime

class DifficultConversationSkill:
    """困难对话技能类"""
    
    def __init__(self):
        self.insights = {
            "alisa_cohn": {
                "name": "Alisa Cohn",
                "key_insight": "传达令人失望的消息时，必须提供希望和未来成长的路径",
                "application": [
                    "立即承认消息的困难性",
                    "表达对员工长期职业成功的承诺",
                    "提供具体的技能建设和晋升支持"
                ],
                "example": "我知道这对你来说会很难接受，不能晋升你，但我想让你知道这对我来说真的很重要，你能够在这里的职业生涯中取得成功，所以我想继续帮助你寻找机会来建设你的..."
            },
            "kim_scott": {
                "name": "Kim Scott", 
                "key_insight": "Radical Candor需要同时应用个人关怀和直接挑战，避免成为混蛋或过于软弱",
                "application": [
                    "在挑战前确保你表现出关心，避免'令人讨厌的激进'",
                    "不要因为体贴感受而隐瞒必要的反馈，避免'毁灭性的同情'",
                    "避免既不在乎也不挑战的'操纵性虚伪'"
                ],
                "example": "Radical Candor就是当你个人关心并直接挑战时发生的事情。我认为最好通过它不是什么来理解，因为我们每天都在这两个维度上失败多次..."
            },
            "matt_mochary": {
                "name": "Matt Mochary",
                "key_insight": "裁员的成功完全取决于由直属经理在一对一的环境中亲自传达消息以保持人的尊严",
                "application": [
                    "始终在一对一会议中传达解雇消息，绝不要通过邮件或群组公告",
                    "确保环境允许该人私下表达情绪"
                ],
                "example": "我看到失败的裁员和成功的裁员之间最大的标志是，当有人听到他们不再有工作时，他们是从他们的经理那里在一对一中听到的吗？"
            },
            "carole_robin": {
                "name": "Carole Robin",
                "key_insight": "有效的反馈需要区分真实情绪和伪装成感受的归因或标签",
                "application": [
                    "避免使用'我觉得'或'我感觉'，因为它们通常导致归因而非情绪",
                    "使用具体的情绪词汇（如受伤、害怕、失望）来表达影响"
                ],
                "example": "我觉得你不在乎，我觉得你不敏感，这些都不是感受，这是我们在反馈方面犯的最大错误..."
            },
            "julie_zhuo": {
                "name": "Julie Zhuo",
                "key_insight": "反馈应该是日常校准工具，而不是半年度事件",
                "application": [
                    "将反馈视为日常实践，加速团队改进"
                ],
                "example": "反馈真的，在我的脑海中，理想情况下应该是日常实践...什么是我们变得更好的最佳工具？就是反馈。"
            }
        }
    
    def get_conversation_guide(self, conversation_type: str) -> Dict[str, any]:
        """获取特定类型对话的指南"""
        guides = {
            "performance_review": {
                "preparation": [
                    "收集具体的事例和数据",
                    "准备正面和负面的反馈",
                    "设定会议目标"
                ],
                "structure": [
                    "开场：创造安全的环境",
                    "正面反馈：认可成就",
                    "改进领域：具体且可操作的反馈",
                    "共同制定行动计划",
                    "结束：表达支持和信心"
                ],
                "tips": [
                    "使用具体例子，避免泛泛而谈",
                    "平衡正面和负面反馈",
                    "关注行为而不是人格",
                    "提供改进的路径"
                ]
            },
            "firing_conversation": {
                "preparation": [
                    "确保所有法律要求已满足",
                    "准备离职补偿信息",
                    "安排合适的私人空间"
                ],
                "delivery": [
                    "直接但温和地开始：'我有一个困难的消息要告诉你'",
                    "清楚说明决定和原因",
                    "提供过渡支持和补偿信息",
                    "倾听并回应情绪",
                    "讨论下一步和过渡计划"
                ],
                "key_principles": [
                    "由直属经理在一对一会议中传达",
                    "保持尊严和尊重",
                    "提供清晰的过渡支持",
                    "避免争论或过度解释"
                ]
            },
            "tough_feedback": {
                "radical_candor_framework": {
                    "obnoxious_aggression": "过于挑战但缺乏关心",
                    "ruinous_empathy": "过于关心但回避挑战",
                    "manipulative_insincerity": "既缺乏关心也缺乏挑战",
                    "radical_candor": "平衡关心和直接挑战"
                },
                "delivery_steps": [
                    "建立联系和信任",
                    "直接但尊重地陈述问题",
                    "使用具体例子",
                    "解释影响和后果",
                    "共同寻找解决方案"
                ]
            }
        }
        
        return guides.get(conversation_type, {})
    
    def prepare_for_conversation(self, 
                               conversation_type: str,
                               employee_name: str,
                               main_topics: List[str],
                               desired_outcome: str) -> Dict[str, any]:
        """准备困难对话"""
        
        guide = self.get_conversation_guide(conversation_type)
        
        preparation_checklist = {
            "自我准备": [
                "明确会议目的",
                "预期对方的反应",
                "准备好保持冷静"
            ],
            "事实准备": [
                "收集具体事例",
                "准备相关数据",
                "了解相关政策和程序"
            ],
            "环境准备": [
                "安排私密空间",
                "确保充足时间",
                "考虑一天中的最佳时机"
            ]
        }
        
        return {
            "conversation_type": conversation_type,
            "employee": employee_name,
            "date": datetime.now().strftime("%Y-%m-%d"),
            "main_topics": main_topics,
            "desired_outcome": desired_outcome,
            "preparation_checklist": preparation_checklist,
            "conversation_guide": guide,
            "expert_insights": self.insights,
            "recommended_approach": self._build_approach(conversation_type, main_topics)
        }
    
    def _build_approach(self, conv_type: str, topics: List[str]) -> str:
        """构建推荐的对话方法"""
        if "performance" in conv_type:
            return f"""
建议使用以下结构进行绩效对话：
1. 开场（5分钟）：营造安全环境
2. 正面反馈（10分钟）：认可{topics[0] if topics else '成就'}
3. 改进领域（15分钟）：讨论需要改进的方面
4. 行动计划（10分钟）：共同制定具体步骤
5. 结束（5分钟）：表达支持和信心
            """
        elif "firing" in conv_type:
            return """
解雇对话的关键步骤：
1. 直接开始："我有一个困难的消息要告诉你"
2. 清楚说明终止决定
3. 解释支持措施
4. 倾听情感反应
5. 讨论后续安排
            """
        else:
            return """
一般困难对话结构：
1. 建立连接和安全感
2. 清晰陈述观察
3. 表达影响和感受
4. 提出具体请求
5. 共同寻找解决方案
            """

# 创建技能实例
difficult_conversations = DifficultConversationSkill()

# Claude技能元数据
SKILL_METADATA = {
    "name": "Having Difficult Conversations",
    "description": "基于43位产品领导者经验的困难对话技巧，包含78个实用洞察",
    "version": "1.0.0", 
    "category": "Leadership",
    "use_cases": [
        "困难对话",
        "艰难反馈",
        "绩效谈话", 
        "解雇谈话"
    ]
}

# 便利函数供Claude使用
def prepare_difficult_conversation(conversation_type: str, 
                                 employee_name: str,
                                 topics: List[str],
                                 outcome: str) -> Dict[str, any]:
    """准备困难对话的主要函数"""
    return difficult_conversations.prepare_for_conversation(
        conversation_type=conversation_type,
        employee_name=employee_name,
        main_topics=topics,
        desired_outcome=outcome
    )

if __name__ == "__main__":
    # 示例用法
    example = prepare_difficult_conversation(
        conversation_type="performance_review",
        employee_name="张三",
        topics=["代码质量", "时间管理", "团队协作"],
        outcome="制定30天改进计划"
    )
    
    print(f"对话准备完成 - 类型: {example['conversation_type']}")
    print(f"准备清单包含 {len(example['preparation_checklist'])} 个部分")
    print("可使用专家洞察:", list(example['expert_insights'].keys()))
