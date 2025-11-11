from pyrogram import filters
from pyrogram.types import CallbackQuery, Message
from bot import app 
import asyncio
from config import ADMIN_ID 
from buttons.button import main_menu, bayar_menu, promo_menu, transfer_menu

# Simpan status user yang sedang kirim bukti
pending_proof = {}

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
        await callback_query.message.reply_photo(photo="images.png", caption="<b>NAMA : JOIN SEMUA\nHARGA : Rp.250.000</b>", reply_markup=bayar_menu())

    if callback_query.data == "PROMO_VVIP":
        await callback_query.message.delete()
        await callback_query.message.reply_photo(photo="images.png", caption="SILAHKAN PILIH PROMO DI BAWAH INI", reply_markup=promo_menu())

    if callback_query.data == "PROMO_SATU":
        await callback_query.message.delete()
        await callback_query.message.reply_photo(photo="images.png", caption="SILAHKAN LANJUTKAN PEMBAYARAN", reply_markup=bayar_menu())

    if callback_query.data == "PROMO_DUA":
        await callback_query.message.delete()
        await callback_query.message.reply_photo(photo="images.png", caption="SILAHKAN LANJUTKAN PEMBAYARAN", reply_markup=bayar_menu())

    if callback_query.data == "PROMO_SEMUA":
        await callback_query.message.delete()
        await callback_query.message.reply_photo(photo="images.png", caption="SILAHKAN LANJUTKAN PEMBAYARAN", reply_markup=bayar_menu())

    if callback_query.data == "BAYAR_MENU":
        await callback_query.message.delete()
        await callback_query.message.reply_photo(photo="images.png", caption="<b>💳 SILAHKAN TRANSFER KE REKENING DI BAWAH INI\n\n💰 085624590834 a/n SHIFANI PUTRI\n\n💸DANA,OVO,GOPAY,LINKAJA💸</b>", reply_markup=transfer_menu()) 

    if callback_query.data == "CANCEL_BAYAR":
        await callback_query.message.delete()

    if callback_query.data == "SUDAH_BAYAR":
        await callback_query.message.delete()
        await callback_query.message.reply_text("📸 Silahkan kirim bukti transfer anda.")
        pending_proof.add(callback_query.from_user.id)  # ✅ pakai add() bukan assignment




 # Buat task timeout
        async def timeout_cancel():
            await asyncio.sleep(5)  # ganti 600 untuk 10 menit
            if user_id in pending_proof:
                del pending_proof[user_id]
                await app.send_message(user_id, "❌ Transaksi dibatalkan karena tidak mengirim bukti transfer dalam waktu yang ditentukan.")

        # Simpan task ke dictionary
        task = asyncio.create_task(timeout_cancel())
        pending_proof[user_id] = task






    if callback_query.data == "CANCEL_BAYAR":
        await callback_query.message.delete()
        await callback_query.message.reply_text("❌ Transaksi dibatalkan.")

    elif callback_query.data == "MENU":
        # Jika pengguna mengklik "MENU UTAMA", kirim pesan awal lagi
        await callback_query.message.delete()
        await callback_query.message.reply_photo(photo="images.png", caption="🔥MEDIA VVIP SHIFANI🔥\n\n📌PERMANENT SEKALI BAYAR\n📌KUALITAS HD\n📌DURASI PANJANG\n📌TANPA BIAYA TAMBAHAN\n📌TANPA LINK && IKLAN\n📌MEDIA BISA DI SAVE\n📌UPDATE TERUS\n\nSilakan pilih tombol vip dibawah yang ingin anda order\n\n💥TESTI PEMBAYARAN💥\nhttps://t.me/TestiMediaVVIP3", reply_markup=main_menu())
    elif callback_query.data == "TUTUP":
        await callback_query.message.delete()
        