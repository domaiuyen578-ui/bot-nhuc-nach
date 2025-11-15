# 🚀 HƯỚNG DẪN CHẠY MAXPING BOT TRÊN WINDOWS VPS

## 📋 MỤC LỤC
1. [Yêu cầu hệ thống](#yêu-cầu-hệ-thống)
2. [Cài đặt Python](#cài-đặt-python)
3. [Cài đặt LM Studio (AI Local)](#cài-đặt-lm-studio)
4. [Cài đặt Bot](#cài-đặt-bot)
5. [Chạy Bot](#chạy-bot)
6. [Tự động khởi động](#tự-động-khởi-động)
7. [Khắc phục lỗi](#khắc-phục-lỗi)

---

## 🖥️ YÊU CẦU HỆ THỐNG

### Tối thiểu:
- **OS**: Windows Server 2016/2019/2022 hoặc Windows 10/11
- **RAM**: 8GB (khuyến nghị 16GB cho AI model)
- **CPU**: 4 cores (khuyến nghị 8 cores)
- **Ổ cứng**: 20GB trống (cho model AI)
- **Internet**: Kết nối ổn định

### Khuyến nghị cho hiệu suất tốt nhất:
- **RAM**: 16GB+
- **CPU**: Intel i7/AMD Ryzen 7 hoặc cao hơn
- **GPU**: NVIDIA RTX 3060+ (tùy chọn, tăng tốc AI)
- **SSD**: 50GB+ cho model và cache

---

## 🐍 BƯỚC 1: CÀI ĐẶT PYTHON

### 1.1. Tải Python
1. Truy cập: https://www.python.org/downloads/
2. Tải **Python 3.11.x** (phiên bản ổn định nhất)
3. Chạy file cài đặt `.exe`

### 1.2. Cài đặt Python
**⚠️ QUAN TRỌNG**: Khi cài đặt:
- ✅ **BẮT BUỘC** tích chọn: **"Add Python to PATH"**
- ✅ Chọn **"Install for all users"**
- ✅ Chọn **"Customize installation"**
- ✅ Tích tất cả options (pip, tcl/tk, documentation)
- ✅ Chọn đường dẫn: `C:\Python311\`

### 1.3. Kiểm tra cài đặt
Mở **Command Prompt** (cmd) hoặc **PowerShell**:
```cmd
python --version
```
Kết quả: `Python 3.11.x`

```cmd
pip --version
```
Kết quả: `pip 23.x.x from C:\Python311\...`

**Nếu lỗi "python is not recognized":**
```cmd
# Thêm Python vào PATH thủ công
setx PATH "%PATH%;C:\Python311;C:\Python311\Scripts"
```
Sau đó **đóng và mở lại CMD**.

---

## 🤖 BƯỚC 2: CÀI ĐẶT LM STUDIO (AI LOCAL)

### 2.1. Tải LM Studio
1. Truy cập: https://lmstudio.ai/
2. Tải phiên bản **Windows (x64)**
3. Cài đặt vào `C:\Program Files\LM Studio\`

### 2.2. Tải Model AI
1. Mở **LM Studio**
2. Vào tab **"Search"** (🔍)
3. Tìm kiếm: **"Phi-3-mini-4k-instruct"**
4. Chọn model: **"microsoft/Phi-3-mini-4k-instruct-gguf"**
5. Tải phiên bản: **Q4_K_M** (cân bằng tốc độ/chất lượng)
   - Dung lượng: ~2.5GB
   - RAM cần: ~4GB

**Các model khác (tùy chọn):**
- **Phi-3-mini** (Q4_K_M): Nhẹ, nhanh, RAM thấp ✅ Khuyến nghị
- **Llama-3-8B** (Q4_K_M): Mạnh hơn, cần 8GB RAM
- **Mistral-7B** (Q4_K_M): Cân bằng, cần 6GB RAM

### 2.3. Khởi động Server AI
1. Vào tab **"Local Server"** (🖥️)
2. Chọn model vừa tải: **Phi-3-mini-4k-instruct**
3. Cấu hình:
   - **Port**: `1234` (mặc định)
   - **Context Length**: `4096`
   - **GPU Offload**: `Auto` (nếu có GPU NVIDIA)
   - **CPU Threads**: `4-8` (tùy CPU)
4. Click **"Start Server"**
5. Đợi đến khi thấy: ✅ **"Server running on http://127.0.0.1:1234"**

### 2.4. Kiểm tra Server
Mở trình duyệt, truy cập:
```
http://127.0.0.1:1234/v1/models
```
Kết quả: Hiển thị JSON với thông tin model

**Hoặc dùng PowerShell:**
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:1234/v1/models" -Method Get
```

---

## 📦 BƯỚC 3: CÀI ĐẶT BOT

### 3.1. Tạo thư mục dự án
```cmd
cd C:\
mkdir MaxpingBot
cd MaxpingBot
```

### 3.2. Tải code bot
**Cách 1: Tải từ GitHub (nếu có)**
```cmd
git clone https://github.com/your-repo/maxping-bot.git
cd maxping-bot
```

**Cách 2: Tạo file thủ công**
1. Tạo file `maxping_bot.py` (copy code từ file đã cung cấp)
2. Tạo file `requirements_maxping.txt` với nội dung:
```txt
pyTelegramBotAPI==4.14.0
requests==2.31.0
gTTS==2.5.0
```

### 3.3. Cấu hình Bot Token
1. Mở file `maxping_bot.py` bằng **Notepad++** hoặc **VS Code**
2. Tìm dòng:
```python
TOKEN = "527854688:AAF12XTLYn-3fZfRJF_mB3EgoWM2jv4KGsw"
```
3. Thay bằng **Token mới** từ **@BotFather**:
   - Mở Telegram, tìm **@BotFather**
   - Gửi: `/newbot`
   - Đặt tên bot: `MaxpingBot`
   - Đặt username: `maxping_ai_bot`
   - Copy token nhận được
4. Lưu file

### 3.4. Cài đặt thư viện Python
```cmd
cd C:\MaxpingBot
pip install -r requirements_maxping.txt
```

**Nếu lỗi SSL/Certificate:**
```cmd
pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org -r requirements_maxping.txt
```

**Nếu lỗi timeout:**
```cmd
pip install --default-timeout=100 -r requirements_maxping.txt
```

### 3.5. Kiểm tra cài đặt
```cmd
pip list | findstr "pyTelegramBotAPI requests gTTS"
```
Kết quả phải hiển thị 3 thư viện với version.

---

## ▶️ BƯỚC 4: CHẠY BOT

### 4.1. Khởi động LM Studio Server
1. Mở **LM Studio**
2. Tab **"Local Server"** → Click **"Start Server"**
3. Đợi đến khi thấy: ✅ **"Server running"**

### 4.2. Chạy Bot
Mở **Command Prompt** mới:
```cmd
cd C:\MaxpingBot
python maxping_bot.py
```

**Kết quả thành công:**
```
INFO - MAXPING BOT V10 – FULL LỆNH – KHỞI ĐỘNG!
INFO - Started polling.
```

### 4.3. Test Bot trên Telegram
1. Mở Telegram, tìm bot của bạn (ví dụ: `@maxping_ai_bot`)
2. Gửi: `/start`
3. Bot trả lời danh sách lệnh → ✅ **Thành công!**

### 4.4. Test các lệnh
```
/ai Xin chào
/web google.com
/hack wifi
/noi Xin chào
```

---

## 🔄 BƯỚC 5: TỰ ĐỘNG KHỞI ĐỘNG

### 5.1. Tạo file khởi động (Batch Script)

**File: `C:\MaxpingBot\start_bot.bat`**
```batch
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
cd /d C:\MaxpingBot
python maxping_bot.py

echo.
echo [3/3] Bot stopped. Press any key to restart...
pause
goto :eof
```

**Cách dùng:**
- Double-click file `start_bot.bat` để chạy bot
- Bot sẽ tự động kiểm tra LM Studio trước khi khởi động

### 5.2. Tự động khởi động khi Windows boot

#### Cách 1: Task Scheduler (Khuyến nghị)

1. Mở **Task Scheduler** (Tìm kiếm "Task Scheduler" trong Start Menu)
2. Click **"Create Basic Task"**
3. Cấu hình:
   - **Name**: `Maxping Bot AutoStart`
   - **Trigger**: `When the computer starts`
   - **Action**: `Start a program`
   - **Program**: `C:\Python311\python.exe`
   - **Arguments**: `C:\MaxpingBot\maxping_bot.py`
   - **Start in**: `C:\MaxpingBot`
4. Tích chọn:
   - ✅ **"Run whether user is logged on or not"**
   - ✅ **"Run with highest privileges"**
5. Click **OK**

**Thêm delay để đợi LM Studio:**
1. Right-click task vừa tạo → **Properties**
2. Tab **"Triggers"** → Edit trigger
3. Tích **"Delay task for"**: `2 minutes`
4. Click **OK**

#### Cách 2: Startup Folder (Đơn giản hơn)

1. Nhấn `Win + R`, gõ: `shell:startup`
2. Copy file `start_bot.bat` vào thư mục này
3. Tạo shortcut của LM Studio vào thư mục này (để tự động khởi động LM Studio)

### 5.3. Tự động khởi động LM Studio Server

**File: `C:\MaxpingBot\start_lmstudio.bat`**
```batch
@echo off
echo Starting LM Studio Server...

REM Đường dẫn LM Studio (thay đổi nếu cài ở chỗ khác)
set LMSTUDIO_PATH="C:\Program Files\LM Studio\LM Studio.exe"

REM Khởi động LM Studio
start "" %LMSTUDIO_PATH%

REM Đợi 30 giây để LM Studio load model
echo Waiting for LM Studio to load model (30s)...
timeout /t 30 /nobreak

REM Kiểm tra server
curl -s http://127.0.0.1:1234/v1/models
if %errorlevel% equ 0 (
    echo [OK] LM Studio Server ready!
) else (
    echo [WARNING] Server chua san sang, doi them...
    timeout /t 15 /nobreak
)

echo.
echo Starting Bot...
call C:\MaxpingBot\start_bot.bat
```

**Thêm vào Task Scheduler:**
- Tạo task mới với program: `C:\MaxpingBot\start_lmstudio.bat`
- Trigger: `At system startup`
- Delay: `1 minute`

---

## 🔧 BƯỚC 6: KHẮC PHỤC LỖI

### Lỗi 1: "python is not recognized"
**Nguyên nhân**: Python chưa được thêm vào PATH

**Giải pháp:**
```cmd
# Thêm Python vào PATH
setx PATH "%PATH%;C:\Python311;C:\Python311\Scripts"

# Hoặc thêm thủ công:
# 1. Right-click "This PC" → Properties
# 2. Advanced system settings → Environment Variables
# 3. System variables → Path → Edit
# 4. Add: C:\Python311 và C:\Python311\Scripts
```

### Lỗi 2: "AI đang load... (5s)" hoặc "AI tạm nghỉ"
**Nguyên nhân**: LM Studio Server chưa chạy hoặc model chưa load

**Giải pháp:**
1. Mở LM Studio
2. Tab "Local Server" → Start Server
3. Đợi model load xong (có thông báo "Server running")
4. Test: `curl http://127.0.0.1:1234/v1/models`

### Lỗi 3: "Connection refused" hoặc "Timeout"
**Nguyên nhân**: Port 1234 bị chặn hoặc LM Studio dùng port khác

**Giải pháp:**
```cmd
# Kiểm tra port đang dùng
netstat -ano | findstr :1234

# Nếu LM Studio dùng port khác (ví dụ: 5000):
# Sửa file maxping_bot.py:
LM_URL = "http://127.0.0.1:5000/v1/chat/completions"
```

### Lỗi 4: "ModuleNotFoundError: No module named 'telebot'"
**Nguyên nhân**: Thư viện chưa cài đặt đúng

**Giải pháp:**
```cmd
pip uninstall pyTelegramBotAPI
pip install pyTelegramBotAPI==4.14.0
```

### Lỗi 5: Bot không trả lời trên Telegram
**Nguyên nhân**: Token sai hoặc bot chưa được start

**Giải pháp:**
1. Kiểm tra token trong file `maxping_bot.py`
2. Trên Telegram, tìm @BotFather
3. Gửi: `/mybots` → Chọn bot → API Token
4. Copy token mới và thay vào code
5. Restart bot

### Lỗi 6: "gTTS error" khi dùng /noi
**Nguyên nhân**: Không có kết nối internet hoặc Google TTS bị chặn

**Giải pháp:**
```cmd
# Cài lại gTTS
pip uninstall gTTS
pip install gTTS==2.5.0

# Hoặc dùng proxy (nếu Google bị chặn):
# Thêm vào code:
import os
os.environ['HTTP_PROXY'] = 'http://your-proxy:port'
os.environ['HTTPS_PROXY'] = 'http://your-proxy:port'
```

### Lỗi 7: Bot bị crash sau vài giờ
**Nguyên nhân**: Memory leak hoặc LM Studio hết RAM

**Giải pháp:**
1. Tăng RAM cho VPS (khuyến nghị 16GB)
2. Giảm `max_workers` trong code:
```python
executor = ThreadPoolExecutor(max_workers=10)  # Giảm từ 30 xuống 10
```
3. Restart bot định kỳ bằng Task Scheduler (mỗi 12 giờ)

### Lỗi 8: "Firewall blocked"
**Nguyên nhân**: Windows Firewall chặn Python

**Giải pháp:**
```cmd
# Mở PowerShell với quyền Admin:
New-NetFirewallRule -DisplayName "Python" -Direction Inbound -Program "C:\Python311\python.exe" -Action Allow
New-NetFirewallRule -DisplayName "Python" -Direction Outbound -Program "C:\Python311\python.exe" -Action Allow
```

---

## 📊 GIÁM SÁT VÀ TỐI ƯU

### Kiểm tra tài nguyên
```cmd
# CPU và RAM usage
tasklist | findstr python

# Chi tiết hơn
wmic process where name="python.exe" get ProcessId,WorkingSetSize,CommandLine
```

### Log file
Thêm vào đầu file `maxping_bot.py`:
```python
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('C:\\MaxpingBot\\bot.log'),
        logging.StreamHandler()
    ]
)
```

### Tối ưu hiệu suất
1. **Giảm max_tokens** (nếu bot chậm):
```python
"max_tokens": 300,  # Giảm từ 450
```

2. **Tăng timeout** (nếu AI hay timeout):
```python
r = requests.post(LM_URL, json={...}, timeout=15)  # Tăng từ 7s
```

3. **Dùng model nhẹ hơn**:
   - Phi-3-mini Q3_K_M (nhẹ hơn, nhanh hơn)
   - TinyLlama (cực nhẹ, 1GB RAM)

---

## 🎯 CHECKLIST HOÀN THÀNH

- [ ] Python 3.11 đã cài đặt và có trong PATH
- [ ] LM Studio đã cài đặt
- [ ] Model Phi-3-mini-4k-instruct đã tải
- [ ] LM Studio Server chạy trên port 1234
- [ ] Bot token đã cấu hình đúng
- [ ] Thư viện Python đã cài đặt (pyTelegramBotAPI, requests, gTTS)
- [ ] Bot chạy thành công và trả lời /start
- [ ] Test các lệnh: /ai, /web, /hack, /noi
- [ ] Tự động khởi động đã cấu hình (Task Scheduler)
- [ ] Firewall đã cho phép Python

---

## 📞 HỖ TRỢ

### Nếu vẫn gặp lỗi:
1. Kiểm tra log: `C:\MaxpingBot\bot.log`
2. Test từng bước:
   - Python: `python --version`
   - LM Studio: `curl http://127.0.0.1:1234/v1/models`
   - Bot: `python maxping_bot.py`
3. Gửi log lỗi để được hỗ trợ

### Thông tin hệ thống:
```cmd
systeminfo | findstr /C:"OS Name" /C:"Total Physical Memory"
python --version
pip list
```

---

## 🚀 NÂNG CAO

### Chạy nhiều bot cùng lúc
1. Copy thư mục `MaxpingBot` → `MaxpingBot2`
2. Đổi token trong `maxping_bot.py`
3. Chạy cả 2 bot (dùng chung 1 LM Studio Server)

### Dùng GPU để tăng tốc
1. Cài NVIDIA CUDA Toolkit: https://developer.nvidia.com/cuda-downloads
2. Trong LM Studio: Bật **"GPU Offload"** → `Max` hoặc `Auto`
3. Tốc độ tăng 3-5 lần

### Remote access
1. Cài **ngrok**: https://ngrok.com/download
2. Chạy: `ngrok http 1234`
3. Sửa `LM_URL` trong code thành URL ngrok

---

**🎉 CHÚC BẠN THÀNH CÔNG!**
