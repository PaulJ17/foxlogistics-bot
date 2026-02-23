import os
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

TOKEN = os.getenv("TOKEN")

if not TOKEN:
    raise ValueError("TOKEN is not set")

async def edit_post(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.channel_post and update.channel_post.text:
        text = update.channel_post.text

        if "JOIN FOX LOGISTICS TEAM!" in text:
            return

        extra_text = (
            "\n\n📢 JOIN FOX LOGISTICS TEAM!\n"
            "Reliable Miles • Strong Gross • Weekly Loads\n"
            "📩 Contact: @Dalimjonovich\n"
            "https://t.me/foxlogisticsco"
        )

        await context.bot.edit_message_text(
            chat_id=update.channel_post.chat_id,
            message_id=update.channel_post.message_id,
            text=text + extra_text
        )

def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.ALL, edit_post))
    app.run_polling()

if __name__ == "__main__":
    main()
