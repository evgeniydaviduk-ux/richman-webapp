Daviduk Rich Man - Telegram WebApp Tapper
----------------------------------------

Содержимое:
- index.html       — WebApp игра (использует assets/)
- bot.py           — пример Telegram-bot на aiogram для открытия WebApp
- assets/          — медиа: coin.png, bg.jpg, monobank.png, privat.png
- requirements.txt — зависимости (aiogram)

Как использовать:
1) Зарегистрируй бота через @BotFather и получи API_TOKEN.
2) Разверни WebApp (index.html + assets) на любом хостинге (Vercel, Netlify, Replit, GitHub Pages).
   - Например, на Replit создай новый проект, загрузите файлы и запусти статический HTTP сервер.
   - Или на Vercel добавь статический проект и деплой.
3) В bot.py замените API_TOKEN и ссылку https://YOUR_DEPLOYED_WEBAPP_URL на URL вашего WebApp.
4) Запусти bot.py на сервере (или локально) чтобы бот был доступен.

Примечания:
- Кнопка "Вывод денег" демонстрационная — переводы не выполняются.
- Для запуска бота можно использовать любой Python-хостинг (Heroku, Railway, Render, VPS).
