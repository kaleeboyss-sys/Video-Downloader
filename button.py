from pyrogram.types import InlineKeyboardButton, InlineKeyboardMarkup

# HALAMAN UTAMA / TAMPILAN AWAL 
def main_menu():
    main_menu = [
        [
            InlineKeyboardButton("VVIP INDOVIRAL", callback_data="VVIP_INDOVIRAL"),
            InlineKeyboardButton("VVIP HIJAB", callback_data="VVIP_HIJAB")
        ],
        [
            InlineKeyboardButton("VVIP OMETV", callback_data="VVIP_OMETV"),
            InlineKeyboardButton("VVIP SQUIRT", callback_data="VVIP_SQUIRT")
        ],
        [
            InlineKeyboardButton("VVIP ONLYFANS", callback_data="VVIP_ONLYFANS"),
            InlineKeyboardButton("VVIP LIVERECORD", callback_data="VVIP_LIVERECORD")
        ],
        [
            InlineKeyboardButton("VVIP COLMEK", callback_data="VVIP_COLMEK"),
            InlineKeyboardButton("VVIP COSPLAY", callback_data="VVIP_COSPLAY")
        ],
        [
            InlineKeyboardButton("VVIP JAV", callback_data="VVIP_JAV"),
            InlineKeyboardButton("VVIP LUAR", callback_data="VVIP_LUAR")
        ],
        [
            InlineKeyboardButton("JOIN SEMUA", callback_data="JOIN_SEMUA")
        ],
        [
            InlineKeyboardButton("❌ Tutup", callback_data="TUTUP")
        ]
    ]
    return InlineKeyboardMarkup(main_menu)