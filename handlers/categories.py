from aiogram import types
from aiogram.dispatcher import FSMContext

from services.aliexpress_api import get_category_products
from services.affiliate import generate_affiliate_link
from keyboards.default import main_menu, back_to_menu


async def show_category(message: types.Message, category: str):
    category_map = {
        "🛒 إلكترونيات": "Electronics",
        "👕 ملابس": "Clothing",
        "⌚ ساعات": "Watches"
    }
    
    category_name = category_map.get(category)
    if not category_name:
        return
    
    await message.answer(f"📦 جاري تحميل منتجات {category}...", reply_markup=back_to_menu())
    
    try:
        products = await get_category_products(category_name, limit=5)
        
        if not products:
            await message.answer(f"⚠️ لم يتم العثور على منتجات في فئة {category}.", reply_markup=main_menu())
            return
        
        for product in products:
            affiliate_link = generate_affiliate_link(product['productUrl'])
            
            caption = f"""
📌 <b>{product['productTitle']}</b>
💰 السعر: <s>{product['originalPrice']}</s> → <b>{product['salePrice']}</b>
🤑 التخفيض: {product['discount']}%
⭐ التقييم: {product['evaluateScore']}/5
            """
            
            btn = types.InlineKeyboardMarkup()
            btn.add(types.InlineKeyboardButton("🛒 شراء المنتج", url=affiliate_link))
            
            if product['imageUrl']:
                await message.answer_photo(
                    photo=product['imageUrl'],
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
        
        await message.answer(f"✅ تم عرض جميع منتجات {category}", reply_markup=main_menu())
        
    except Exception as e:
        await message.answer(f"⚠️ حدث خطأ أثناء جلب منتجات {category}.", reply_markup=main_menu())


def register_categories_handlers(dp):
    dp.register_message_handler(lambda m: show_category(m, "🛒 إلكترونيات"), text="🛒 إلكترونيات", state="*")
    dp.register_message_handler(lambda m: show_category(m, "👕 ملابس"), text="👕 ملابس", state="*")
    dp.register_message_handler(lambda m: show_category(m, "⌚ ساعات"), text="⌚ ساعات", state="*")