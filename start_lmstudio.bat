@echo off
title LM Studio + Maxping Bot Auto Start
color 0B

echo ========================================
echo   AUTO START: LM STUDIO + BOT
echo ========================================
echo.

REM Đường dẫn LM Studio (thay đổi nếu cài ở chỗ khác)
set LMSTUDIO_PATH="C:\Program Files\LM Studio\LM Studio.exe"

REM Kiểm tra LM Studio đã cài chưa
if not exist %LMSTUDIO_PATH% (
    echo [ERROR] Khong tim thay LM Studio!
    echo Vui long cai dat LM Studio hoac sua duong dan trong file bat
    pause
    exit /b 1
)

echo [1/4] Starting LM Studio...
start "" %LMSTUDIO_PATH%

REM Đợi 30 giây để LM Studio load model
echo [2/4] Waiting for LM Studio to load model (30s)...
timeout /t 30 /nobreak

REM Kiểm tra server
echo [3/4] Checking LM Studio Server...
curl -s http://127.0.0.1:1234/v1/models >nul 2>&1
if %errorlevel% equ 0 (
    echo [OK] LM Studio Server ready!
) else (
    echo [WARNING] Server chua san sang, doi them 15s...
    timeout /t 15 /nobreak
    curl -s http://127.0.0.1:1234/v1/models >nul 2>&1
    if %errorlevel% neq 0 (
        echo [ERROR] LM Studio Server khong khoi dong duoc!
        echo Vui long kiem tra LM Studio va khoi dong Server thu cong.
        pause
        exit /b 1
    )
)

echo.
echo [4/4] Starting Maxping Bot...
cd /d %~dp0
call start_bot.bat
