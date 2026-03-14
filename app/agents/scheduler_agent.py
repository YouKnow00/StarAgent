from typing import Dict, Optional
from app.tools.calendar_tool import CalendarTool
from app.utils.llm import generate_response


class SchedulerAgent:
    """日程管理Agent"""
    
    def __init__(self):
        self.calendar_tool = CalendarTool()
    
    def handle_request(self, user_input: str) -> str:
        """处理日程相关请求"""
        # 分析用户输入，提取日程信息
        analysis_prompt = f"分析用户输入，提取日程信息：\n{user_input}\n\n请以JSON格式返回：\n{{\n  \"action\": \"add\"|\"get\"|\"update\"|\"delete\",\n  \"title\": \"事件标题\",\n  \"start_time\": \"2024-01-01T00:00:00\",\n  \"end_time\": \"2024-01-01T01:00:00\",\n  \"description\": \"事件描述\",\n  \"event_id\": 1\n}}"
        
        analysis_result = generate_response(analysis_prompt)
        
        # 解析分析结果
        try:
            import json
            parsed = json.loads(analysis_result)
            action = parsed.get("action")
            
            if action == "add":
                return self._add_event(parsed)
            elif action == "get":
                return self._get_events(parsed)
            elif action == "update":
                return self._update_event(parsed)
            elif action == "delete":
                return self._delete_event(parsed)
            else:
                return "抱歉，我无法理解您的请求"
        except Exception as e:
            return f"处理请求时出错：{str(e)}"
    
    def _add_event(self, data: Dict) -> str:
        """添加事件"""
        title = data.get("title")
        start_time = data.get("start_time")
        end_time = data.get("end_time")
        description = data.get("description", "")
        
        # 检查时间冲突
        conflicts = self.calendar_tool.check_conflicts(start_time, end_time)
        if conflicts:
            return f"添加失败，存在时间冲突：{conflicts[0]['title']}"
        
        event = self.calendar_tool.add_event(title, start_time, end_time, description)
        return f"事件添加成功：{event['title']}，时间：{event['start_time']} 到 {event['end_time']}"
    
    def _get_events(self, data: Dict) -> str:
        """获取事件"""
        start_date = data.get("start_time")
        end_date = data.get("end_time")
        
        events = self.calendar_tool.get_events(start_date, end_date)
        if not events:
            return "没有找到匹配的事件"
        
        response = "找到以下事件：\n"
        for event in events:
            response += f"- {event['title']}：{event['start_time']} 到 {event['end_time']}\n"
        return response
    
    def _update_event(self, data: Dict) -> str:
        """更新事件"""
        event_id = data.get("event_id")
        if not event_id:
            return "请提供事件ID"
        
        # 准备更新数据
        update_data = {}
        if "title" in data:
            update_data["title"] = data["title"]
        if "start_time" in data:
            update_data["start_time"] = data["start_time"]
        if "end_time" in data:
            update_data["end_time"] = data["end_time"]
        if "description" in data:
            update_data["description"] = data["description"]
        
        # 检查时间冲突
        if "start_time" in update_data and "end_time" in update_data:
            conflicts = self.calendar_tool.check_conflicts(
                update_data["start_time"], 
                update_data["end_time"], 
                event_id
            )
            if conflicts:
                return f"更新失败，存在时间冲突：{conflicts[0]['title']}"
        
        event = self.calendar_tool.update_event(event_id, **update_data)
        if event:
            return f"事件更新成功：{event['title']}"
        else:
            return "事件不存在"
    
    def _delete_event(self, data: Dict) -> str:
        """删除事件"""
        event_id = data.get("event_id")
        if not event_id:
            return "请提供事件ID"
        
        success = self.calendar_tool.delete_event(event_id)
        if success:
            return "事件删除成功"
        else:
            return "事件不存在"