@echo off
chcp 65001 >nul

rem 启动StarAgent后端服务
echo 正在启动StarAgent后端服务...

rem 设置PYTHONPATH以包含项目依赖（Conda base环境和项目环境）
set PYTHONPATH=d:\2024EDU\conda\Lib\site-packages;d:\2024EDU\staragent\env\staragent\Lib\site-packages;%PYTHONPATH%

rem 使用Conda base环境的Python
d:\2024EDU\conda\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload

pause