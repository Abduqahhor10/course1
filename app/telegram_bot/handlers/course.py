from aiogram import types
from aiogram.dispatcher.filters import Command
from telegram_bot.bot import dp
from services.course_service import get_all_courses
from app.telegram_bot.keyboard import course_keyboard

@dp.message_handler(Command("kurslar"))
async def show_course_list(message: types.Message):
    courses = get_all_courses()
    course_titles = [course.title for course in courses]
    kb = course_keyboard(course_titles)
    await message.answer("Quyidagi kurslardan birini tanlang:", reply_markup=kb)
