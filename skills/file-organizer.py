# Claude技能：文件整理器
# 自动整理和分类文件

import os
import shutil
from pathlib import Path
from typing import Dict, List

def organize_files(directory: str, organize_by: str = "type") -> Dict[str, List[str]]:
    """
    按指定方式整理文件
    organize_by: "type" (按文件类型) 或 "date" (按修改日期)
    """
    organized = {}
    path = Path(directory)
    
    for file in path.iterdir():
        if file.is_file():
            if organize_by == "type":
                category = file.suffix.lower() or "no_extension"
            else:
                category = file.stat().st_mtime.strftime("%Y-%m")
            
            if category not in organized:
                organized[category] = []
            organized[category].append(str(file))
    
    return organized

# Claude技能元数据
SKILL_METADATA = {
    "name": "File Organizer",
    "description": "自动按类型或日期整理文件",
    "version": "1.0.0",
    "category": "file_management"
}