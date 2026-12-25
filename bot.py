"""Xizmat ko'rsatish Telegram boti (aiogram 3.x).

Buyruqlar (18-mavzu): /start, /help, /narxlar, /manzil, /about, /sorovnoma, /navbat
Pastdagi menyu: 5 ta reply tugma (KeyboardButton)
URL tugmalar: Instagram va veb-sayt (url= bilan)
So'rovnoma: 2 ta inline savol + oxirida rahmat, chegirma kodi va "Qaytadan" tugmasi
Narxlar: xizmat turlari inline tugmalarda, bittasi bosilsa batafsil ma'lumot
Har bir @dp.callback_query handler'ida callback.answer() chaqiriladi.
"""

import asyncio
import logging
import os

from aiogram import Bot, Dispatcher, F
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import Command, CommandStart
from aiogram.types import (
    CallbackQuery,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    Message,
    ReplyKeyboardMarkup,
)
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN", "")
INSTAGRAM_URL = os.getenv("INSTAGRAM_URL", "https://instagram.com")
WEBSITE_URL = os.getenv("WEBSITE_URL", "https://example.com")
PROMO_CODE = os.getenv("PROMO_CODE", "XIZMAT15")

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

dp = Dispatcher()

# Xizmat turlari haqida ma'lumotlar ("Narxlar" bo'limi uchun)
SERVICES: dict[str, dict[str, str]] = {
    "consult": {
        "button": "💬 Konsultatsiya",
        "title": "Konsultatsiya",
        "price": "50 000 so'm",
        "duration": "30 daqiqa",
        "description": (
            "Mutaxassis bilan yakkama-yakka suhbat, muammoni tahlil qilish va "
            "eng qulay yechim bo'yicha tavsiyalar."
        ),
    },
    "standard": {
        "button": "🛠 Standart xizmat",
        "title": "Standart xizmat",
        "price": "150 000 so'm",
        "duration": "1–2 soat",
        "description": (
            "Asosiy xizmat paketi: diagnostika, bajarish va yakuniy tekshiruv "
            "kiritilgan."
        ),
    },
    "express": {
        "button": "⚡ Tezkor xizmat",
        "title": "Tezkor xizmat",
        "price": "250 000 so'm",
        "duration": "1 soatgacha",
        "description": (
            "Navbatsiz va ustuvor tartibda bajariladigan shoshilinch xizmat turi."
        ),
    },
    "vip": {
        "button": "👑 VIP paket",
        "title": "VIP paket",
        "price": "400 000 so'm",
        "duration": "To'liq qo'llab-quvvatlash",
        "description": (
            "Barcha xizmatlar, shaxsiy menejer va 30 kunlik bepul qo'shimcha "
            "maslahat."
        ),
    },
}

# Foydalanuvchilarning so'rovnoma javoblarini saqlash
survey_answers: dict[int, dict[str, str]] = {}


# ---------------------------------------------------------------------------
# Klaviaturalar
# ---------------------------------------------------------------------------

def main_reply_keyboard() -> ReplyKeyboardMarkup:
    """Pastdagi asosiy menyu (reply tugmalar)."""
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="💰 Narxlar"),
                KeyboardButton(text="📍 Manzil va aloqa"),
            ],
            [
                KeyboardButton(text="📝 So'rovnoma"),
                KeyboardButton(text="📅 Navbatga yozilish"),
            ],
            [
                KeyboardButton(text="❓ Yordam"),
            ],
        ],
        resize_keyboard=True,
        input_field_placeholder="Kerakli bo'limni tanlang...",
    )


def links_inline_keyboard() -> InlineKeyboardMarkup:
    """Sayt va Instagram sahifasini ochadigan URL tugmalar."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="📸 Instagram sahifamiz",
                    url=INSTAGRAM_URL,
                )
            ],
            [
                InlineKeyboardButton(
                    text="🌐 Veb-saytimiz",
                    url=WEBSITE_URL,
                )
            ],
        ]
    )


def services_inline_keyboard() -> InlineKeyboardMarkup:
    """Xizmat turlari inline tugmalari."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=info["button"],
                    callback_data=f"service:{key}",
                )
            ]
            for key, info in SERVICES.items()
        ]
    )


def service_detail_keyboard() -> InlineKeyboardMarkup:
    """Xizmat tafsiloti ostidagi tugmalar."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="⬅️ Ro'yxatga qaytish",
                    callback_data="service:list",
                )
            ],
            [
                InlineKeyboardButton(
                    text="📸 Instagram sahifamiz",
                    url=INSTAGRAM_URL,
                )
            ],
        ]
    )


def survey_q1_keyboard() -> InlineKeyboardMarkup:
    """So'rovnoma 1-savol inline tugmalari (baho)."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text=f"{i} ⭐", callback_data=f"rate:{i}")
                for i in range(1, 6)
            ]
        ]
    )


def survey_q2_keyboard() -> InlineKeyboardMarkup:
    """So'rovnoma 2-savol inline tugmalari (xizmat turi)."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="💬 Konsultatsiya", callback_data="used:Konsultatsiya"
                ),
                InlineKeyboardButton(
                    text="🛠 Standart xizmat", callback_data="used:Standart xizmat"
                ),
            ],
            [
                InlineKeyboardButton(
                    text="⚡ Tezkor xizmat", callback_data="used:Tezkor xizmat"
                ),
                InlineKeyboardButton(
                    text="👑 VIP paket", callback_data="used:VIP paket"
                ),
            ],
        ]
    )


def survey_done_keyboard() -> InlineKeyboardMarkup:
    """So'rovnoma oxiridagi tugmalar ("Qaytadan" + URL)."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🔄 Qaytadan",
                    callback_data="survey:restart",
                )
            ],
            [
                InlineKeyboardButton(
                    text="📸 Instagram sahifamiz",
                    url=INSTAGRAM_URL,
                )
            ],
        ]
    )


# ---------------------------------------------------------------------------
# Yordamchi funksiyalar (buyruq va tugma bir xil javob berishi uchun)
# ---------------------------------------------------------------------------

async def send_prices(message: Message) -> None:
    await message.answer(
        "💰 <b>Xizmatlar va narxlar</b>\n\n"
        "Batafsil ma'lumot olish uchun xizmat turini tanlang:",
        reply_markup=services_inline_keyboard(),
    )


async def send_contact(message: Message) -> None:
    await message.answer(
        "📍 <b>Manzil va aloqa</b>\n\n"
        "• Manzil: Toshkent shahri, Amir Temur ko'chasi, 15\n"
        "• Telefon: +998 90 123 45 67\n"
        "• Ish vaqti: Har kuni 09:00 – 21:00\n\n"
        "Ijtimoiy tarmoqlar va saytimiz:",
        reply_markup=links_inline_keyboard(),
    )


async def send_help(message: Message) -> None:
    await message.answer(
        "❓ <b>Yordam va buyruqlar</b>\n\n"
        "/start — Botni ishga tushirish\n"
        "/narxlar — Xizmat turlari va narxlar\n"
        "/manzil — Manzil, telefon va havolalar\n"
        "/sorovnoma — So'rovnomani boshlash va chegirma olish\n"
        "/navbat — Navbatga yozilish (tez orada)\n"
        "/about — Bot haqida qisqacha\n"
        "/help — Ushbu yordam xabari",
        reply_markup=main_reply_keyboard(),
    )


async def send_booking_placeholder(message: Message) -> None:
    await message.answer(
        "📅 <b>Navbatga yozilish</b>\n\nTez orada!",
        reply_markup=main_reply_keyboard(),
    )


def q1_text() -> str:
    return (
        "📝 <b>So'rovnoma (1/2-savol)</b>\n\n"
        "Xizmatimizni baholang:"
    )


# ---------------------------------------------------------------------------
# 18-mavzu buyruq handler'lari va reply tugmalar
# ---------------------------------------------------------------------------

@dp.message(CommandStart())
async def cmd_start(message: Message) -> None:
    name = message.from_user.first_name if message.from_user else "do'st"
    await message.answer(
        f"Assalomu alaykum, <b>{name}</b>! 👋\n\n"
        "<b>Xizmat Bot</b>ga xush kelibsiz.\n"
        "Pastdagi tugmalardan foydalaning — narxlarni ko'rishingiz, "
        "biz bilan bog'lanishingiz yoki qisqa so'rovnomada qatnashib "
        "chegirma kodi olishingiz mumkin.",
        reply_markup=main_reply_keyboard(),
    )


@dp.message(Command("narxlar"))
@dp.message(F.text == "💰 Narxlar")
async def cmd_narxlar(message: Message) -> None:
    await send_prices(message)


@dp.message(Command("manzil"))
@dp.message(F.text == "📍 Manzil va aloqa")
async def cmd_manzil(message: Message) -> None:
    await send_contact(message)


@dp.message(Command("help"))
@dp.message(F.text == "❓ Yordam")
async def cmd_help(message: Message) -> None:
    await send_help(message)


@dp.message(Command("navbat"))
@dp.message(F.text == "📅 Navbatga yozilish")
async def cmd_navbat(message: Message) -> None:
    await send_booking_placeholder(message)


@dp.message(Command("about"))
async def cmd_about(message: Message) -> None:
    await message.answer(
        "🤖 <b>Bot haqida</b>\n\n"
        "Xizmat Bot — mijozlarga xizmatlar, narxlar haqida ma'lumot beruvchi "
        "va so'rovnoma orqali fikr yig'uvchi Telegram bot.",
        reply_markup=links_inline_keyboard(),
    )


@dp.message(Command("sorovnoma"))
@dp.message(F.text == "📝 So'rovnoma")
async def cmd_sorovnoma(message: Message) -> None:
    if message.from_user:
        survey_answers[message.from_user.id] = {}
    await message.answer(q1_text(), reply_markup=survey_q1_keyboard())


# ---------------------------------------------------------------------------
# Narxlar inline callback handler'lari
# ---------------------------------------------------------------------------

@dp.callback_query(F.data == "service:list")
async def cb_service_list(callback: CallbackQuery) -> None:
    await callback.answer()
    if callback.message:
        await callback.message.edit_text(
            "💰 <b>Xizmatlar va narxlar</b>\n\n"
            "Batafsil ma'lumot olish uchun xizmat turini tanlang:",
            reply_markup=services_inline_keyboard(),
        )


@dp.callback_query(F.data.startswith("service:"))
async def cb_service_detail(callback: CallbackQuery) -> None:
    await callback.answer()
    key = callback.data.split(":", 1)[1] if callback.data else ""
    service = SERVICES.get(key)
    if not service or not callback.message:
        return

    await callback.message.edit_text(
        f"<b>{service['button']}</b>\n\n"
        f"💵 Narxi: <b>{service['price']}</b>\n"
        f"⏱ Davomiyligi: <b>{service['duration']}</b>\n\n"
        f"{service['description']}",
        reply_markup=service_detail_keyboard(),
    )


# ---------------------------------------------------------------------------
# So'rovnoma inline callback handler'lari
# ---------------------------------------------------------------------------

@dp.callback_query(F.data == "survey:restart")
async def cb_survey_restart(callback: CallbackQuery) -> None:
    await callback.answer("So'rovnoma qayta boshlandi!")
    survey_answers[callback.from_user.id] = {}
    if callback.message:
        await callback.message.edit_text(
            q1_text(),
            reply_markup=survey_q1_keyboard(),
        )


@dp.callback_query(F.data.startswith("rate:"))
async def cb_survey_rate(callback: CallbackQuery) -> None:
    await callback.answer("Bahoyingiz qabul qilindi!")
    rating = callback.data.split(":", 1)[1] if callback.data else ""
    survey_answers.setdefault(callback.from_user.id, {})["rating"] = rating

    if callback.message:
        await callback.message.edit_text(
            f"✅ Sizning bahoyingiz: <b>{rating} ⭐</b>\n\n"
            "📝 <b>So'rovnoma (2/2-savol)</b>\n\n"
            "Qaysi xizmatimizdan foydalangansiz?",
            reply_markup=survey_q2_keyboard(),
        )


@dp.callback_query(F.data.startswith("used:"))
async def cb_survey_used(callback: CallbackQuery) -> None:
    await callback.answer("Rahmat! Chegirma kodingiz tayyor 🎉")
    service_used = callback.data.split(":", 1)[1] if callback.data else ""
    user_data = survey_answers.setdefault(callback.from_user.id, {})
    user_data["service"] = service_used
    rating = user_data.get("rating", "Belgilanmagan")

    if callback.message:
        await callback.message.edit_text(
            "🎉 <b>So'rovnomada qatnashganingiz uchun katta rahmat!</b>\n\n"
            f"• Bahoyingiz: <b>{rating} ⭐</b>\n"
            f"• Foydalangan xizmatingiz: <b>{service_used}</b>\n\n"
            "🎁 Siz uchun chegirma kodi:\n"
            f"<code>{PROMO_CODE}</code>\n\n"
            "<i>Keyingi buyurtmangizda 15% chegirmadan foydalaning!</i>",
            reply_markup=survey_done_keyboard(),
        )


@dp.message()
async def fallback_message(message: Message) -> None:
    await message.answer(
        "Kechirasiz, bu xabarni tushunmadim. "
        "Pastdagi tugmalardan birini bosing yoki /help yozing.",
        reply_markup=main_reply_keyboard(),
    )


async def main() -> None:
    if not BOT_TOKEN:
        raise ValueError(
            "BOT_TOKEN topilmadi! .env faylini yarating va BOT_TOKEN qiymatini yozing."
        )

    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    await bot.delete_webhook(drop_pending_updates=True)
    logger.info("Xizmat Bot ishga tushdi...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
