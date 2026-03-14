# StarAgent 项目文档

## 概述

StarAgent 是一个基于大语言模型的智能个人助理Agent，采用模块化架构设计，提供日程管理、知识库管理和信息检索等核心功能。项目采用前后端分离架构，后端使用 FastAPI 构建 RESTful API，前端使用 Streamlit 提供交互式 Web 界面。

### 核心价值
- **智能对话**：基于 DeepSeek 大语言模型的自然语言交互
- **多功能集成**：日程、知识库、搜索一体化管理
- **易扩展性**：模块化设计支持功能快速扩展
- **本地部署**：完全控制数据，保护隐私安全

## 功能特性

### 1. 通用对话
- 自然语言交流，支持上下文理解
- 智能问答，知识推理
- 多轮对话保持上下文连贯

### 2. 日程管理
- **事件添加**：自然语言描述自动解析时间信息
- **事件查询**：按时间范围、关键词筛选
- **事件更新**：修改时间、标题、描述等信息
- **事件删除**：按ID或描述删除
- **冲突检测**：智能识别时间冲突并提醒

### 3. 知识库管理
- **文档添加**：文本内容自动向量化存储
- **语义搜索**：基于 FAISS 向量的相似性搜索
- **文档检索**：按ID精确获取
- **文档删除**：维护知识库清洁

### 4. 信息检索
- **智能搜索**：自然语言查询理解
- **结果摘要**：多来源信息整合摘要
- **模拟搜索**：当前版本使用模拟数据，易于集成真实搜索API

## 技术栈详解

### 后端技术栈
- **FastAPI 0.104.1**：高性能异步 Web 框架，自动生成 OpenAPI 文档
- **LangChain 0.1.0**：LLM 应用开发框架，提供 Agent 和 Chain 抽象
- **DeepSeek API**：国产高性能大语言模型，支持 128K 上下文
- **FAISS 1.7.4**：Facebook AI 相似性搜索库，用于向量检索
- **Pydantic 2.5.0**：数据验证和设置管理

### 前端技术栈
- **Streamlit 1.30.0**：数据科学应用快速开发框架
- **Requests 2.31.0**：HTTP 客户端库

### 开发工具
- **Uvicorn 0.24.0**：ASGI 服务器，支持热重载
- **Python-dotenv 1.0.0**：环境变量管理
- **Python-dateutil 2.8.2**：日期时间处理

### 向量嵌入
- **HuggingFace Embeddings**：sentence-transformers/all-MiniLM-L6-v2 模型
- **384维向量**：平衡性能和准确性的维度选择

## 安装与配置

### 系统要求
- Python 3.8 或更高版本
- 至少 2GB 可用内存
- 稳定的网络连接（用于下载模型和API调用）

### 安装步骤

#### 1. 获取项目代码
```bash
git clone <项目仓库地址>
cd staragent
```

#### 2. 安装依赖包
```bash
pip install -r requirements.txt
```

#### 3. 配置环境变量
复制环境变量模板文件：
```bash
copy .env.example .env
```

编辑 `.env` 文件，设置以下参数：
```env
# DeepSeek API 配置（必需）
DEEPSEEK_API_KEY=sk-your-api-key-here

# 服务器配置（可选）
HOST=127.0.0.1
PORT=8000

# 应用配置（可选）
APP_NAME=StarAgent
DEBUG=True
```

#### 4. 获取 DeepSeek API 密钥
1. 访问 [DeepSeek 官网](https://platform.deepseek.com/)
2. 注册账号并登录
3. 在 API 密钥管理页面创建新密钥
4. 复制密钥到 `.env` 文件的 `DEEPSEEK_API_KEY` 字段

### 启动服务

#### Windows 系统
- **启动后端**：双击 `start.bat` 文件
- **启动前端**：双击 `start_frontend.bat` 文件

#### Linux/Mac 系统
```bash
# 启动后端服务
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload

# 启动前端服务（新终端）
cd frontend
streamlit run app.py
```

#### 验证服务状态
- **后端API**：访问 http://localhost:8000，应看到欢迎信息
- **前端界面**：访问 http://localhost:8501，应看到聊天界面

## 使用指南

### 界面操作

#### 功能选择
在左侧边栏选择要使用的功能：
- **通用对话**：日常交流、问答咨询
- **日程管理**：事件添加、查询、修改、删除
- **知识库**：文档管理、语义搜索
- **信息检索**：网络信息搜索

#### 聊天交互
1. 在底部输入框输入问题或指令
2. 按 Enter 键或点击发送按钮
3. 查看助手回复，继续对话

#### 对话管理
- **清除历史**：点击侧边栏的"清除对话历史"按钮
- **多轮对话**：系统自动维护对话上下文

### 功能使用示例

#### 日程管理
```
用户：明天下午3点安排团队会议，讨论项目进展
助手：事件添加成功：团队会议，时间：2024-01-02T15:00:00 到 2024-01-02T16:00:00

用户：查看明天的日程
助手：找到以下事件：
- 团队会议：2024-01-02T15:00:00 到 2024-01-02T16:00:00

用户：将团队会议改到下午4点
助手：事件更新成功：团队会议
```

#### 知识库管理
```
用户：添加文档：Python是一种高级编程语言，以简洁易读著称
助手：文档添加成功，ID：1

用户：搜索Python相关的文档
助手：找到以下文档：
1. 文档ID：1
   内容：Python是一种高级编程语言，以简洁易读著称...
   相似度：95.23%

用户：查看文档ID为1的内容
助手：文档ID：1
内容：Python是一种高级编程语言，以简洁易读著称
```

#### 信息检索
```
用户：人工智能发展趋势
助手：基于搜索结果，人工智能在2024年的主要发展趋势包括：
1. AI大模型向多模态发展，支持文本、图像、语音综合处理
2. 自主代理系统成为企业自动化的重要工具
3. 边缘AI部署加速，降低延迟和带宽需求
```

### 高级使用技巧

#### 自然语言表达
- **时间表达**："下周二上午10点"、"三个月后的第一天"
- **相对时间**："两小时后"、"明天同一时间"
- **持续时间**："为期两小时的会议"、"全天培训"

#### 复合指令
```
"添加一个明天下午2点的会议，主题是项目评审，然后搜索相关文档"
```

#### 模糊查询
```
"找一下上周提到的那个文档"
"查看最近几天的安排"
```

## API 文档

### 基础信息
- **Base URL**: `http://localhost:8000`
- **API前缀**: `/api`
- **默认端口**: 8000（后端）、8501（前端）

### 健康检查端点
```
GET /
```
**响应示例**：
```json
{
  "message": "Welcome to StarAgent!",
  "version": "1.0.0"
}
```

### 聊天接口
```
POST /api/chat
```
**请求格式**：
```json
{
  "message": "明天下午3点安排会议",
  "topic": "scheduler"
}
```

**参数说明**：
- `message` (string, required): 用户输入的文本消息
- `topic` (string, optional): 功能主题，可选值：`general`, `scheduler`, `knowledge`, `search`，默认为 `general`

**响应格式**：
```json
{
  "response": "事件添加成功：会议，时间：2024-01-02T15:00:00 到 2024-01-02T16:00:00"
}
```

**HTTP 状态码**：
- `200`: 请求成功
- `500`: 服务器内部错误

### 错误处理
所有错误均返回标准错误格式：
```json
{
  "detail": "错误描述信息"
}
```

## 架构设计

### 系统架构图
```
┌─────────────────┐    HTTP    ┌─────────────────┐
│   Streamlit     │───────────▶│    FastAPI      │
│    前端         │◀───────────│     后端        │
└─────────────────┘            └─────────────────┘
                                       │
                               ┌───────┴───────┐
                               │               │
                         ┌─────▼─────┐   ┌─────▼─────┐
                         │   Agent   │   │   Tool    │
                         │   层      │   │    层     │
                         └───────────┘   └───────────┘
                               │               │
                         ┌─────▼─────┐   ┌─────▼─────┐
                         │   LLM     │   │   存储    │
                         │   集成    │   │   引擎    │
                         └───────────┘   └───────────┘
```

### 核心模块说明

#### 1. 前端模块 (`frontend/app.py`)
- **Streamlit 应用**：提供 Web 交互界面
- **会话管理**：使用 Streamlit session_state 维护对话历史
- **主题切换**：四种功能主题的 UI 适配
- **错误处理**：网络请求异常的用户友好提示

#### 2. API 路由模块 (`app/api/chat.py`)
- **请求路由**：根据 topic 参数分发到不同 Agent
- **数据验证**：使用 Pydantic 验证请求格式
- **异常处理**：统一错误响应格式
- **CORS 配置**：支持跨域请求（开发环境）

#### 3. Agent 层 (`app/agents/`)
- **SchedulerAgent**：日程管理智能体
  - 自然语言时间解析
  - 时间冲突检测
  - 事件 CRUD 操作

- **KnowledgeAgent**：知识库智能体
  - 文档操作意图识别
  - 向量搜索查询构建
  - 搜索结果格式化

- **SearchAgent**：搜索智能体
  - 搜索查询提取
  - 结果摘要生成
  - 多源信息整合

#### 4. Tool 层 (`app/tools/`)
- **CalendarTool**：日历管理工具
  - 内存事件存储
  - 时间冲突算法
  - ISO 时间格式处理

- **KnowledgeTool**：知识库工具
  - FAISS 向量索引管理
  - HuggingFace 嵌入模型集成
  - 文档向量化处理

- **SearchTool**：搜索工具
  - 模拟搜索数据
  - 结果摘要模板
  - 可扩展的 API 接口

#### 5. 工具函数 (`app/utils/`)
- **LLM 集成** (`llm.py`)
  - DeepSeek API 封装
  - 聊天模型配置
  - 系统提示词管理

- **配置管理** (`config.py`)
  - 环境变量读取
  - 应用设置管理
  - Pydantic Settings 集成

### 数据流分析

#### 典型请求处理流程
1. **用户输入**：前端收集用户消息和主题
2. **HTTP 请求**：发送到后端 `/api/chat` 端点
3. **路由分发**：根据 topic 选择对应 Agent
4. **意图解析**：Agent 使用 LLM 分析用户意图
5. **工具调用**：Agent 调用相应工具执行操作
6. **结果生成**：工具返回结果，Agent 格式化响应
7. **HTTP 响应**：返回 JSON 格式的响应
8. **界面展示**：前端显示助手回复

#### 数据持久化策略
- **内存存储**：当前版本使用 Python 列表存储数据
- **会话持久**：重启服务后数据丢失
- **扩展建议**：可替换为数据库存储

## 模块详细说明

### LLM 集成模块 (`app/utils/llm.py`)

#### 核心函数
- `get_llm()`：获取原始 DeepSeek LLM 实例
- `get_chat_model()`：获取聊天模型实例
- `generate_response(prompt, system_prompt)`：生成文本响应

#### 配置参数
- **模型**：deepseek-chat
- **温度**：0.7（平衡创意和确定性）
- **最大令牌**：1024（控制响应长度）
- **系统提示**："你是一个智能个人助理"

#### 使用示例
```python
from app.utils.llm import generate_response

response = generate_response(
    prompt="明天天气怎么样？",
    system_prompt="你是一个天气助手"
)
```

### 知识库工具 (`app/tools/knowledge_tool.py`)

#### 向量化流程
1. **文本输入**：用户提供文档内容
2. **嵌入生成**：使用 all-MiniLM-L6-v2 模型生成 384 维向量
3. **索引更新**：FAISS 索引增量更新
4. **相似性搜索**：余弦相似度计算

#### 性能特点
- **索引类型**：FlatL2（精确搜索）
- **向量维度**：384
- **搜索效率**：O(n) 线性扫描，适合小型知识库
- **扩展建议**：大数据集可切换为 IVF 索引

#### API 方法
- `add_document(content, metadata)`：添加文档，返回文档对象
- `search(query, top_k=3)`：语义搜索，返回相似文档
- `get_document(doc_id)`：按ID获取文档
- `delete_document(doc_id)`：删除文档

### 日历工具 (`app/tools/calendar_tool.py`)

#### 时间冲突算法
```python
def check_conflicts(new_start, new_end, exclude_event_id=None):
    # 检查新事件与现有事件的时间重叠
    # 条件：new_start < existing_end AND new_end > existing_start
```

#### 事件数据结构
```python
event = {
    "id": 1,                     # 自增ID
    "title": "团队会议",          # 事件标题
    "start_time": "2024-01-01T10:00:00",  # ISO 格式开始时间
    "end_time": "2024-01-01T11:00:00",    # ISO 格式结束时间
    "description": "讨论项目进展",  # 事件描述
    "created_at": "2024-01-01T09:00:00"   # 创建时间
}
```

## 扩展与定制指南

### 添加新功能

#### 1. 创建新 Agent
```python
# app/agents/new_agent.py
from app.utils.llm import generate_response

class NewAgent:
    def __init__(self):
        # 初始化资源
        pass
    
    def handle_request(self, user_input: str) -> str:
        # 处理逻辑
        return generate_response(user_input)
```

#### 2. 创建新 Tool
```python
# app/tools/new_tool.py
class NewTool:
    def __init__(self):
        # 初始化
        pass
    
    def perform_action(self, params):
        # 执行操作
        return result
```

#### 3. 注册新功能
```python
# app/api/chat.py
from app.agents.new_agent import NewAgent

new_agent = NewAgent()

# 在 chat 函数中添加分支
elif request.topic == "new":
    response = new_agent.handle_request(request.message)
```

### 持久化存储扩展

#### 使用 SQLite 存储
```python
import sqlite3
from datetime import datetime

class PersistentCalendarTool:
    def __init__(self):
        self.conn = sqlite3.connect('calendar.db')
        self._create_table()
    
    def _create_table(self):
        self.conn.execute('''
            CREATE TABLE IF NOT EXISTS events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                start_time TEXT NOT NULL,
                end_time TEXT NOT NULL,
                description TEXT,
                created_at TEXT NOT NULL
            )
        ''')
```

#### 使用 FAISS 持久化索引
```python
import faiss
import pickle

class PersistentKnowledgeTool:
    def save_index(self, filename='knowledge_index.faiss'):
        faiss.write_index(self.index, filename)
        with open('knowledge_meta.pkl', 'wb') as f:
            pickle.dump(self.documents, f)
    
    def load_index(self, filename='knowledge_index.faiss'):
        self.index = faiss.read_index(filename)
        with open('knowledge_meta.pkl', 'rb') as f:
            self.documents = pickle.load(f)
```

### 集成真实搜索 API

#### 使用 SerpAPI
```python
import os
from serpapi import GoogleSearch

class RealSearchTool:
    def __init__(self):
        self.api_key = os.getenv('SERPAPI_KEY')
    
    def search(self, query):
        search = GoogleSearch({
            "q": query,
            "api_key": self.api_key,
            "num": 5
        })
        results = search.get_dict()
        return self._format_results(results)
```

### 部署到云服务

#### Docker 化部署
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000
EXPOSE 8501

CMD ["sh", "-c", "python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 & cd frontend && streamlit run app.py --server.port 8501 --server.address 0.0.0.0"]
```

#### 环境变量管理
- **生产环境**：使用 Docker secrets 或云平台密钥管理
- **开发环境**：使用 .env 文件（不提交到版本控制）
- **测试环境**：使用 CI/CD 流水线注入环境变量

## 故障排除

### 常见问题

#### 1. 服务启动失败
**问题**：端口被占用
**解决**：
```bash
# 查找占用端口的进程
netstat -ano | findstr :8000
# 终止进程
taskkill /PID <进程ID> /F
```

#### 2. DeepSeek API 调用失败
**问题**：API 密钥无效或配额不足
**解决**：
- 检查 `.env` 文件中的 `DEEPSEEK_API_KEY`
- 访问 DeepSeek 控制台确认密钥状态
- 确认账户有足够余额

#### 3. 模型下载缓慢
**问题**：首次运行下载 HuggingFace 模型超时
**解决**：
- 使用国内镜像：`export HF_ENDPOINT=https://hf-mirror.com`
- 手动下载模型到本地缓存目录

#### 4. 向量搜索性能问题
**问题**：知识库文档数量增多后搜索变慢
**解决**：
- 考虑切换到 IVF 索引：`faiss.IndexIVFFlat`
- 定期清理过期文档
- 增加搜索结果缓存

### 性能优化建议

#### 1. 缓存策略
```python
from functools import lru_cache

@lru_cache(maxsize=128)
def get_embedding(text):
    # 缓存频繁使用的嵌入向量
    return embeddings.embed_query(text)
```

#### 2. 异步处理
```python
from fastapi import BackgroundTasks

@router.post("/chat")
async def chat(request: ChatRequest, background_tasks: BackgroundTasks):
    # 异步处理耗时操作
    background_tasks.add_task(log_interaction, request)
    return await process_request(request)
```

#### 3. 批处理操作
```python
def batch_add_documents(documents):
    # 批量添加文档，减少索引更新次数
    embeddings_batch = embeddings.embed_documents(documents)
    self.index.add(np.array(embeddings_batch))
```

## 安全注意事项

### API 密钥安全
- **不要提交**：确保 `.env` 文件在 `.gitignore` 中
- **环境变量**：生产环境使用系统环境变量而非文件
- **密钥轮换**：定期更新 API 密钥
- **权限最小化**：仅授予必要权限

### 数据隐私
- **本地处理**：敏感数据在本地处理，不发送到第三方
- **数据加密**：持久化存储时考虑数据加密
- **访问控制**：生产环境添加身份验证

### 网络安全
- **CORS 配置**：生产环境限制允许的域名
- **HTTPS**：部署时启用 HTTPS
- **速率限制**：防止 API 滥用

## 开发路线图

### 短期计划
1. **持久化存储**：SQLite 数据库集成
2. **真实搜索**：SerpAPI 或 Google Search API 集成
3. **用户认证**：简单的 API 密钥认证
4. **日志系统**：结构化日志记录

### 中期计划
1. **多用户支持**：用户隔离的数据存储
2. **文件上传**：支持 PDF、Word 文档解析
3. **语音交互**：语音输入和输出支持
4. **移动应用**：React Native 移动客户端

### 长期愿景
1. **插件系统**：第三方插件扩展支持
2. **分布式部署**：多节点负载均衡
3. **AI 训练**：基于用户反馈的模型微调
4. **生态系统**：应用商店和社区贡献

## 贡献指南

### 代码规范
- **Python**：遵循 PEP 8 规范
- **文档**：所有公共函数和类添加 docstring
- **类型提示**：使用 Python 类型提示
- **测试**：新增功能需包含单元测试

### 提交流程
1. Fork 项目仓库
2. 创建功能分支：`git checkout -b feature/new-feature`
3. 提交更改：`git commit -m "描述变更内容"`
4. 推送到分支：`git push origin feature/new-feature`
5. 创建 Pull Request

### 测试要求
- **单元测试**：核心功能覆盖率达到 80% 以上
- **集成测试**：API 接口测试
- **性能测试**：关键路径性能基准

## 许可证

本项目采用 MIT 许可证。详见 [LICENSE](LICENSE) 文件。

## 技术支持

- **GitHub Issues**：报告问题和功能请求
- **文档更新**：保持文档与代码同步
- **社区讨论**：欢迎技术讨论和经验分享

---

*最后更新：2026年3月14日*  
*文档版本：1.0.0*  
*对应代码版本：1.0.0*