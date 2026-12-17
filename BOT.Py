from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "9028897636:AAER_ztXktF1uKfv7AS8N4p_YpslNQ4X4OI"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "أهلاً بك يا Saif! 👋\nبوتك يعمل بنجاح 🤖"
    )

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))

print("Bot is running...")
app.run_polling()
