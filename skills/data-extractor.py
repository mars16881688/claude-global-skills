# Claude技能：数据提取器
# 用于从各种格式文件中提取结构化数据

import json
import csv
from typing import Dict, List, Any

def extract_data(file_path: str, file_type: str) -> Dict[str, Any]:
    """
    从文件中提取数据
    支持类型：json, csv, txt
    """
    if file_type == 'json':
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    elif file_type == 'csv':
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            return list(reader)
    else:
        with open(file_path, 'r', encoding='utf-8') as f:
            return {"content": f.read()}

# Claude技能元数据
SKILL_METADATA = {
    "name": "Data Extractor",
    "description": "从JSON、CSV和文本文件中提取结构化数据",
    "version": "1.0.0",
    "category": "data_processing"
}