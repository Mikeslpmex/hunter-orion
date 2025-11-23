import os
from dotenv import load_dotenv
load_dotenv()

from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

async def hunter(update: Update, context: ContextTypes.DEFAULT_TYPE):
    consulta = ' '.join(context.args)
    if not consulta:
        await update.message.reply_text("❌ Debes escribir una consulta. Ejemplo:>")
        return
    await update.message.reply_text(f"🧠 Procesando consulta: {consulta}")

def run_bot():
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler("hunter", hunter))
    app.run_polling()
