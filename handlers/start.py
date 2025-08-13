from aiogram import types
from aiogram.dispatcher import FSMContext

from keyboards.default import main_menu
from services.affiliate import generate_affiliate_link


async def cmd_start(message: types.Message, state: FSMContext):
    await state.finish()
    
    welcome_text = """
🛍️ أهلا بك في بوت التخفيضات من علي إكسبريس!
📉 نعرض لك أقوى العروض والمنتجات المخفضة يوميًا.
🔎 ابحث عن منتج، أو اختر الفئة التي تريدها👇
    """
    
    await message.answer(welcome_text, reply_markup=main_menu())


async def cmd_help(message: types.Message):
    help_text = """
🔍 <b>كيفية استخدام البوت:</b>
1. استخدم زر <b>"بحث عن منتج"</b> للبحث عن أي منتج
2. اختر من الفئات لعرض المنتجات الشائعة
3. اضغط على <b>"عروض يومية"</b> لرؤية أفضل العروض
4. يمكنك الاشتراك في الإشعارات اليومية

📢 كل الروابط تحتوي على خصم خاص من خلالنا!
    """
    await message.answer(help_text, parse_mode="HTML")


def register_start_handlers(dp):
    dp.register_message_handler(cmd_start, commands=["start"], state="*")
    dp.register_message_handler(cmd_help, commands=["help"], state="*")