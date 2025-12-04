from typing import Optional, List, Dict, Any
from config.settings import settings

class BaseAgent:
    """智能体基类"""
    
    def __init__(self, name: Optional[str] = None):
        self.name = name or settings.AGENT_NAME
        self.version = settings.AGENT_VERSION
        self.memory = []
    
    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """处理输入数据并返回结果"""
        raise NotImplementedError("子类必须实现process方法")
    
    def add_memory(self, content: Dict[str, Any]):
        """添加记忆"""
        self.memory.append(content)
    
    def get_info(self) -> Dict[str, Any]:
        """获取智能体信息"""
        return {
            "name": self.name,
            "version": self.version,
            "memory_count": len(self.memory)
        }