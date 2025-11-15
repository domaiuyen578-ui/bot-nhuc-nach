@echo off
title MAXPING BOT V10
color 0A

echo ========================================
echo   MAXPING BOT V10 - AUTO START
echo ========================================
echo.

REM Kiểm tra LM Studio Server
echo [1/3] Checking LM Studio Server...
timeout /t 3 /nobreak >nul
curl -s http://127.0.0.1:1234/v1/models >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] LM Studio Server chua chay!
    echo Vui long khoi dong LM Studio truoc.
    pause
    exit /b 1
)
echo [OK] LM Studio Server dang chay

echo.
echo [2/3] Starting Maxping Bot...
cd /d %~dp0
python maxping_bot.py

echo.
echo [3/3] Bot stopped. Press any key to restart...
pause
goto :eof
