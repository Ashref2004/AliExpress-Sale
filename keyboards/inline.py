from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def subscription_keyboard(is_subscribed):
    """Inline keyboard for subscription options"""
    keyboard = InlineKeyboardMarkup()
    
    if is_subscribed:
        keyboard.add(
            InlineKeyboardButton("❌ إلغاء الاشتراك", callback_data="notif_unsubscribe")
        )
    else:
        keyboard.add(
            InlineKeyboardButton("🔔 اشترك في الإشعارات", callback_data="notif_subscribe")
        )
    
    return keyboard