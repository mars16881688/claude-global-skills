# Claude 全局技能

这是一个用于存储和管理Claude Code技能的全局仓库。

## 技能列表

### 1. 困难对话技能 (Having Difficult Conversations)
基于43位产品领导者经验的困难对话技巧（78个洞察）
- **用途**: 困难对话、艰难反馈、绩效谈话、解雇谈话
- **功能**: 提供对话准备清单、专家指导和使用示例
- **文件**: `skills/having-difficult-conversations.py`

### 2. 数据提取器 (Data Extractor)
从各种格式文件中提取结构化数据
- **用途**: 处理JSON、CSV和文本文件的数据提取
- **文件**: `skills/data-extractor.py`

### 3. 文件整理器 (File Organizer)  
自动整理和分类文件
- **用途**: 按类型或日期整理文件
- **文件**: `skills/file-organizer.py`

### 4. 项目初始化器 (Project Initiator)
快速创建新项目结构
- **用途**: 初始化Python、Web或数据科学项目
- **文件**: `skills/project-init.py`

## 安装技能

### 克隆仓库
```bash
git clone https://github.com/mars16881688/claude-global-skills.git
```

### 在Claude中使用
```python
from skills.having_difficult_conversations import prepare_difficult_conversation

# 准备困难对话
conversation_prep = prepare_difficult_conversation(
    conversation_type="performance_review",
    employee_name="张三",
    topics=["代码质量", "时间管理"],
    outcome="制定30天改进计划"
)
```

## 贡献指南

欢迎提交PR来添加新的技能！创建新技能时，请包含：

1. **元数据**: 提供技能名称、描述和使用场景
2. **文档**: 包含使用说明和示例
3. **测试**: 提供基本的使用示例

## 技能分类

- 📊 **数据处理**: 数据提取、转换和分析
- 📁 **文件管理**: 文件操作和组织
- 🚀 **项目管理**: 项目初始化和流程管理
- 👥 **领导力**: 团队管理和沟通技巧

---

**最近更新**: 2026-01-21 - 添加困难对话技能