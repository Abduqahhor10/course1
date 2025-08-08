from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def course_keyboard(course_titles: list[str]) -> ReplyKeyboardMarkup:
    kb = ReplyKeyboardMarkup(resize_keyboard=True)
    for title in course_titles:
        kb.add(KeyboardButton(text=title))
    return kb
