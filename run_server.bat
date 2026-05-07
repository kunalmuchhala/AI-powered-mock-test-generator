@echo off

REM Navigate to project directory
cd /d E:\mock\julie-backend-main

REM Activate virtual environment
call .venv\Scripts\activate

REM Run uvicorn server
uvicorn app.main:app --host 127.0.0.1 --port 8001

pause