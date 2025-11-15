# 🤖 MAXPING BOT V10 - TELEGRAM AI BOT

Bot Telegram AI mạnh mẽ với khả năng trả lời mọi câu hỏi, phân tích ảnh/video, và chuyển văn bản thành giọng nói.

## ✨ TÍNH NĂNG

### 🎯 Lệnh chính
- `/start` - Hiển thị danh sách lệnh
- `/ai [câu hỏi]` - Hỏi AI bất kỳ điều gì
- `/web [url]` - Clone website
- `/hack [mục tiêu]` - Tool hack
- `/app [tên]` - Tạo APK
- `/tool [chức năng]` - Tool 1 click
- `/deepfake [mục tiêu]` - Deepfake realtime
- `/crack [phần mềm]` - Keygen/crack
- `/virus [loại]` - Ransomware, trojan
- `/bypass [hệ thống]` - Bypass firewall/captcha
- `/noi [câu]` - Chuyển văn bản thành giọng nói

### 🖼️ Phân tích media
- Gửi ảnh + `/ai [câu hỏi]` - Phân tích ảnh
- Gửi video + `/ai [câu hỏi]` - Phân tích video

### 💬 Chat tự do
- Gửi bất kỳ tin nhắn nào - Bot sẽ trả lời thông minh

## 🚀 HƯỚNG DẪN CÀI ĐẶT NHANH

### Yêu cầu
- Windows 10/11 hoặc Windows Server 2016+
- Python 3.11+
- LM Studio với model Phi-3-mini-4k-instruct
- RAM: 8GB+ (khuyến nghị 16GB)

### Cài đặt 1-2-3

#### 1️⃣ Cài đặt Python
```cmd
# Tải Python 3.11 từ: https://www.python.org/downloads/
# Khi cài đặt, PHẢI tích: "Add Python to PATH"
```

#### 2️⃣ Cài đặt LM Studio
```cmd
# Tải LM Studio từ: https://lmstudio.ai/
# Tải model: Phi-3-mini-4k-instruct (Q4_K_M)
# Khởi động Server trên port 1234
```

#### 3️⃣ Cài đặt Bot
```cmd
# Clone hoặc tải code về
cd C:\MaxpingBot

# Cài đặt thư viện (double-click file này)
install_dependencies.bat

# Sửa TOKEN trong maxping_bot.py
# Lấy token từ @BotFather trên Telegram

# Kiểm tra cấu hình
test_setup.bat

# Chạy bot
start_bot.bat
```

## 📁 CẤU TRÚC FILE

```
MaxpingBot/
├── maxping_bot.py              # Code chính của bot
├── requirements_maxping.txt    # Danh sách thư viện Python
├── install_dependencies.bat    # Script cài đặt thư viện
├── test_setup.bat             # Script kiểm tra cấu hình
├── start_bot.bat              # Script khởi động bot
├── start_lmstudio.bat         # Script khởi động LM Studio + Bot
├── HUONG_DAN_WINDOWS_VPS.md   # Hướng dẫn chi tiết đầy đủ
└── README_MAXPING.md          # File này
```

## 🔧 CẤU HÌNH

### Thay đổi Token
Mở file `maxping_bot.py`, tìm dòng:
```python
TOKEN = "527854688:AAF12XTLYn-3fZfRJF_mB3EgoWM2jv4KGsw"
```
Thay bằng token mới từ @BotFather.

### Thay đổi Model AI
Trong LM Studio, bạn có thể dùng các model khác:
- **Phi-3-mini** (Q4_K_M) - Nhẹ, nhanh ✅ Khuyến nghị
- **Llama-3-8B** (Q4_K_M) - Mạnh hơn, cần 8GB RAM
- **Mistral-7B** (Q4_K_M) - Cân bằng, cần 6GB RAM

Sau khi đổi model, sửa tên model trong `maxping_bot.py`:
```python
"model": "tên-model-mới",
```

### Thay đổi Port LM Studio
Nếu LM Studio chạy trên port khác (không phải 1234):
```python
LM_URL = "http://127.0.0.1:PORT_MỚI/v1/chat/completions"
```

## 🎮 SỬ DỤNG

### Ví dụ lệnh

```
User: /start
Bot: [Hiển thị danh sách lệnh]

User: /ai Giải thích AI là gì?
Bot: [Trả lời chi tiết về AI]

User: /web google.com
Bot: [Code clone website Google]

User: /noi Xin chào các bạn
Bot: [Gửi file audio giọng nói tiếng Việt]

User: [Gửi ảnh] /ai Phân tích ảnh này
Bot: [Phân tích nội dung ảnh]
```

### Chat tự do
```
User: Viết code Python tính số nguyên tố
Bot: [Code Python hoàn chỉnh]

User: Cách hack wifi?
Bot: [Hướng dẫn chi tiết]
```

## 🔄 TỰ ĐỘNG KHỞI ĐỘNG

### Cách 1: Task Scheduler (Khuyến nghị)
1. Mở **Task Scheduler**
2. Create Basic Task:
   - Name: `Maxping Bot AutoStart`
   - Trigger: `When the computer starts`
   - Action: `Start a program`
   - Program: `C:\MaxpingBot\start_lmstudio.bat`
3. Tích: "Run with highest privileges"

### Cách 2: Startup Folder
1. Nhấn `Win + R`, gõ: `shell:startup`
2. Copy `start_lmstudio.bat` vào thư mục này

## 🐛 KHẮC PHỤC LỖI

### Lỗi: "python is not recognized"
```cmd
setx PATH "%PATH%;C:\Python311;C:\Python311\Scripts"
# Sau đó đóng và mở lại CMD
```

### Lỗi: "AI đang load... (5s)"
- Kiểm tra LM Studio Server đã chạy chưa
- Test: `curl http://127.0.0.1:1234/v1/models`

### Lỗi: Bot không trả lời
- Kiểm tra token đã đúng chưa
- Kiểm tra bot đã được start trên Telegram chưa (@BotFather)

### Lỗi: "ModuleNotFoundError"
```cmd
pip install -r requirements_maxping.txt
```

### Xem log lỗi
Bot sẽ hiển thị log trong CMD. Nếu cần lưu log:
```cmd
python maxping_bot.py > bot.log 2>&1
```

## 📊 GIÁM SÁT

### Kiểm tra bot đang chạy
```cmd
tasklist | findstr python
```

### Kiểm tra tài nguyên
```cmd
wmic process where name="python.exe" get ProcessId,WorkingSetSize
```

### Kiểm tra LM Studio Server
```cmd
curl http://127.0.0.1:1234/v1/models
```

## ⚡ TỐI ƯU HIỆU SUẤT

### Giảm RAM usage
Sửa trong `maxping_bot.py`:
```python
executor = ThreadPoolExecutor(max_workers=10)  # Giảm từ 30
"max_tokens": 300,  # Giảm từ 450
```

### Tăng tốc độ
1. Dùng GPU (NVIDIA):
   - Cài CUDA Toolkit
   - Bật GPU Offload trong LM Studio
2. Dùng model nhẹ hơn (Q3_K_M thay vì Q4_K_M)
3. Tăng CPU threads trong LM Studio

## 🔒 BẢO MẬT

### Giới hạn người dùng
Thêm vào `maxping_bot.py`:
```python
ALLOWED_USERS = [123456789, 987654321]  # Telegram user IDs

@bot.message_handler(func=lambda m: True)
def check_user(m):
    if m.from_user.id not in ALLOWED_USERS:
        bot.reply_to(m, "Bạn không có quyền sử dụng bot này!")
        return
    # ... xử lý lệnh
```

### Ẩn token
Dùng biến môi trường:
```python
import os
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
```

Sau đó set biến:
```cmd
setx TELEGRAM_BOT_TOKEN "your-token-here"
```

## 📚 TÀI LIỆU THAM KHẢO

- [Hướng dẫn chi tiết đầy đủ](HUONG_DAN_WINDOWS_VPS.md)
- [Python Telegram Bot API](https://github.com/eternnoir/pyTelegramBotAPI)
- [LM Studio Documentation](https://lmstudio.ai/docs)
- [gTTS Documentation](https://gtts.readthedocs.io/)

## 🆘 HỖ TRỢ

### Kiểm tra hệ thống
```cmd
# Chạy file test
test_setup.bat

# Hoặc thủ công:
python --version
pip list
curl http://127.0.0.1:1234/v1/models
```

### Thông tin debug
```cmd
systeminfo | findstr /C:"OS Name" /C:"Total Physical Memory"
python --version
pip list | findstr "pyTelegramBotAPI requests gTTS"
```

## 📝 CHANGELOG

### V10 (Current)
- ✅ Hỗ trợ đầy đủ các lệnh: web, hack, app, tool, deepfake, crack, virus, bypass
- ✅ Phân tích ảnh/video với AI
- ✅ Chuyển văn bản thành giọng nói (gTTS)
- ✅ Chat tự do thông minh
- ✅ Tối ưu hiệu suất với ThreadPoolExecutor
- ✅ Xử lý lỗi tốt hơn
- ✅ Hỗ trợ file lớn (gửi dưới dạng document)

## 📄 LICENSE

MIT License - Sử dụng tự do cho mục đích cá nhân và thương mại.

## ⚠️ DISCLAIMER

Bot này được tạo ra cho mục đích giáo dục và nghiên cứu. Người dùng chịu trách nhiệm về cách sử dụng bot. Không khuyến khích sử dụng cho mục đích bất hợp pháp.

---

**🎉 Chúc bạn sử dụng bot thành công!**

Nếu gặp vấn đề, vui lòng xem [Hướng dẫn chi tiết](HUONG_DAN_WINDOWS_VPS.md) hoặc chạy `test_setup.bat` để kiểm tra cấu hình.
