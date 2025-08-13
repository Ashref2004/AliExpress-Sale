from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def main_menu():
    """Main menu keyboard"""
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    
    keyboard.add(
        KeyboardButton("🛒 إلكترونيات"),
        KeyboardButton("👕 ملابس")
    )
    keyboard.add(
        KeyboardButton("⌚ ساعات"),
        KeyboardButton("🔎 بحث عن منتج")
    )
    keyboard.add(
        KeyboardButton("🆕 عروض يومية")
    )
    
    return keyboard


def back_to_menu():
    """Back to menu keyboard"""
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add(KeyboardButton("🔙 القائمة الرئيسية"))
    return keyboard