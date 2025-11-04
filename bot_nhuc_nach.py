import sqlite3
import datetime
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, CallbackContext

# ==================== CẤU HÌNH ====================
ALLOWED_USERS = [6144793163, 8317388083, 8033355355]
DB_FILE = "data.db"
TOKEN = "8317308083:AAG2Ywcml4tC6TqkQYjgKupP8dehfEJcZNY"
GIF_URL = "https://media.tenor.com/6HLIlRslSp8AAAAM/goodmorning-tomandjerry.gif"

# ==================== DATABASE ====================
def init_db():
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS groups (
            chat_id TEXT PRIMARY KEY,
            ck_vao REAL DEFAULT 2.5,
            ck_ra REAL DEFAULT 0,
            tigia_vao INTEGER DEFAULT 27000,
            tigia_ra INTEGER DEFAULT 26500,
            da_tt REAL DEFAULT 0,
            so_du_usd REAL DEFAULT 0
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            chat_id TEXT,
            loai TEXT,
            thoigian TEXT,
            so_tien INTEGER
        )
    """)
    conn.commit()
    conn.close()

def get_group(chat_id):
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("SELECT * FROM groups WHERE chat_id = ?", (chat_id,))
    row = cur.fetchone()
    if not row:
        cur.execute("INSERT INTO groups (chat_id) VALUES (?)", (chat_id,))
        conn.commit()
        row = (chat_id, 2.5, 0, 27000, 26500, 0, 0)
    conn.close()
    return {
        "ck_vao": row[1], "ck_ra": row[2], "tigia_vao": row[3],
        "tigia_ra": row[4], "da_tt": row[5], "so_du_usd": row[6]
    }

def update_group(chat_id, key, value):
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute(f"UPDATE groups SET {key} = ? WHERE chat_id = ?", (value, chat_id))
    conn.commit()
    conn.close()

def add_transaction(chat_id, loai, so_tien):
    now = datetime.datetime.now().strftime("%H:%M:%S %d/%m/%Y")
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("INSERT INTO transactions (chat_id, loai, thoigian, so_tien) VALUES (?, ?, ?, ?)",
                (chat_id, loai, now, so_tien))
    conn.commit()
    conn.close()

def get_transactions(chat_id, loai):
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("SELECT thoigian, so_tien FROM transactions WHERE chat_id = ? AND loai = ?", (chat_id, loai))
    rows = cur.fetchall()
    conn.close()
    return rows

def reset_group(chat_id):
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("DELETE FROM transactions WHERE chat_id = ?", (chat_id,))
    cur.execute("UPDATE groups SET da_tt = 0, so_du_usd = 0 WHERE chat_id = ?", (chat_id,))
    conn.commit()
    conn.close()

# ==================== HÀM TIỆN ÍCH ====================
def round_usd(amount): return int(round(amount))
def format_currency(amount): return f"{int(amount):,}".replace(",", ".")

def update_usd_balance(chat_id):
    g = get_group(chat_id)
    vao = get_transactions(chat_id, "vao")
    ra = get_transactions(chat_id, "ra")
    tong_vao = sum(gd[1] for gd in vao)
    tong_ra = sum(gd[1] for gd in ra)
    usd_vao = round_usd((tong_vao * (1 - g["ck_vao"]/100)) / g["tigia_vao"]) if tong_vao else 0
    usd_ra = round_usd((tong_ra * (1 - g["ck_ra"]/100)) / g["tigia_ra"]) if tong_ra else 0
    so_du = usd_vao - usd_ra - g["da_tt"]
    update_group(chat_id, "so_du_usd", so_du)
    return so_du

def generate_report(chat_id):
    g = get_group(chat_id)
    vao = get_transactions(chat_id, "vao")
    ra = get_transactions(chat_id, "ra")
    today = datetime.datetime.now().strftime("%d/%m/%Y")
    tong_vao = sum(gd[1] for gd in vao)
    tong_ra = sum(gd[1] for gd in ra)
    usd_vao = round_usd((tong_vao * (1 - g["ck_vao"]/100)) / g["tigia_vao"]) if tong_vao else 0
    usd_ra = round_usd((tong_ra * (1 - g["ck_ra"]/100)) / g["tigia_ra"]) if tong_ra else 0

    report = f"""*BÁO CÁO {today}*
───────────────────────────
*Tiền vào* ({len(vao)} giao dịch):
"""
    report += "\n".join([f"`{gd[0]}` {format_currency(gd[1])} VND" for gd in vao]) if vao else "Không có giao dịch\n"
    report += f"""
───────────────────────────
*Tiền ra* ({len(ra)} giao dịch):
"""
    report += "\n".join([f"`{gd[0]}` {format_currency(gd[1])} VND" for gd in ra]) if ra else "Không có giao dịch\n"
    report += f"""
───────────────────────────
CK vào: `{g['ck_vao']}%` | Tỷ giá: `{format_currency(g['tigia_vao'])}`
CK ra: `{g['ck_ra']}%` | Tỷ giá: `{format_currency(g['tigia_ra'])}`
───────────────────────────
Tổng vào: `{format_currency(tong_vao)}` VND (`{usd_vao}` USD)
Tổng ra: `{format_currency(tong_ra)}` VND (`{usd_ra}` USD)
───────────────────────────
Doanh thu: `{usd_vao - usd_ra}` USD
Đã thanh toán: `{g['da_tt']}` USD
*Số dư*: `{g['so_du_usd']}` USD"""
    return report

def get_huongdan():
    return """*HƯỚNG DẪN SỬ DỤNG BOT NHỨC NÁCH*

*GHI NHẬN*
 • `+50000000` → 50 triệu vào
 • `-30000000` → 30 triệu ra

*CẬP NHẬT*
 • `CKV_2.5` → CK vào
 • `TGV_27200` → Tỷ giá mua

*THANH TOÁN*
 • `TT+150` → Cộng 150 USD

*XEM & RESET*
 • `BAOCAO` → Xem báo cáo
 • `RESET` → Xóa dữ liệu
 • `HUONGDAN` → Xem hướng dẫn

*Chỉ admin mới dùng được!*"""

# ==================== LỜI CHÀO VỚI GIF ====================
async def daily_greeting(context: CallbackContext):
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("SELECT DISTINCT chat_id FROM groups")
    chat_ids = [row[0] for row in cur.fetchall()]
    conn.close()

    today = datetime.datetime.now().strftime("%d/%m/%Y")
    lines = [
        f"*CHÀO BUỔI SÁNG - {today}*",
        "*(BÓT NHỨC NÁCH)*",
        "Chúc tất cả thành viên...",
        "Có một ngày *tốt lành* và *giao dịch thuận lợi*!",
        "Gõ `HUONGDAN` để xem cách dùng nhé anh em "
    ]

    for chat_id in chat_ids:
        if int(chat_id) >= 0: continue
        try:
            await context.bot.send_animation(chat_id=chat_id, animation=GIF_URL, caption="Chào buổi sáng vui vẻ!")
            await asyncio.sleep(1)
            message = None
            for i, line in enumerate(lines):
                current_text = "\n\n".join(lines[:i+1])
                await context.bot.send_chat_action(chat_id=chat_id, action="typing")
                if message is None:
                    message = await context.bot.send_message(chat_id=chat_id, text=current_text, parse_mode='Markdown')
                else:
                    await message.edit_text(current_text, parse_mode='Markdown')
                await asyncio.sleep(1.3 if i < 2 else 1.8)
            final = "\n\n".join(lines) + "\n\n*_Bot Nhức Nách – Đồng hành cùng bạn!_*"
            await asyncio.sleep(1)
            await message.edit_text(final, parse_mode='Markdown')
        except Exception as e:
            print(f"Lỗi gửi chào nhóm {chat_id}: {e}")

# ==================== XỬ LÝ TIN NHẮN ====================
async def handle_message(update: Update, context: CallbackContext):
    text = update.message.text.strip()
    chat_id = str(update.message.chat_id)
    user_id = update.effective_user.id

    if user_id not in ALLOWED_USERS:
        return

    try:
        if text.upper() == "HUONGDAN":
            await update.message.reply_text(get_huongdan(), parse_mode='Markdown')
            return

        if text.startswith("CKV_"):
            val = float(text.split("_")[1].replace("%", ""))
            update_group(chat_id, "ck_vao", val)
            await update.message.reply_text(f"CK vào: {val}%")

        elif text.startswith("CKR_"):
            val = float(text.split("_")[1].replace("%", ""))
            update_group(chat_id, "ck_ra", val)
            await update.message.reply_text(f"CK ra: {val}%")

        elif text.startswith("TGV_"):
            val = int(text.split("_")[1])
            update_group(chat_id, "tigia_vao", val)
            await update.message.reply_text(f"Tỷ giá mua: {val}")

        elif text.startswith("TGR_"):
            val = int(text.split("_")[1])
            update_group(chat_id, "tigia_ra", val)
            await update.message.reply_text(f"Tỷ giá bán: {val}")

        elif text.upper().startswith("TT+"):
            val = float(text[3:])
            g = get_group(chat_id)
            update_group(chat_id, "da_tt", g["da_tt"] + round_usd(val))
            so_du = update_usd_balance(chat_id)
            await update.message.reply_text(f"Đã cộng {val} USD | Số dư: {so_du}")
            await update.message.reply_text(generate_report(chat_id), parse_mode='Markdown')

        elif text.upper().startswith("TT-"):
            val = float(text[3:])
            g = get_group(chat_id)
            update_group(chat_id, "da_tt", g["da_tt"] - round_usd(val))
            so_du = update_usd_balance(chat_id)
            await update.message.reply_text(f"Đã trừ {val} USD | Số dư: {so_du}")
            await update.message.reply_text(generate_report(chat_id), parse_mode='Markdown')

        elif text.upper() == "RESET":
            reset_group(chat_id)
            await update.message.reply_text("Dữ liệu nhóm đã được reset!")

        elif text.startswith("+"):
            amount = int(text[1:].replace(".", "").replace(",", ""))
            add_transaction(chat_id, "vao", amount)
            so_du = update_usd_balance(chat_id)
            await update.message.reply_text(f"+{format_currency(amount)} VND")
            await update.message.reply_text(generate_report(chat_id), parse_mode='Markdown')

        elif text.startswith("-"):
            amount = int(text[1:].replace(".", "").replace(",", ""))
            add_transaction(chat_id, "ra", amount)
            so_du = update_usd_balance(chat_id)
            await update.message.reply_text(f"-{format_currency(amount)} VND")
            await update.message.reply_text(generate_report(chat_id), parse_mode='Markdown')

        elif text.upper() == "BAOCAO":
            update_usd_balance(chat_id)
            await update.message.reply_text(generate_report(chat_id), parse_mode='Markdown')

    except Exception as e:
        print("Lỗi lệnh:", e)
        await update.message.reply_text("Lệnh không hợp lệ!")

# ==================== CHẠY BOT ====================
if __name__ == "__main__":
    init_db()
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    app.job_queue.run_daily(
        daily_greeting,
        time=datetime.time(hour=8, minute=0, tzinfo=datetime.timezone(datetime.timedelta(hours=7))),
        days=(0,1,2,3,4,5,6)
    )

    print("BOT NHỨC NÁCH ĐANG CHẠY... (8:00 AM có GIF + hiệu ứng)")
    app.run_polling(drop_pending_updates=True)