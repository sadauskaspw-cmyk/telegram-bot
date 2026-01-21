from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "7686620899:AAG7Sgmd3y8oou6nnWhicPqBeslmjISogKI"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Sveikas! Aš tavo pirmasis Telegram botas 🤖")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))

print("Botas paleistas...")
app.run_polling()
