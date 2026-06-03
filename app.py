from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import json
import os

BOT_TOKEN = os.getenv('BOT_TOKEN')

async def data_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    raw_data = update.to_dict()
    pretty_json = json.dumps(raw_data, indent=2)
    # Telegram messages are limited to 4096 characters
    if len(pretty_json) > 4000:
        pretty_json = pretty_json[:4000] + "\n... (truncated)"
    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text=f"<pre>{pretty_json}</pre>",
        parse_mode="HTML"
    )

if __name__ == '__main__':
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("data", data_command))
    print("Bot is running...")
    app.run_polling()
