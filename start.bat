@echo off
setlocal
set PY=%~dp0venv\Scripts\python.exe
start "" "%PY%" -m uvicorn backend.main:app --port 8000 --reload
timeout /t 2 /nobreak >nul
"%PY%" -m streamlit run frontend/app.py
endlocal
