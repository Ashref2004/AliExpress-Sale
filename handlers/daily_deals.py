from aiogram import types
from aiogram.dispatcher import FSMContext

from services.aliexpress_api import get_daily_deals
from services.affiliate import generate_affiliate_link
from database.db import subscribe_user, unsubscribe_user, is_user_subscribed
from keyboards.default import main_menu, back_to_menu
from keyboards.inline import subscription_keyboard


async def show_daily_deals(message: types.Message):
    await message.answer("🔥 جاري تحميل أفضل العروض اليومية...", reply_markup=back_to_menu())
    
    try:
        deals = await get_daily_deals(limit=5)
        
        if not deals:
            await message.answer("⚠️ لا توجد عروض اليوم. حاول لاحقًا.", reply_markup=main_menu())
            return
        
        for deal in deals:
            affiliate_link = generate_affiliate_link(deal['productUrl'])
            
            caption = f"""
🎯 <b>عرض اليوم!</b>
📌 {deal['productTitle']}
💰 السعر: <s>{deal['originalPrice']}</s> → <b>{deal['salePrice']}</b>
🤑 التخفيض: {deal['discount']}%
⏰ الوقت المتبقي: {deal['timeLeft']}
            """
            
            btn = types.InlineKeyboardMarkup()
            btn.add(types.InlineKeyboardButton("🛒 شراء المنتج", url=affiliate_link))
            
            if deal['imageUrl']:
                await message.answer_photo(
                    photo=deal['imageUrl'],
                    caption=caption,
                    parse_mode="HTML",
                    reply_markup=btn
                )
            else:
                await message.answer(
                    text=caption,
                    parse_mode="HTML",
                    reply_markup=btn
                )
        
        user_id = message.from_user.id
        is_subscribed = await is_user_subscribed(user_id)
        
        subscription_text = "🔔 اشترك في الإشعارات اليومية لتكون أول من يعرف عن العروض!" if not is_subscribed else "✅ أنت مشترك في الإشعارات اليومية."
        
        await message.answer(
            subscription_text,
            reply_markup=subscription_keyboard(is_subscribed)
        )
        
        await message.answer("✅ تم عرض جميع العروض اليومية", reply_markup=main_menu())
        
    except Exception as e:
        await message.answer("⚠️ حدث خطأ أثناء جلب العروض اليومية.", reply_markup=main_menu())


async def handle_subscription(callback: types.CallbackQuery):
    user_id = callback.from_user.id
    action = callback.data.split("_")[1]
    
    if action == "subscribe":
        await subscribe_user(user_id)
        await callback.answer("✅ تم الاشتراك في الإشعارات اليومية!")
    elif action == "unsubscribe":
        await unsubscribe_user(user_id)
        await callback.answer("❌ تم إلغاء الاشتراك من الإشعارات.")
    
    is_subscribed = await is_user_subscribed(user_id)
    await callback.message.edit_reply_markup(subscription_keyboard(is_subscribed))


def register_daily_deals_handlers(dp):
    dp.register_message_handler(show_daily_deals, text="🆕 عروض يومية", state="*")
    dp.register_callback_query_handler(handle_subscription, lambda c: c.data.startswith("notif_"))