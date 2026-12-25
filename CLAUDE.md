# Xizmat Bot

`aiogram 3` yordamida yaratilgan xizmat ko'rsatish Telegram boti.

## Asosiy fayllar
- `bot.py` — botning barcha buyruq handler'lari, klaviaturalari va callback handler'lari.
- `requirements.txt` — kerakli Python kutubxonalari (`aiogram`, `python-dotenv`).
- `.env.example` — muhit o'zgaruvchilari namunasi (`BOT_TOKEN`, `INSTAGRAM_URL`, `WEBSITE_URL`, `PROMO_CODE`).
- `README.md` — ishga tushirish va GitHub'ga yuklash qo'llanmasi.

## Buyruqlar (18-mavzu)
- `/start` — xush kelibsiz xabari va pastdagi reply menyuni ochish
- `/help` — yordam va buyruqlar ro'yxati
- `/narxlar` — xizmat turlari va narxlar (inline tugmalar bilan)
- `/manzil` — manzil, ish vaqti, aloqa va URL tugmalar
- `/about` — bot va xizmat haqida qisqacha ma'lumot
- `/sorovnoma` — mijozlar so'rovnomasini boshlash
- `/navbat` — navbatga yozilish (20-mavzu uchun zaxira: hozircha `"Tez orada!"`)

## Texnik qoidalar
- Har bir `@dp.callback_query` handler'ida `await callback.answer()` chaqiriladi.
- `.env` fayli Git'ga yuklanmaydi (`.gitignore` da ko'rsatilgan).
- Reply tugma matnini o'zgartirganda uni `KeyboardButton(text=...)` va mos `@dp.message(F.text == ...)` joylarining ikkalasida ham yangilash kerak.

## Tugmalar

### Pastdagi menyu (reply tugmalar — `KeyboardButton`)
1. `💰 Narxlar` — `/narxlar` buyrug'i bilan bir xil: xizmat turlarini inline tugmalarda chiqaradi, bittasi bosilsa o'sha xizmat haqida batafsil ma'lumot va narx ko'rsatadi.
2. `📍 Manzil va aloqa` — `/manzil` buyrug'i bilan bir xil: telefon, ish vaqti, manzil hamda veb-sayt/Instagram havolali URL tugmalarni (`url=`) yuboradi.
3. `📝 So'rovnoma` — `/sorovnoma` buyrug'i bilan bir xil: 2 savoldan iborat inline so'rovnomani boshlaydi.
4. `📅 Navbatga yozilish` — 20-mavzu uchun rejalashtirilgan tugma (`/navbat` bilan bir xil): hozircha `"Tez orada!"` deb javob beradi.
5. `❓ Yordam` — `/help` buyrug'i bilan bir xil: buyruqlar ro'yxatini chiqaradi.

### URL tugmalar (`InlineKeyboardButton` — `url=` bilan)
- `📸 Instagram sahifamiz` — Instagram havolasini ochadi (`INSTAGRAM_URL`).
- `🌐 Veb-saytimiz` — sayt havolasini ochadi (`WEBSITE_URL`).

### Narxlar inline tugmalari (`💰 Narxlar` / `/narxlar`)
- `💬 Konsultatsiya` — maslahat xizmati narxi va tavsifi (`service:consult`)
- `🛠 Standart xizmat` — asosiy xizmat paketi narxi va tavsifi (`service:standard`)
- `⚡ Tezkor xizmat` — shoshilinch xizmat narxi va tavsifi (`service:express`)
- `👑 VIP paket` — to'liq xizmat paketi narxi va tavsifi (`service:vip`)
- Batafsil oynada: `⬅️ Ro'yxatga qaytish` (`service:list`)

### So'rovnoma savollari va javob tugmalari (`📝 So'rovnoma` / `/sorovnoma`)
- **1-savol:** `Xizmatimizni baholang:`
  - `1 ⭐` (`rate:1`)
  - `2 ⭐` (`rate:2`)
  - `3 ⭐` (`rate:3`)
  - `4 ⭐` (`rate:4`)
  - `5 ⭐` (`rate:5`)
- **2-savol:** `Qaysi xizmatimizdan foydalangansiz?`
  - `💬 Konsultatsiya` (`used:Konsultatsiya`)
  - `🛠 Standart xizmat` (`used:Standart xizmat`)
  - `⚡ Tezkor xizmat` (`used:Tezkor xizmat`)
  - `👑 VIP paket` (`used:VIP paket`)
- **Yakun:** Tanlangan javoblar xulosasi, rahmat xabari, chegirma kodi (`XIZMAT15`) va tugmalar:
  - `🔄 Qaytadan` (`survey:restart`) — so'rovnomani 1-savoldan qayta boshlaydi
  - `📸 Instagram sahifamiz` (`url=INSTAGRAM_URL`)
