from pyrogram.types import InlineKeyboardButton, InlineKeyboardMarkup

# HALAMAN UTAMA / TAMPILAN AWAL 
def main_menu():
    main_menu = [
        [
            InlineKeyboardButton("KESATU", callback_data="KESATU"),
            InlineKeyboardButton("KEDUA", callback_data="KEDUA")
        ],
        [
            InlineKeyboardButton("KETIGA", callback_data="KETIGA"),
            InlineKeyboardButton("KEEMPAT", callback_data="KEEMPAT")
        ],
        [
            InlineKeyboardButton("KELIMA", callback_data="KELIMA"),
            InlineKeyboardButton("KEENAM", callback_data="KEENAM")
        ],
        [
            InlineKeyboardButton("KETUJUH", callback_data="KETUJUH"),
            InlineKeyboardButton("KEDELAPAN", callback_data="KEDELAPAN")
        ],
        [
            InlineKeyboardButton("KESEMBILAN", callback_data="KESEMBILAN"),
            InlineKeyboardButton("KESEPULUH", callback_data="KESEPULUH")
        ],
        [
            InlineKeyboardButton("JOIN SEMUA", callback_data="join_semua")
        ],
        [
            InlineKeyboardButton("PROMO VVIP", callback_data="PROMO_VVIP")
        ],
        [
            InlineKeyboardButton("❌ Tutup", callback_data="TUTUP")
        ]
    ]
    return InlineKeyboardMarkup(main_menu)

def bayar_menu():
    mbuttons = [
        [
            InlineKeyboardButton("LANJUTKAN PEMBAYARAN", callback_data="BAYAR_MENU"),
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

def transfer_menu():
    transfer = [
        [
            InlineKeyboardButton("✅ SUDAH BAYAR", callback_data="SUDAH_BAYAR")
        ],
        [
            InlineKeyboardButton("❌ CANCEL", callback_data="CANCEL_BAYAR")
        ]
    ]
    return InlineKeyboardMarkup(transfer)
