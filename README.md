# Bilimli archa — Telegram Mini App

Loyiha 20 ta variantli savoldan iborat. To‘g‘ri javobda archa bezagiga o‘yinchoq qo‘shiladi; noto‘g‘ri javobda qo‘shilmaydi. Yakunda natija ko‘rsatiladi.

## Papka tarkibi
- `bot.py` — Telegram bot (aiogram 3).
- `index.html` — Telegram Mini App va archa animatsiyasi.
- `questions.json` — 20 ta savol, variantlar va izohlar.
- `requirements.txt` — Python kutubxonasi.

## Ishga tushirish
1. Telegram’da `@BotFather` orqali yangi bot yarating va token oling.
2. `index.html` hamda `questions.json` fayllarini HTTPS qo‘llaydigan hostingga joylang. Ikkalasi bir papkada bo‘lishi kerak.
   - Masalan, Render Static Site, GitHub Pages yoki boshqa HTTPS hosting.
   - `WEBAPP_URL` qiymati `index.html` ning to‘liq HTTPS manzili bo‘lsin.
3. Python 3.10+ muhitida:
   ```bash
   pip install -r requirements.txt
   ```
4. Muhit o‘zgaruvchilarini belgilang:
   - `BOT_TOKEN` — BotFather bergan token.
   - `WEBAPP_URL` — joylangan `index.html` manzili.
5. Botni ishga tushiring:
   ```bash
   python bot.py
   ```
6. Telegram’da botga `/start` yuboring va “O‘yinni boshlash” tugmasini bosing.

## Muhim
- Bu arxiv tayyor manba-kod loyihasi; bot hozircha sizning Telegram akkauntingizda ishga tushirilmagan.
- Ishlaydigan ommaviy havola olish uchun bot tokeni va HTTPS hosting kerak.
- Tokenni hech kimga yubormang va ommaviy repozitoriyga joylamang.
- Savollar `questions.json` ichida tahrirlanadi.

## Manbalar
- O‘zbekistonning BMTga a’zoligi va Toshkentdagi vakolatxona: https://gov.uz/oz/mfa/sections/view/14469
- O‘zbekistonning BMT Inson huquqlari kengashiga 2021–2023-yillarga saylanishi: https://www.un.int/uzbekistan/news/uzbekistan-elected-un-human-rights-council-period-2021-2023
- Orolbo‘yi bo‘yicha 2021-yilgi rezolyutsiya: https://president.uz/en/lists/view/4373
- BMT haqida: https://www.un.org/en/about-us
