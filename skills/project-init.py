# Claude技能：项目初始化器
# 快速创建新项目结构

import os
from pathlib import Path

def init_project(project_name: str, project_type: str = "python") -> str:
    """
    初始化新项目
    project_type: "python", "web", "data-science"
    """
    base_path = Path(project_name)
    base_path.mkdir(exist_ok=True)
    
    if project_type == "python":
        (base_path / "src").mkdir(exist_ok=True)
        (base_path / "tests").mkdir(exist_ok=True)
        (base_path / "docs").mkdir(exist_ok=True)
        
        # 创建基础文件
        (base_path / "requirements.txt").write_text("# 项目依赖\n")
        (base_path / "README.md").write_text(f"# {project_name}\n\n项目描述\n")
        (base_path / ".gitignore").write_text("__pycache__/\n*.pyc\n.env\n")
        
    return str(base_path.absolute())

# Claude技能元数据
SKILL_METADATA = {
    "name": "Project Initiator",
    "description": "快速初始化新项目结构",
    "version": "1.0.0",
    "category": "project_management"
}