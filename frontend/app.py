import streamlit as st
import requests
import json
import datetime
import calendar
import time
import base64
import io

# 设置页面标题和布局
st.set_page_config(
    page_title="StarAgent - 智能个人助理",
    page_icon="⭐",
    layout="wide"
)

# 页面标题
st.title("⭐ StarAgent - 智能个人助理")

# 后端API地址
API_URL = "http://127.0.0.1:8000/api/chat"

# 主题选择
st.sidebar.header("功能选择")
topic = st.sidebar.selectbox(
    "请选择功能",
    ["general", "scheduler", "knowledge", "search"],
    format_func=lambda x: {
        "general": "通用对话",
        "scheduler": "日程管理",
        "knowledge": "知识库",
        "search": "信息检索"
    }[x]
)

# 功能说明
if topic == "general":
    st.sidebar.info("通用对话：与StarAgent进行日常交流")
elif topic == "scheduler":
    st.sidebar.info("日程管理：添加、查询、更新和删除日程事件")
elif topic == "knowledge":
    st.sidebar.info("知识库：添加、搜索和管理个人知识文档")
elif topic == "search":
    st.sidebar.info("信息检索：搜索网络信息并获取摘要")

# 初始化会话状态
if "messages" not in st.session_state:
    st.session_state.messages = []

if "knowledge_files" not in st.session_state:
    st.session_state.knowledge_files = []

if "selected_date" not in st.session_state:
    st.session_state.selected_date = datetime.date.today()

if "calendar_events" not in st.session_state:
    st.session_state.calendar_events = []

# 显示对话历史
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 功能特定界面
if topic == "knowledge":
    # 知识库管理界面
    st.header("📚 知识库管理")
    
    # 创建两列布局
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📤 文件上传")
        
        # 文件上传组件
        uploaded_file = st.file_uploader(
            "选择文件上传到知识库",
            type=["txt", "pdf", "docx", "md"],
            help="支持的文件格式：txt, pdf, docx, md"
        )
        
        if uploaded_file is not None:
            # 显示文件信息
            file_details = {
                "文件名": uploaded_file.name,
                "文件类型": uploaded_file.type,
                "文件大小": f"{uploaded_file.size / 1024:.2f} KB"
            }
            
            st.write("文件信息：")
            for key, value in file_details.items():
                st.write(f"- **{key}**: {value}")
            
            # 读取文件内容
            if uploaded_file.type == "text/plain":
                content = uploaded_file.getvalue().decode("utf-8")
            else:
                # 对于非文本文件，先简单处理
                content = f"文件: {uploaded_file.name}\n类型: {uploaded_file.type}\n大小: {uploaded_file.size}字节"
            
            # 文件上传按钮
            if st.button("上传到知识库"):
                # 这里需要调用后端API上传文件
                # 暂时模拟上传到会话状态
                file_info = {
                    "id": len(st.session_state.knowledge_files) + 1,
                    "name": uploaded_file.name,
                    "type": uploaded_file.type,
                    "size": uploaded_file.size,
                    "upload_time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "content_preview": content[:200] + "..." if len(content) > 200 else content
                }
                st.session_state.knowledge_files.append(file_info)
                st.success(f"文件 '{uploaded_file.name}' 已上传到知识库！")
                
                # 添加到对话历史
                st.session_state.messages.append({
                    "role": "user", 
                    "content": f"上传文件: {uploaded_file.name}"
                })
                st.session_state.messages.append({
                    "role": "assistant", 
                    "content": f"文件 '{uploaded_file.name}' 已成功添加到知识库。您可以通过搜索功能查询文件内容。"
                })
                st.rerun()
        
        # 文本输入添加
        st.subheader("📝 文本输入")
        text_content = st.text_area("或直接输入文本内容", height=100)
        
        if st.button("添加文本到知识库") and text_content.strip():
            # 模拟添加到知识库
            file_info = {
                "id": len(st.session_state.knowledge_files) + 1,
                "name": f"文本输入_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                "type": "text/plain",
                "size": len(text_content.encode('utf-8')),
                "upload_time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "content_preview": text_content[:200] + "..." if len(text_content) > 200 else text_content
            }
            st.session_state.knowledge_files.append(file_info)
            st.success("文本内容已添加到知识库！")
            
            # 添加到对话历史
            st.session_state.messages.append({
                "role": "user", 
                "content": f"添加文本: {text_content[:50]}..."
            })
            st.session_state.messages.append({
                "role": "assistant", 
                "content": "文本内容已成功添加到知识库。您可以通过搜索功能查询内容。"
            })
            st.rerun()
    
    with col2:
        st.subheader("📋 知识库文件列表")
        
        if not st.session_state.knowledge_files:
            st.info("知识库为空，请上传文件或添加文本内容。")
        else:
            # 显示文件列表
            for i, file_info in enumerate(st.session_state.knowledge_files):
                with st.expander(f"📄 {file_info['name']} (ID: {file_info['id']})", expanded=False):
                    st.write(f"**文件类型**: {file_info['type']}")
                    st.write(f"**文件大小**: {file_info['size']} 字节")
                    st.write(f"**上传时间**: {file_info['upload_time']}")
                    st.write(f"**内容预览**:")
                    st.text(file_info['content_preview'])
                    
                    # 操作按钮
                    col_btn1, col_btn2, col_btn3 = st.columns(3)
                    with col_btn1:
                        if st.button("🔍 搜索", key=f"search_{i}"):
                            st.session_state.messages.append({
                                "role": "user", 
                                "content": f"搜索文件: {file_info['name']}"
                            })
                            st.session_state.messages.append({
                                "role": "assistant", 
                                "content": f"正在搜索文件 '{file_info['name']}' 的内容..."
                            })
                            st.rerun()
                    with col_btn2:
                        if st.button("🗑️ 删除", key=f"delete_{i}"):
                            st.session_state.knowledge_files.pop(i)
                            st.success(f"文件 '{file_info['name']}' 已删除")
                            st.rerun()
                    with col_btn3:
                        if st.button("📥 下载", key=f"download_{i}"):
                            # 创建下载链接
                            b64 = base64.b64encode(file_info['content_preview'].encode()).decode()
                            href = f'<a href="data:text/plain;base64,{b64}" download="{file_info["name"]}">点击下载</a>'
                            st.markdown(href, unsafe_allow_html=True)
            
            # 统计信息
            st.divider()
            total_files = len(st.session_state.knowledge_files)
            total_size = sum(f['size'] for f in st.session_state.knowledge_files)
            st.info(f"📊 统计：共 {total_files} 个文件，总大小 {total_size/1024:.2f} KB")

elif topic == "scheduler":
    # 日程管理界面
    st.header("📅 日程管理")
    
    # 创建两列布局
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("日历视图")
        
        # 获取当前年月
        current_date = datetime.date.today()
        year = current_date.year
        month = current_date.month
        
        # 月份选择
        col_year, col_month = st.columns(2)
        with col_year:
            year = st.number_input("年份", min_value=2000, max_value=2100, value=year)
        with col_month:
            month = st.number_input("月份", min_value=1, max_value=12, value=month)
        
        # 生成日历
        cal = calendar.monthcalendar(year, month)
        month_name = calendar.month_name[month]
        
        # 显示日历标题
        st.markdown(f"### {year}年 {month}月")
        
        # 日历表头
        days = ["一", "二", "三", "四", "五", "六", "日"]
        cols = st.columns(7)
        for i, day in enumerate(days):
            cols[i].markdown(f"**{day}**", help=day)
        
        # 显示日历表格
        for week in cal:
            cols = st.columns(7)
            for i, day in enumerate(week):
                if day == 0:
                    cols[i].write("")
                else:
                    # 检查是否有事件
                    has_event = False
                    event_date = datetime.date(year, month, day)
                    for event in st.session_state.calendar_events:
                        event_start = datetime.datetime.fromisoformat(event["start_time"]).date()
                        if event_start == event_date:
                            has_event = True
                            break
                    
                    # 如果是今天，高亮显示
                    is_today = (event_date == datetime.date.today())
                    
                    # 创建日期按钮
                    day_text = f"{day}"
                    if has_event:
                        day_text = f"📅 {day}"
                    if is_today:
                        day_text = f"**{day_text}**"
                    
                    if cols[i].button(day_text, key=f"day_{year}_{month}_{day}", 
                                      help=f"点击查看{year}年{month}月{day}日的日程"):
                        st.session_state.selected_date = event_date
                        st.rerun()
    
    with col2:
        st.subheader("📝 日程操作")
        
        # 添加新事件
        st.markdown("#### 添加新事件")
        
        with st.form("add_event_form"):
            event_title = st.text_input("事件标题", placeholder="例如：团队会议")
            
            col_date1, col_date2 = st.columns(2)
            with col_date1:
                event_date = st.date_input("日期", value=st.session_state.selected_date)
            with col_date2:
                event_time = st.time_input("时间", value=datetime.time(9, 0))
            
            col_start, col_end = st.columns(2)
            with col_start:
                start_hour = st.slider("开始时间（小时）", 0, 23, 9)
                start_minute = st.slider("开始时间（分钟）", 0, 55, 0, step=5)
            with col_end:
                end_hour = st.slider("结束时间（小时）", 0, 23, 10)
                end_minute = st.slider("结束时间（分钟）", 0, 55, 0, step=5)
            
            event_description = st.text_area("事件描述", placeholder="详细描述...")
            
            submitted = st.form_submit_button("添加事件")
            
            if submitted and event_title:
                # 创建事件
                start_time = datetime.datetime.combine(event_date, datetime.time(start_hour, start_minute))
                end_time = datetime.datetime.combine(event_date, datetime.time(end_hour, end_minute))
                
                event = {
                    "id": len(st.session_state.calendar_events) + 1,
                    "title": event_title,
                    "start_time": start_time.isoformat(),
                    "end_time": end_time.isoformat(),
                    "description": event_description,
                    "created_at": datetime.datetime.now().isoformat()
                }
                
                st.session_state.calendar_events.append(event)
                st.success(f"事件 '{event_title}' 已添加！")
                st.rerun()
        
        # 显示选中日期的日程
        st.divider()
        st.markdown(f"#### 📌 {st.session_state.selected_date} 的日程")
        
        selected_events = []
        for event in st.session_state.calendar_events:
            event_start = datetime.datetime.fromisoformat(event["start_time"]).date()
            if event_start == st.session_state.selected_date:
                selected_events.append(event)
        
        if not selected_events:
            st.info("该日期没有安排任何日程。")
        else:
            for event in selected_events:
                with st.expander(f"📅 {event['title']} ({event['id']})", expanded=False):
                    start_time = datetime.datetime.fromisoformat(event["start_time"])
                    end_time = datetime.datetime.fromisoformat(event["end_time"])
                    
                    st.write(f"**时间**: {start_time.strftime('%H:%M')} - {end_time.strftime('%H:%M')}")
                    if event["description"]:
                        st.write(f"**描述**: {event['description']}")
                    st.write(f"**创建时间**: {datetime.datetime.fromisoformat(event['created_at']).strftime('%Y-%m-%d %H:%M:%S')}")
                    
                    col_edit, col_del = st.columns(2)
                    with col_edit:
                        if st.button("✏️ 编辑", key=f"edit_{event['id']}"):
                            st.info("编辑功能将在后续版本中实现")
                    with col_del:
                        if st.button("🗑️ 删除", key=f"del_{event['id']}"):
                            st.session_state.calendar_events = [e for e in st.session_state.calendar_events if e["id"] != event["id"]]
                            st.success(f"事件 '{event['title']}' 已删除")
                            st.rerun()

# 通用聊天输入（在所有模式下都显示）
st.divider()
st.subheader("💬 智能对话")

if prompt := st.chat_input("请输入您的问题或指令..."):
    # 添加用户消息到对话历史
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # 发送请求到后端
    try:
        response = requests.post(
            API_URL,
            json={"message": prompt, "topic": topic}
        )
        response.raise_for_status()
        data = response.json()
        assistant_response = data["response"]
    except Exception as e:
        assistant_response = f"抱歉，处理请求时出错：{str(e)}"
    
    # 添加助手回复到对话历史
    st.session_state.messages.append({"role": "assistant", "content": assistant_response})
    with st.chat_message("assistant"):
        st.markdown(assistant_response)
    
    # 立即刷新界面以显示新消息
    st.rerun()

# 侧边栏功能
st.sidebar.divider()
st.sidebar.header("工具")

# 清除对话历史按钮
if st.sidebar.button("🗑️ 清除对话历史"):
    st.session_state.messages = []
    st.rerun()

# 重置知识库按钮
if st.sidebar.button("🔄 重置知识库"):
    st.session_state.knowledge_files = []
    st.success("知识库已重置")
    st.rerun()

# 重置日程按钮
if st.sidebar.button("🔄 重置日程"):
    st.session_state.calendar_events = []
    st.success("日程数据已重置")
    st.rerun()

# 显示系统信息
st.sidebar.divider()
st.sidebar.header("系统信息")
st.sidebar.info(f"当前时间: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
st.sidebar.info(f"对话历史: {len(st.session_state.messages)} 条消息")
st.sidebar.info(f"知识库文件: {len(st.session_state.knowledge_files)} 个文件")
st.sidebar.info(f"日程事件: {len(st.session_state.calendar_events)} 个事件")