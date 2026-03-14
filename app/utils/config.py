from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """应用配置类"""
    # DeepSeek API配置
    deepseek_api_key: str
    
    # 服务器配置
    host: str = "127.0.0.1"
    port: int = 8000
    
    # 应用配置
    app_name: str = "StarAgent"
    debug: bool = True
    
    class Config:
        env_file = ".env"
        case_sensitive = False


# 创建全局配置实例
settings = Settings()