from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.agents.scheduler_agent import SchedulerAgent
from app.agents.knowledge_agent import KnowledgeAgent
from app.agents.search_agent import SearchAgent
from app.utils.llm import generate_response

router = APIRouter()

# 创建Agent实例
scheduler_agent = SchedulerAgent()
knowledge_agent = KnowledgeAgent()
search_agent = SearchAgent()

class ChatRequest(BaseModel):
    message: str
    topic: str = "general"

class ChatResponse(BaseModel):
    response: str

@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    """处理聊天请求"""
    try:
        # 根据主题选择对应的Agent
        if request.topic == "scheduler":
            response = scheduler_agent.handle_request(request.message)
        elif request.topic == "knowledge":
            response = knowledge_agent.handle_request(request.message)
        elif request.topic == "search":
            response = search_agent.handle_request(request.message)
        else:
            # 通用对话，使用LLM直接回复
            response = generate_response(request.message)
        
        return ChatResponse(response=response)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))