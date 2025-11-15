@echo off
title Maxping Bot - Test Setup
color 0D

echo ========================================
echo   MAXPING BOT - KIEM TRA CAU HINH
echo ========================================
echo.

set ERROR_COUNT=0

REM Test 1: Python
echo [TEST 1/5] Python installation...
python --version >nul 2>&1
if %errorlevel% equ 0 (
    python --version
    echo [OK] Python da duoc cai dat
) else (
    echo [FAIL] Python chua duoc cai dat hoac chua co trong PATH
    set /a ERROR_COUNT+=1
)

echo.
REM Test 2: pip
echo [TEST 2/5] pip installation...
pip --version >nul 2>&1
if %errorlevel% equ 0 (
    pip --version
    echo [OK] pip da san sang
) else (
    echo [FAIL] pip chua duoc cai dat
    set /a ERROR_COUNT+=1
)

echo.
REM Test 3: Python packages
echo [TEST 3/5] Python packages...
pip show pyTelegramBotAPI >nul 2>&1
if %errorlevel% equ 0 (
    echo [OK] pyTelegramBotAPI: INSTALLED
) else (
    echo [FAIL] pyTelegramBotAPI: NOT INSTALLED
    set /a ERROR_COUNT+=1
)

pip show requests >nul 2>&1
if %errorlevel% equ 0 (
    echo [OK] requests: INSTALLED
) else (
    echo [FAIL] requests: NOT INSTALLED
    set /a ERROR_COUNT+=1
)

pip show gTTS >nul 2>&1
if %errorlevel% equ 0 (
    echo [OK] gTTS: INSTALLED
) else (
    echo [FAIL] gTTS: NOT INSTALLED
    set /a ERROR_COUNT+=1
)

echo.
REM Test 4: LM Studio Server
echo [TEST 4/5] LM Studio Server...
curl -s http://127.0.0.1:1234/v1/models >nul 2>&1
if %errorlevel% equ 0 (
    echo [OK] LM Studio Server dang chay tren port 1234
    echo Models available:
    curl -s http://127.0.0.1:1234/v1/models
) else (
    echo [FAIL] LM Studio Server chua chay hoac khong ket noi duoc
    echo Vui long khoi dong LM Studio va Start Server
    set /a ERROR_COUNT+=1
)

echo.
REM Test 5: Bot file
echo [TEST 5/5] Bot file...
if exist "maxping_bot.py" (
    echo [OK] maxping_bot.py: FOUND
) else (
    echo [FAIL] maxping_bot.py: NOT FOUND
    set /a ERROR_COUNT+=1
)

echo.
echo ========================================
echo   KET QUA KIEM TRA
echo ========================================
if %ERROR_COUNT% equ 0 (
    echo [SUCCESS] Tat ca cac kiem tra THANH CONG!
    echo Bot san sang de chay.
    echo.
    echo Chay bot: start_bot.bat
) else (
    echo [WARNING] Co %ERROR_COUNT% loi can khac phuc!
    echo Vui long xem lai cac buoc [FAIL] o tren.
)
echo.
pause
