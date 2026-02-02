from pyrogram.types import InlineKeyboardButton, InlineKeyboardMarkup

# HALAMAN UTAMA / TAMPILAN AWAL 
def main_menu():
    main_menu = [
        [
            InlineKeyboardButton("📦PROMO VVIP", callback_data="PROMO_VVIP"),
            InlineKeyboardButton("📦VVIP BIASA", callback_data="VVIP_BIASA")
        ],
        [
            InlineKeyboardButton("📦JOIN SEMUA", callback_data="join_semua")
        ],
        [
            InlineKeyboardButton("📂VVIP INDOVIRAL", callback_data="KESATU"),
            InlineKeyboardButton("📂VVIP HIJAB", callback_data="KEDUA")
        ],
        [
            InlineKeyboardButton("📂VVIP OMETV", callback_data="KETIGA"),
            InlineKeyboardButton("📂VVIP JAV", callback_data="KEEMPAT")
        ],
        [
            InlineKeyboardButton("📂VVIP SQUIRT", callback_data="KELIMA"),
            InlineKeyboardButton("📂VVIP LIVERECORD", callback_data="KEENAM")
        ],
        [
            InlineKeyboardButton("📂VVIP ONLYFANS", callback_data="KETUJUH"),
            InlineKeyboardButton("📂VVIP C0LMEK", callback_data="KEDELAPAN")
        ],
        [
            InlineKeyboardButton("📂VVIP LUAR", callback_data="KESEMBILAN"),
            InlineKeyboardButton("📂VVIP INTIP", callback_data="KESEPULUH")
        ],
        [
            InlineKeyboardButton("❌ Tutup", callback_data="TUTUP")
        ]
    ]
    return InlineKeyboardMarkup(main_menu)

def bayar_menu():
    mbuttons = [
        [
            InlineKeyboardButton("💸LANJUTKAN PEMBAYARAN", callback_data="BAYAR_MENU"),
        ],
        [
            InlineKeyboardButton("KEMBALI", callback_data="MENU"),
            InlineKeyboardButton("❌ Tutup", callback_data="TUTUP")
        ]
    ]
    return InlineKeyboardMarkup(mbuttons)

def promo_menu():
    promot = [
        [
            InlineKeyboardButton("PROMO 1", callback_data="PROMO_SATU"),
            InlineKeyboardButton("PROMO 2", callback_data="PROMO_DUA")
        ],
        [
            InlineKeyboardButton("PROMO 3", callback_data="PROMO_SEMUA")
        ],
        [
            InlineKeyboardButton("KEMBALI", callback_data="MENU"),
            InlineKeyboardButton("❌ Tutup", callback_data="TUTUP")
        ]
    ]
    return InlineKeyboardMarkup(promot)

def menu_biasa():
    menu_biasa = [
        [
            InlineKeyboardButton("📦PROMO VVIP", callback_data="PROMO_VVIP"),
            InlineKeyboardButton("📦VVIP BIASA", callback_data="VVIP_BIASA")
        ],
        [
            InlineKeyboardButton("📦JOIN SEMUA", callback_data="join_semua")
        ],
        [
            InlineKeyboardButton("📂VVIP INDOVIRAL", callback_data="KESATU"),
            InlineKeyboardButton("📂VVIP HIJAB", callback_data="KEDUA")
        ],
        [
            InlineKeyboardButton("📂VVIP OMETV", callback_data="KETIGA"),
            InlineKeyboardButton("📂VVIP JAV", callback_data="KEEMPAT")
        ],
        [
            InlineKeyboardButton("📂VVIP SQUIRT", callback_data="KELIMA"),
            InlineKeyboardButton("📂VVIP LIVERECORD", callback_data="KEENAM")
        ],
        [
            InlineKeyboardButton("📂VVIP ONLYFANS", callback_data="KETUJUH"),
            InlineKeyboardButton("📂VVIP C0LMEK", callback_data="KEDELAPAN")
        ],
        [
            InlineKeyboardButton("📂VVIP LUAR", callback_data="KESEMBILAN"),
            InlineKeyboardButton("📂VVIP INTIP", callback_data="KESEPULUH")
        ],
        [
            InlineKeyboardButton("❌ Tutup", callback_data="TUTUP")
        ]
    ]
    return InlineKeyboardMarkup(main_menu)
