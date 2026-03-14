from typing import Dict
from app.tools.search_tool import SearchTool
from app.utils.llm import generate_response


class SearchAgent:
    """搜索Agent"""
    
    def __init__(self):
        self.search_tool = SearchTool()
    
    def handle_request(self, user_input: str) -> str:
        """处理搜索相关请求"""
        # 分析用户输入，提取搜索查询
        analysis_prompt = f"分析用户输入，提取搜索查询：\n{user_input}\n\n请以JSON格式返回：\n{{\n  \"query\": \"搜索查询\"\n}}"
        
        analysis_result = generate_response(analysis_prompt)
        
        # 解析分析结果
        try:
            import json
            parsed = json.loads(analysis_result)
            query = parsed.get("query")
            
            if not query:
                return "请提供搜索查询"
            
            # 执行搜索
            results = self.search_tool.search(query)
            
            # 总结搜索结果
            summary = self.search_tool.summarize_results(results)
            
            # 生成最终回复
            final_prompt = f"基于以下搜索结果，为用户提供一个详细的回答：\n\n{summary}\n\n用户问题：{user_input}"
            final_response = generate_response(final_prompt)
            
            return final_response
        except Exception as e:
            return f"处理请求时出错：{str(e)}"