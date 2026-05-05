from aiogram import Router, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, CallbackQuery
from aiogram.filters import Command, CommandStart
from datetime import datetime
from aiogram.fsm.context import FSMContext
import asyncio

router = Router()

@router.message(CommandStart())
async def handle_message (message: Message):
    await message.answer("Salom botga hush kelibsiz. ")
    

