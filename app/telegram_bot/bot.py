from aiogram import Bot, Dispatcher, executor
import logging

API_TOKEN = "7801683886:AAGCnhdpGy2GqfTiKDPYMO21d6ztyQSEM3k" 

logging.basicConfig(level=logging.INFO)

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

from telegram_bot.handlers import start, course

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
