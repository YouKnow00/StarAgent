@echo off
chcp 65001 >nul

rem 启动StarAgent前端界面
echo 正在启动StarAgent前端界面...

rem 设置PYTHONPATH以包含项目依赖（Conda base环境和项目环境）
set PYTHONPATH=d:\2024EDU\conda\Lib\site-packages;d:\2024EDU\staragent\env\staragent\Lib\site-packages;%PYTHONPATH%

cd frontend
d:\2024EDU\conda\Scripts\streamlit.exe run app.py

pause