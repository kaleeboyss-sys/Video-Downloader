from pyrogram import filters
from bot import app
from buttons.button import main_menu

@app.on_message(filters.command("menu"))
async def start(client, message):
    await message.delete()
    await message.reply_photo(
        photo="images.png",  # Ganti dengan jalur tepat ke foto Anda atau URL gambar
        caption="<b>🔥MEDIA VVIP SHIFANI🔥\n\n</b>"
                "📌PERMANENT SEKALI BAYAR\n"
                "📌KUALITAS HD\n"
                "📌DURASI PANJANG\n"
                "📌TANPA BIAYA TAMBAHAN\n"
                "📌TANPA LINK && IKLAN\n"
                "📌MEDIA BISA DI SAVE\n"
                "📌UPDATE TERUS\n\n"
                "Silakan pilih tombol vip di bawah yang ingin anda order\n\n"
                "💥TESTI PEMBAYARAN💥\nhttps://t.me/TestiMediaVVIP3",
        reply_markup=main_menu()
    )