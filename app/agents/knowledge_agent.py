from typing import Dict
from app.tools.knowledge_tool import KnowledgeTool
from app.utils.llm import generate_response


class KnowledgeAgent:
    """知识库Agent"""
    
    def __init__(self):
        self.knowledge_tool = KnowledgeTool()
    
    def handle_request(self, user_input: str) -> str:
        """处理知识库相关请求"""
        # 分析用户输入，确定操作类型
        analysis_prompt = f"分析用户输入，确定操作类型：\n{user_input}\n\n请以JSON格式返回：\n{{\n  \"action\": \"add\"|\"search\"|\"get\"|\"delete\",\n  \"content\": \"文档内容\",\n  \"query\": \"搜索查询\",\n  \"doc_id\": 1\n}}"
        
        analysis_result = generate_response(analysis_prompt)
        
        # 解析分析结果
        try:
            import json
            parsed = json.loads(analysis_result)
            action = parsed.get("action")
            
            if action == "add":
                return self._add_document(parsed)
            elif action == "search":
                return self._search_documents(parsed)
            elif action == "get":
                return self._get_document(parsed)
            elif action == "delete":
                return self._delete_document(parsed)
            else:
                return "抱歉，我无法理解您的请求"
        except Exception as e:
            return f"处理请求时出错：{str(e)}"
    
    def _add_document(self, data: Dict) -> str:
        """添加文档"""
        content = data.get("content")
        if not content:
            return "请提供文档内容"
        
        document = self.knowledge_tool.add_document(content)
        return f"文档添加成功，ID：{document['id']}"
    
    def _search_documents(self, data: Dict) -> str:
        """搜索文档"""
        query = data.get("query")
        if not query:
            return "请提供搜索查询"
        
        results = self.knowledge_tool.search(query)
        if not results:
            return "没有找到匹配的文档"
        
        response = "找到以下文档：\n"
        for i, result in enumerate(results, 1):
            doc = result["document"]
            response += f"{i}. 文档ID：{doc['id']}\n"
            response += f"   内容：{doc['content'][:100]}...\n"
            response += f"   相似度：{100 - result['score']:.2f}%\n\n"
        return response
    
    def _get_document(self, data: Dict) -> str:
        """获取文档"""
        doc_id = data.get("doc_id")
        if not doc_id:
            return "请提供文档ID"
        
        document = self.knowledge_tool.get_document(doc_id)
        if document:
            return f"文档ID：{document['id']}\n内容：{document['content']}"
        else:
            return "文档不存在"
    
    def _delete_document(self, data: Dict) -> str:
        """删除文档"""
        doc_id = data.get("doc_id")
        if not doc_id:
            return "请提供文档ID"
        
        success = self.knowledge_tool.delete_document(doc_id)
        if success:
            return "文档删除成功"
        else:
            return "文档不存在"