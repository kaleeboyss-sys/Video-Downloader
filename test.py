import asyncio
from datetime import datetime, timedelta, timezone
from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton

API_ID = 24375442
API_HASH = "e3317d4b688b472edb31cba0f0956fb"
BOT_TOKEN = "7872027938:AAHUXU5j_0ezc-kF8R4rKRDmxCwK-kYG28o"
ADMIN_ID = 6826196290  # ganti dengan ID admin

app = Client("bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

# Menyimpan user yang sedang mengirim bukti
pending_proof = {}  # user_id: (expire_time, produk)

TIMEOUT_MINUTES = 0.0833  # timeout 10 menit

# Tombol menu bayar
bayar_menu = InlineKeyboardMarkup([
    [InlineKeyboardButton("SUDAH_BAYAR", callback_data="SUDAH_BAYAR")],
    [InlineKeyboardButton("BATALKAN", callback_data="CANCEL_BAYAR")]
])

@app.on_message(filters.command("start"))
async def start(client, message):
    await message.reply_text(
        "🔥 Selamat datang! Klik tombol untuk lanjutkan pembayaran:",
        reply_markup=bayar_menu
    )

@app.on_callback_query()
async def callback_handler(client, callback_query):
    user_id = callback_query.from_user.id

    if callback_query.data == "SUDAH_BAYAR":
        await callback_query.message.reply_text("📸 Silahkan kirim bukti transfer Anda.")
        # Simpan waktu expired + produk contoh
        pending_proof[user_id] = (datetime.now(timezone.utc) + timedelta(minutes=TIMEOUT_MINUTES), "Produk A")
    elif callback_query.data == "CANCEL_BAYAR":
        await callback_query.message.reply_text("❌ Transaksi dibatalkan.")
        pending_proof.pop(user_id, None)

@app.on_message(filters.photo & filters.private)
async def handle_photo(client, message):
    user_id = message.from_user.id
    if user_id in pending_proof:
        produk = pending_proof[user_id][1]
        await message.reply_text(f"✅ Bukti pembayaran untuk {produk} diterima, tunggu konfirmasi admin.")
        # Kirim ke admin
        username = message.from_user.username or message.from_user.first_name
        await app.send_message(
            ADMIN_ID,
            f"💰 User @{username} telah mengirim bukti transfer untuk {produk}.\nGunakan /ok {user_id} untuk konfirmasi."
        )
        await app.copy_message(ADMIN_ID, message.chat.id, message.id)
        del pending_proof[user_id]

@app.on_message(filters.command("ok") & filters.user(ADMIN_ID))
async def confirm_payment(client, message):
    try:
        user_id = int(message.command[1])
        await app.send_message(user_id, "✅ Pembayaran Anda telah dikonfirmasi oleh admin. Terima kasih!")
        await message.reply_text("✅ Konfirmasi berhasil dikirim ke user.")
    except (IndexError, ValueError):
        await message.reply_text("❗ Format salah! Gunakan: /ok <user_id>")

async def check_timeout():
    while True:
        now = datetime.now(timezone.utc)
        expired_users = [uid for uid, (t, _) in pending_proof.items() if t <= now]
        for uid in expired_users:
            try:
                await app.send_message(uid, "❌ Anda tidak mengirim bukti transfer dalam waktu 10 menit. Transaksi dibatalkan.")
            except:
                pass
            del pending_proof[uid]
        await asyncio.sleep(5)  # cek setiap 5 detik

if __name__ == "__main__":
    async def main():
        await app.start()
        asyncio.create_task(check_timeout())
        print("Bot berjalan...")

    asyncio.run(main())
