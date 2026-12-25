
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import Application, CommandHandler, ContextTypes

BOT_TOKEN = os.environ["BOT_TOKEN"]
WEBAPP_URL = "https://shajid28s3-cloud.github.io/queen-vibes/"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton(
            "👑 Open Queen Vibes",
            web_app=WebAppInfo(url=WEBAPP_URL)
        )]
    ]

    await update.message.reply_text(
        "👑 Welcome to Queen Vibes!\n\n"
        "WATCH • SHARE • CHAT • CONNECT\n\n"
        "তোমার Queen Vibes-এ স্বাগতম!",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def channel_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    await update.message.reply_text(
        f"Queen Vibes Channel ID: {chat_id}"
    )

def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("channelid", channel_id))

    port = int(os.environ.get("PORT", "10000"))
    render_url = os.environ["RENDER_EXTERNAL_URL"]

    app.run_webhook(
        listen="0.0.0.0",
        port=port,
        url_path="bot",
        webhook_url=f"{render_url}/bot"
    )

if __name__ == "__main__":
    main()
