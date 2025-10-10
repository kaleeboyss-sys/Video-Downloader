from pyrogram import Client, filters
from button import main_menu, bayar_menu

@Client.on_callback_query()
async def callback_handler(client, callback_query):
    data = callback_query.data

    if data == "main_menu" :
            await callback_query.message.edit.text("SILAHKAN LANJUTKAN PEMBAYARAN :", reply_markup=main_menu())

    elif data == "bayar_menu":
            await callback_query.message.edit.text("SILAHKAN PILIH YANG INGIN ANDA ORDER", reply_markup=main_menu())
    elif data == "close":
            await callback_query.message.delete()
