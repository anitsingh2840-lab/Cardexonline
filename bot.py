from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "8786636246:AAHkQ4yDkwYFPB3OWE6ENPQ5b96QerE97Uo"

# /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("✅ Verify Identity", callback_data="verify")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    message = (
        "👋 Welcome!\n\n"
        "🔐 IDENTITY CHECK NEEDED\n\n"
        "Before you explore our store, we need a quick verification.\n\n"
        "🛡 Here's why:\n"
        "• Safeguard your orders\n"
        "• Enable key delivery\n"
        "• Keep your account protected\n\n"
        "👇 Tap the button below to get started:"
    )

    await update.message.reply_text(message, reply_markup=reply_markup)

# Button click handler
async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "verify":
        await query.edit_message_text("✅ You are successfully verified!\n\nWelcome to the store 🎉")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))

app.run_polling()	