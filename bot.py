from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from aiogram.utils import executor
import logging

API_TOKEN = "8462224254:AAFWV9qticimKRWfdBSwL-DyJ3MypYo2zVw"

logging.basicConfig(level=logging.INFO)
bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=['start'])
async def start_cmd(message: types.Message):
    kb = InlineKeyboardMarkup()
    kb.add(InlineKeyboardButton('💰 Играть', web_app=WebAppInfo(url='https://richman-webapp.vercel.app')))
    await message.answer('👋 Добро пожаловать в *Daviduk Rich Man!*', reply_markup=kb, parse_mode='Markdown')

if __name__ == '__main__':
    executor.start_polling(dp)
