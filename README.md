# StarAgent - 智能个人助理

StarAgent是一个基于大语言模型的智能个人助理Agent，提供日程管理、知识库管理和信息检索等功能，帮助用户提高工作效率。

## 功能特性

- **通用对话**：与AI进行自然语言交流
- **日程管理**：添加、查询、更新和删除日程事件
- **知识库**：添加、搜索和管理个人知识文档
- **信息检索**：搜索网络信息并获取摘要

## 技术栈

- **后端**：Python + FastAPI
- **LLM**：DeepSeek API
- **框架**：LangChain
- **存储**：内存存储（可扩展为持久化存储）
- **前端**：Streamlit

## 快速开始

### 环境要求

- Python 3.8+
- pip

### 安装步骤

1. **克隆项目**

2. **安装依赖**
   ```bash
   cd staragent
   pip install -r requirements.txt
   ```

3. **配置环境变量**
   - 复制 `.env.example` 文件为 `.env`
   - 填写 `DEEPSEEK_API_KEY` 为您的DeepSeek API密钥

4. **启动服务**
   - 启动后端服务：双击 `start.bat`
   - 启动前端界面：双击 `start_frontend.bat`

5. **访问应用**
   - 前端地址：http://localhost:8501
   - 后端API地址：http://localhost:8000

## 使用指南

### 日程管理

- **添加日程**："明天下午3点安排会议"
- **查询日程**："查看本周的日程"
- **更新日程**："将明天的会议改到下午4点"
- **删除日程**："删除明天的会议"

### 知识库

- **添加文档**："添加文档：Python是一种高级编程语言"
- **搜索文档**："搜索Python相关的文档"
- **查看文档**："查看文档ID为1的内容"
- **删除文档**："删除文档ID为1"

### 信息检索

- **搜索信息**："人工智能发展趋势"
- **获取摘要**："Python学习资源"

## 项目结构

```
staragent/
├── app/
│   ├── main.py           # FastAPI主入口
│   ├── api/              # API路由
│   │   └── chat.py       # 对话接口
│   ├── agents/           # Agent实现
│   │   ├── scheduler_agent.py    # 日程管理Agent
│   │   ├── knowledge_agent.py    # 知识库Agent
│   │   └── search_agent.py       # 搜索Agent
│   ├── tools/            # 工具集成
│   │   ├── calendar_tool.py      # 日历工具
│   │   ├── knowledge_tool.py     # 知识库工具
│   │   └── search_tool.py        # 搜索工具
│   └── utils/            # 工具函数
│       ├── config.py     # 配置管理
│       └── llm.py        # LLM集成
├── frontend/             # Streamlit前端
│   └── app.py            # 前端主应用
├── requirements.txt      # 依赖管理
├── .env.example          # 环境变量示例
├── start.bat             # 启动后端脚本
├── start_frontend.bat    # 启动前端脚本
└── README.md             # 项目说明
```

## 扩展与定制

- **添加新功能**：在 `agents` 目录下创建新的Agent
- **集成新工具**：在 `tools` 目录下添加新的工具
- **持久化存储**：将内存存储替换为数据库存储
- **部署到云**：配置Docker和云服务部署

## 注意事项

- 本项目使用DeepSeek API，需要有效的API密钥
- 本地部署时，确保8000和8501端口未被占用
- 首次运行时，会下载HuggingFace嵌入模型，可能需要一些时间

## 许可证

MIT License

## 贡献

欢迎提交Issue和Pull Request！