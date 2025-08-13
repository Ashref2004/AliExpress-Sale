import logging
from aiogram import types
from aiogram.dispatcher import FSMContext
from aiogram.dispatcher.filters.state import State, StatesGroup

from services.aliexpress_api import search_products
from services.affiliate import generate_affiliate_link
from keyboards.default import main_menu, back_to_menu


class ProductSearch(StatesGroup):
    waiting_for_query = State()


async def search_product_start(message: types.Message):
    await message.answer("🔍 اكتب اسم المنتج الذي تريد البحث عنه:", reply_markup=back_to_menu())
    await ProductSearch.waiting_for_query.set()


async def process_search_query(message: types.Message, state: FSMContext):
    try:
        query = message.text
        await message.answer(f"🔎 جاري البحث عن: {query}...")
        
        products = await search_products(query, limit=5)
        
        if not products:
            await message.answer("⚠️ لم يتم العثور على منتجات مطابقة. حاول بكلمات أخرى.", reply_markup=main_menu())
            await state.finish()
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
        
        await message.answer("✅ تم عرض جميع النتائج", reply_markup=main_menu())
        await state.finish()
        
    except Exception as e:
        logging.error(f"Search error: {e}")
        await message.answer("⚠️ حدث خطأ أثناء البحث. يرجى المحاولة لاحقًا.", reply_markup=main_menu())
        await state.finish()


def register_search_handlers(dp):
    dp.register_message_handler(search_product_start, text="🔎 بحث عن منتج", state="*")
    dp.register_message_handler(process_search_query, state=ProductSearch.waiting_for_query)