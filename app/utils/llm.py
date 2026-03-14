import requests
import json
from typing import Optional
from .config import settings


def call_deepseek_api(messages: list, temperature: float = 0.7, max_tokens: int = 1024) -> str:
    """直接调用DeepSeek API"""
    # 检查API密钥是否为占位符
    api_key = settings.deepseek_api_key
    if api_key == "your_deepseek_api_key" or not api_key or api_key.startswith("sk-") and len(api_key) < 20:
        return "DeepSeek API密钥未配置或无效。请按以下步骤操作：\n1. 访问 https://platform.deepseek.com/ 注册并获取API密钥\n2. 在项目根目录的 .env 文件中，将 DEEPSEEK_API_KEY=your_deepseek_api_key 替换为您的真实API密钥\n3. 重启StarAgent服务"
    
    url = "https://api.deepseek.com/v1/chat/completions"
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    # 尝试使用最新的DeepSeek模型
    model_names = ["deepseek-chat", "deepseek-reasoner", "deepseek-coder"]
    
    for model_name in model_names:
        data = {
            "model": model_name,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
            "stream": False
        }
        
        try:
            response = requests.post(url, headers=headers, json=data, timeout=30)
            
            # 检查响应状态
            if response.status_code == 401:
                return f"DeepSeek API认证失败 (401 Unauthorized)。请检查：\n1. API密钥是否正确：当前密钥以 '{api_key[:8]}...' 开头\n2. API密钥是否已过期\n3. 访问 https://platform.deepseek.com/ 验证API密钥状态"
            elif response.status_code == 404:
                # 模型不存在，尝试下一个
                continue
            elif response.status_code == 429:
                return "DeepSeek API调用频率限制。请稍后重试或升级API套餐。"
            
            response.raise_for_status()
            
            try:
                result = response.json()
                if "choices" in result and len(result["choices"]) > 0:
                    return result["choices"][0]["message"]["content"]
                else:
                    return f"DeepSeek API返回了意外格式：{result}"
            except json.JSONDecodeError:
                return f"DeepSeek API返回了无效的JSON响应：{response.text[:200]}"
                
        except requests.exceptions.RequestException as e:
            if model_name == model_names[-1]:  # 最后一个模型也失败了
                return f"调用DeepSeek API时出错：{str(e)}"
            # 继续尝试下一个模型
    
    return "所有DeepSeek模型尝试均失败。请检查网络连接和API配置。"


def get_llm():
    """获取DeepSeek LLM实例 - 保留接口兼容性"""
    # 返回一个模拟对象以保持兼容性
    class MockLLM:
        def __init__(self):
            pass
        
        def __call__(self, *args, **kwargs):
            # 简化处理，实际应该转换格式
            return "此功能已迁移到新的API调用方式"
    
    return MockLLM()


def get_chat_model():
    """获取DeepSeek聊天模型实例 - 保留接口兼容性"""
    # 返回一个模拟对象
    class MockChatModel:
        def __init__(self):
            pass
        
        def __call__(self, messages):
            # 将langchain消息格式转换为API格式
            api_messages = []
            for msg in messages:
                if msg.type == "system":
                    api_messages.append({"role": "system", "content": msg.content})
                elif msg.type == "human":
                    api_messages.append({"role": "user", "content": msg.content})
                elif msg.type == "ai":
                    api_messages.append({"role": "assistant", "content": msg.content})
            
            return type('Response', (), {'content': call_deepseek_api(api_messages)})()
    
    return MockChatModel()


def generate_response(prompt: str, system_prompt: str = "你是一个智能个人助理") -> str:
    """生成响应"""
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": prompt}
    ]
    return call_deepseek_api(messages)