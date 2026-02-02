from bot import app
import handlers.start
import handlers.help
import handlers.callbacks

from pyrogram import filters
from buttons.button import main_menu, bayar_menu, promo_menu

print("🤖 Bot test berjalan...")
app.run()
