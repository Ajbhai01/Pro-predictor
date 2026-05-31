from telegram import Update from telegram.ext import Application, CommandHandler, ContextTypes

BOT_TOKEN = "8757337636:AAGONisgSJuLlbHT9hZTlMs4aRXZFOWVUv8"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE): await update.message.reply_text("Trade Bot Active ✅\nUse /trade")

async def trade(update: Update, context: ContextTypes.DEFAULT_TYPE): with open('tradeg.html', 'r', encoding='utf-8', errors='ignore') as f: html_data = f.read() await update.message.reply_text("Trade file loaded successfully ✅")

def main(): app = Application.builder().token(BOT_TOKEN).build() app.add_handler(CommandHandler('start', start)) app.add_handler(CommandHandler('trade', trade)) app.run_polling()

if __name__ == '__main__':
    main()