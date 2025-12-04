import json
import logging
from datetime import datetime

# 配置日志
def setup_logging(log_file: str = "../logs/agent.log"):
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler()
        ]
    )
    return logging.getLogger(__name__)

# JSON工具函数
def safe_json_loads(data: str) -> dict:
    try:
        return json.loads(data)
    except json.JSONDecodeError:
        return {"error": "Invalid JSON"}

# 时间工具函数
def get_current_timestamp() -> str:
    return datetime.now().isoformat()