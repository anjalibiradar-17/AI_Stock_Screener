@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\activate.bat" (
    echo Please run setup_windows.bat first.
    pause
    exit /b 1
)
call .venv\Scripts\activate.bat
if not exist ".env" (
    echo Missing .env file.
    echo Copy .env.example to .env and add your Angel One SmartAPI credentials.
    pause
    exit /b 1
)
python -m streamlit run app.py
if errorlevel 1 (
    echo The app stopped with an error. Check the terminal message above.
    pause
)
