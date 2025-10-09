from pyrogram import Client, filters
from button import main_menu
import handlers
from config import API_ID, API_HASH, BOT_TOKEN

app = Client(
    "mybot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)

@app.on_message(filters.command("start"))
async def start(client, message):
    await message.reply_text("🔥MEDIA VVIP SHIFANI🔥\n\n📌PERMANENT SEKALI BAYAR\n📌KUALITAS HD\n📌DURASI PANJANG\n📌TANPA BIAYA TAMBAHAN\n📌TANPA LINK && IKLAN\n📌MEDIA BISA DI SAVE\n📌UPDATE TERUS\n\nSilakan pilih tombol vip dibawah yang ingin anda order\n\n💥TESTI PEMBAYARAN💥\nhttps://t.me/TestiMediaVVIP3", reply_markup=main_menu())

app.run()    