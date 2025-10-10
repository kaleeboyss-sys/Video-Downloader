from pyrogram import Client, filters
from button import main_menu, bayar_menu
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
    
@app.on_callback_query()
async def callback_handler(client, callback_query):
        # list kesatu
    if callback_query.data == "KESATU":
        await callback_query.message.delete()
        await callback_query.message.reply_photo(photo="images.png", caption="SILAHKAN LANJUTKAN PEMBAYARAN", reply_markup=bayar_menu())
        # list kedua
    if callback_query.data == "KEDUA":
        await callback_query.message.delete()
        await callback_query.message.reply_photo(photo="images.png", caption="SILAHKAN LANJUTKAN PEMBAYARAN", reply_markup=bayar_menu())
        # list ketiga
    if callback_query.data == "KETIGA":
        await callback_query.message.delete()
        await callback_query.message.reply_photo(photo="images.png", caption="SILAHKAN LANJUTKAN PEMBAYARAN", reply_markup=bayar_menu())

    if callback_query.data == "KEEMPAT":
        await callback_query.message.delete()
        await callback_query.message.reply_photo(photo="images.png", caption="SILAHKAN LANJUTKAN PEMBAYARAN", reply_markup=bayar_menu())

    if callback_query.data == "KELIMA":
        await callback_query.message.delete()
        await callback_query.message.reply_photo(photo="images.png", caption="SILAHKAN LANJUTKAN PEMBAYARAN", reply_markup=bayar_menu())

    if callback_query.data == "KEENAM":
        await callback_query.message.delete()
        await callback_query.message.reply_photo(photo="images.png", caption="SILAHKAN LANJUTKAN PEMBAYARAN", reply_markup=bayar_menu())

    if callback_query.data == "KETUJUH":
        await callback_query.message.delete()
        await callback_query.message.reply_photo(photo="images.png", caption="SILAHKAN LANJUTKAN PEMBAYARAN", reply_markup=bayar_menu())

    if callback_query.data == "KEDELAPAN":
        await callback_query.message.delete()
        await callback_query.message.reply_photo(photo="images.png", caption="SILAHKAN LANJUTKAN PEMBAYARAN", reply_markup=bayar_menu())

    if callback_query.data == "KESEMBILAN":
        await callback_query.message.delete()
        await callback_query.message.reply_photo(photo="images.png", caption="SILAHKAN LANJUTKAN PEMBAYARAN", reply_markup=bayar_menu())

    if callback_query.data == "KESEPULUH":
        await callback_query.message.delete()
        await callback_query.message.reply_photo(photo="images.png", caption="SILAHKAN LANJUTKAN PEMBAYARAN", reply_markup=bayar_menu())

    if callback_query.data == "join_semua":
        await callback_query.message.delete()
        await callback_query.message.reply_photo(photo="images.png", caption="<b>NAMA : JOIN SEMUA\nHARGA : Rp.300.000</b>", reply_markup=bayar_menu())

    elif callback_query.data == "MENU":
        # Jika pengguna mengklik "MENU UTAMA", kirim pesan awal lagi
        await callback_query.message.delete()
        await callback_query.message.reply_photo(photo="images.png", caption="🔥MEDIA VVIP SHIFANI🔥\n\n📌PERMANENT SEKALI BAYAR\n📌KUALITAS HD\n📌DURASI PANJANG\n📌TANPA BIAYA TAMBAHAN\n📌TANPA LINK && IKLAN\n📌MEDIA BISA DI SAVE\n📌UPDATE TERUS\n\nSilakan pilih tombol vip dibawah yang ingin anda order\n\n💥TESTI PEMBAYARAN💥\nhttps://t.me/TestiMediaVVIP3", reply_markup=main_menu())
    elif callback_query.data == "TUTUP":
        await callback_query.message.delete()







# === JALANKAN BOT ===
app.run()
