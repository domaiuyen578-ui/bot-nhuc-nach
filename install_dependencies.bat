@echo off
title Maxping Bot - Install Dependencies
color 0E

echo ========================================
echo   MAXPING BOT - CAI DAT THU VIEN
echo ========================================
echo.

REM Kiểm tra Python
echo [1/4] Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python chua duoc cai dat hoac chua co trong PATH!
    echo Vui long cai dat Python 3.11+ va them vao PATH.
    echo Download: https://www.python.org/downloads/
    pause
    exit /b 1
)
python --version
echo [OK] Python da duoc cai dat

echo.
echo [2/4] Checking pip...
pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] pip chua duoc cai dat!
    echo Chay lenh: python -m ensurepip --upgrade
    pause
    exit /b 1
)
pip --version
echo [OK] pip da san sang

echo.
echo [3/4] Installing Python packages...
echo Installing pyTelegramBotAPI...
pip install pyTelegramBotAPI==4.14.0

echo Installing requests...
pip install requests==2.31.0

echo Installing gTTS...
pip install gTTS==2.5.0

echo.
echo [4/4] Verifying installation...
pip list | findstr "pyTelegramBotAPI requests gTTS"

echo.
echo ========================================
echo   CAI DAT HOAN TAT!
echo ========================================
echo.
echo Cac thu vien da duoc cai dat:
echo - pyTelegramBotAPI (Telegram Bot API)
echo - requests (HTTP requests)
echo - gTTS (Google Text-to-Speech)
echo.
echo Buoc tiep theo:
echo 1. Cai dat LM Studio va tai model Phi-3-mini
echo 2. Khoi dong LM Studio Server (port 1234)
echo 3. Sua TOKEN trong file maxping_bot.py
echo 4. Chay: start_bot.bat
echo.
pause
