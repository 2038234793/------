from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # API配置
    OPENAI_API_KEY: str
    MODEL_NAME: str = "gpt-4"
    
    # 应用配置
    APP_PORT: int = 8000
    DEBUG: bool = True
    
    # 智能体配置
    AGENT_NAME: str = "智能助手"
    AGENT_VERSION: str = "0.1.0"
    
    class Config:
        env_file = ".env"

# 创建全局设置实例
settings = Settings()