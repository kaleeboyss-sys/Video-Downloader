from pyrogram import filters
from pyrogram.types import Message
from bot import app
from handlers.callbacks import pending_proof, ADMIN_ID

# Handler bukti transfer (foto)
@app.on_message(filters.photo & filters.private)
async def handle_photo(client, message: Message):
    user_id = message.from_user.id

    if user_id not in pending_proof:
        return  # abaikan jika user tidak sedang dalam proses pembayaran

    # Kirim pesan konfirmasi ke user
    await message.reply_text("✅ Transaksi Anda berhasil, harap tunggu konfirmasi admin.")

    # Kirim notifikasi & foto ke admin
    username = message.from_user.username or message.from_user.first_name
    await app.send_message(
        ADMIN_ID,
        f"💰 User @{username} telah mengirim bukti transfer.\nGunakan /ok {user_id} untuk konfirmasi."
    )
    await app.copy_message(ADMIN_ID, message.chat.id, message.id)

    # Hapus status
    pending_proof.remove(user_id)


# Konfirmasi admin
@app.on_message(filters.command("ok") & filters.user(ADMIN_ID))
async def confirm_payment(client, message: Message):
    try:
        user_id = int(message.command[1])
        await app.send_message(user_id, "✅ Pembayaran Anda telah dikonfirmasi oleh admin. Terima kasih!")
        await message.reply_text("✅ Konfirmasi berhasil dikirim ke user.")
    except (IndexError, ValueError):
        await message.reply_text("❗ Format salah! Gunakan: /ok <user_id>")