from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
from datetime import datetime

from config import NOTIFICATION_TIME
from database.db import get_subscribed_users
from services.aliexpress_api import get_daily_deals
from services.affiliate import generate_affiliate_link


async def send_daily_notifications(bot):
    """Send daily deals notifications to subscribed users"""
    try:
        deals = await get_daily_deals(limit=3)
        if not deals:
            return
        
        users = await get_subscribed_users()
        if not users:
            return
        
        for user_id in users:
            try:
                message_text = "🔥 <b>عروض اليوم الخاصة!</b>\n\n"
                
                for deal in deals:
                    affiliate_link = generate_affiliate_link(deal['productUrl'])
                    message_text += f"""
📌 {deal['productTitle']}
💰 السعر: <s>{deal['originalPrice']}</s> → <b>{deal['salePrice']}</b>
🛒 <a href="{affiliate_link}">اضغط هنا للشراء</a>
────────────────────
                    """
                
                await bot.send_message(
                    chat_id=user_id,
                    text=message_text,
                    parse_mode="HTML",
                    disable_web_page_preview=True
                )
                
            except Exception as e:
                print(f"Failed to send notification to {user_id}: {e}")
                continue
                
    except Exception as e:
        print(f"Notification error: {e}")


async def schedule_jobs(dp):
    """Schedule daily notifications"""
    scheduler = AsyncIOScheduler()
    
    hour, minute = map(int, NOTIFICATION_TIME.split(":"))
    scheduler.add_job(
        send_daily_notifications,
        trigger=CronTrigger(hour=hour, minute=minute),
        args=[dp.bot],
        misfire_grace_time=60
    )
    
    scheduler.start()