@echo off
setlocal
cd /d "%~dp0"
echo ==============================================
echo   AI Stock Screener - Windows setup
 echo ==============================================
where py >nul 2>nul
if %errorlevel%==0 (
    py -3.11 -m venv .venv
) else (
    python -m venv .venv
)
if errorlevel 1 (
    echo Could not create the virtual environment.
    echo Install Python 3.11 from https://www.python.org/downloads/ and try again.
    pause
    exit /b 1
)
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
if errorlevel 1 goto failed
pip install -r requirements.txt
if errorlevel 1 goto failed
echo.
echo Setup complete. Next: copy .env.example to .env, fill in your Angel One details,
echo then double-click run_windows.bat.
pause
exit /b 0
:failed
echo.
echo Setup failed. Check your internet connection and Python installation.
pause
exit /b 1
