import os
import logging
from telegram.ext import ApplicationBuilder, CommandHandler

# تنظیمات لاگینگ برای دیدن خطاها
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

async def start(update, context):
    await update.message.reply_text("Hello! ECU Shield Bot is online.")

def main():
    # خواندن توکن از متغیرهای محیطی Render
    token = os.environ.get("BOT_TOKEN")
    if not token:
        print("Error: BOT_TOKEN is not set!")
        return

    # ساخت اپلیکیشن با نسخه سازگار
    app = ApplicationBuilder().token(token).build()

    # ثبت دستورات
    app.add_handler(CommandHandler("start", start))

    # اجرای ربات با Polling
    print("Bot is starting...")
    app.run_polling()

if __name__ == '__main__':
    main()
