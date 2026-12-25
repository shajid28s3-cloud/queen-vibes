
import os
import logging
from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    WebAppInfo,
)
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

BOT_TOKEN = os.environ["BOT_TOKEN"]
ADMIN_ID = 6363140974
WEBAPP_URL = "https://shajid28s3-cloud.github.io/queen-vibes/"

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[
        InlineKeyboardButton(
            "👑 Open Queen Vibes",
            web_app=WebAppInfo(url=WEBAPP_URL)
        )
    ]]

    await update.message.reply_text(
        "👑 Welcome to Queen Vibes!\n\n"
        "WATCH • SHARE • CHAT • CONNECT",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def channel_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"Chat ID: {update.effective_chat.id}"
    )

async def channel_post(update: Update, context: ContextTypes.DEFAULT_TYPE):
    post = update.channel_post

    if post:
        logging.info("STORAGE CHANNEL ID: %s", post.chat.id)
        logging.info("NEW CHANNEL POST: %s", post.message_id)

async def upload(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        await update.message.reply_text("Access denied.")
        return

    await update.message.reply_text(
        "ভিডিও পাঠানোর আগে Storage Channel-এ ভিডিও পোস্ট করো।"
    )

async def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("channelid", channel_id))
    app.add_handler(CommandHandler("upload", upload))
    app.add_handler(MessageHandler(filters.ALL, channel_post))

    await app.initialize()
    await app.start()
    await app.updater.start_polling(
        allowed_updates=["message", "channel_post"]
    )

    import asyncio
    await asyncio.Event().wait()

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
