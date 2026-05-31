from telegram import Update
from telegram.ext import ApplicationBuilder,ContextTypes, MessageHandler, filters,CommandHandler
from scraper import get_avg
token = "7863678328:AAFlst8uKb3u5iumiKiFCVtcEdarnp9Ta3Y"
async def handle_query(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.message.text.strip()
    await  update.message.reply_text(f"'در حال جست و جو برای {query}'...")
    avg = get_avg(query)
    if avg:
        await  update.message.reply_text(f"میانگین قیمت {avg:,}تومان")
    else:
        await  update.message.reply_text("نتیجه یافت نشد")

app = ApplicationBuilder().token(token).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_query))
app.run_polling()