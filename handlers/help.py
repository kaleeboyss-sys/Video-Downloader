from pyrogram import filters
from bot import app

@app.on_message(filters.command("help"))
async def help_command(client, message):
    await message.reply_text(
        "<b>BANTUAN :</b>\n\n"
        "<b>SILAHKAN HUBUNGI ADMIN DI BAWAH:</b>\n"
        "https://t.me/shifaniputri24"
    )