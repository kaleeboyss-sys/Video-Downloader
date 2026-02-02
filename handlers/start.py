from pyrogram import filters
from buttons.button import main_menu, bayar_menu
from bot import app

@app.on_message(filters.command("start"))
async def start(client, message):
    await message.reply_photo(
        photo="images.png",  # Ganti dengan jalur tepat ke foto Anda atau URL gambar
        caption="<b>🔥MEDIA VVIP ROOM PREMIUM🔥\n\n</b>"
                "<b>📌PERMANENT SEKALI BAYAR\n</b>"
                "<b>📌KUALITAS HD\n</b>"
                "<b>📌DURASI PANJANG\n</b>"
                "<b>📌TANPA BIAYA TAMBAHAN\n</b>"
                "<b>📌TANPA LINK && IKLAN\n</b>"
                "<b>📌UPDATE TERUS\n\n</b>"
                "<b>Silakan pilih tombol vip di bawah yang ingin anda order\n\n</b>"
                "<b>💥TESTI PEMBAYARAN💥\nhttps://t.me/TestiMediaVVIP3</b>",
        reply_markup=main_menu()
    )