from datetime import datetime, timedelta
from typing import List, Dict, Optional


class CalendarTool:
    """日历管理工具"""
    
    def __init__(self):
        self.events = []
    
    def add_event(self, title: str, start_time: str, end_time: str, description: str = "") -> Dict:
        """添加日历事件"""
        event = {
            "id": len(self.events) + 1,
            "title": title,
            "start_time": start_time,
            "end_time": end_time,
            "description": description,
            "created_at": datetime.now().isoformat()
        }
        self.events.append(event)
        return event
    
    def get_events(self, start_date: Optional[str] = None, end_date: Optional[str] = None) -> List[Dict]:
        """获取日历事件"""
        if not start_date and not end_date:
            return self.events
        
        filtered_events = []
        for event in self.events:
            event_start = datetime.fromisoformat(event["start_time"])
            if start_date:
                start = datetime.fromisoformat(start_date)
                if event_start < start:
                    continue
            if end_date:
                end = datetime.fromisoformat(end_date)
                if event_start > end:
                    continue
            filtered_events.append(event)
        return filtered_events
    
    def update_event(self, event_id: int, **kwargs) -> Optional[Dict]:
        """更新日历事件"""
        for event in self.events:
            if event["id"] == event_id:
                event.update(kwargs)
                return event
        return None
    
    def delete_event(self, event_id: int) -> bool:
        """删除日历事件"""
        for i, event in enumerate(self.events):
            if event["id"] == event_id:
                self.events.pop(i)
                return True
        return False
    
    def check_conflicts(self, start_time: str, end_time: str, exclude_event_id: Optional[int] = None) -> List[Dict]:
        """检查时间冲突"""
        conflicts = []
        new_start = datetime.fromisoformat(start_time)
        new_end = datetime.fromisoformat(end_time)
        
        for event in self.events:
            if event["id"] == exclude_event_id:
                continue
            event_start = datetime.fromisoformat(event["start_time"])
            event_end = datetime.fromisoformat(event["end_time"])
            
            if (new_start < event_end and new_end > event_start):
                conflicts.append(event)
        return conflicts