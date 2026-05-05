import os
from aiogram import Bot, Dispatcher
from app.bot import BOT_TOKEN
from aiogram import types
from aiogram.filters import Command
from datetime import datetime
from dotenv import load_dotenv
import asyncio
load_dotenv()

tg_bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer("Salom! Bot ishga tushdi ")

@dp.message()
async def echo(message: types.Message):
    await message.answer(message.text) 

@dp.message(Command("time"))
async def time_handler(message: types.Message):
    now = datetime.now().strftime("%H:%M:%S")
    await message.answer(f"Hozirgi vaqt: {now}")  

async def main():
    print("Bot started ...")
    await dp.start_polling(Bot) 

asyncio.run(main())         