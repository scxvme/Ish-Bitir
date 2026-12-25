# Xizmat Bot

`aiogram 3` yordamida yaratilgan xizmat ko'rsatish Telegram boti.

## Ishga tushirish

1. Kutubxonalarni o'rnating:
   ```bash
   pip install -r requirements.txt
   ```
2. `.env.example` dan `.env` nusxasini yarating va `BOT_TOKEN` qiymatini kiriting:
   ```bash
   copy .env.example .env
   ```
   (Xohlasangiz `INSTAGRAM_URL`, `WEBSITE_URL` va `PROMO_CODE` qiymatlarini ham o'zingiznikiga almashtiring.)
3. Botni ishga tushiring:
   ```bash
   python xizmat-bot/bot.py
   ```

## Topshirish uchun 3 ta skrinshot
1. `/start` yuborilganda chat pastida reply tugmalar ko'ringan holat.
2. `📝 So'rovnoma` (yoki `/sorovnoma`) bosilganda 1-savol inline tugmalari bilan chiqqan holat.
3. So'rovnoma oxirida rahmat xabari va chegirma kodi (`XIZMAT15`) chiqqan holat.

## GitHub'ga yuklash

```bash
cd xizmat-bot
git init
git add .
git commit -m "Add xizmat-bot with reply menu, URL links, prices, and survey"
git branch -M main
git remote add origin https://github.com/<username>/xizmat-bot.git
git push -u origin main
```
