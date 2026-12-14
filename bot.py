from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "9004351281:AAEYoBFGI8lM-cN5OJFZr5hAr5PjndMY6sA"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "👋 WELCOME TO SM PANEL SHOP 🛍️\n\n"
        "💰 Wallet Balance: Rs 0.00\n\n"
        "Tap Shop Now to Start !"
    )
    keyboard = [
        [InlineKeyboardButton("🛒 Shop Now", callback_data="shop")],
        [InlineKeyboardButton("🗝️ My Keys", callback_data="my_keys")],
        [InlineKeyboardButton("💰 Add Balance", callback_data="add_balance"),
         InlineKeyboardButton("👤 Profile", callback_data="profile")],
        [InlineKeyboardButton("🎧 Support", callback_data="support"),
         InlineKeyboardButton("📦 All My Orders", callback_data="orders")],
        [InlineKeyboardButton("💬 Channel", url="https://t.me/vnlxpanel")],
        [InlineKeyboardButton("🔄 Refresh", callback_data="refresh")],
    ]
    await update.message.reply_text(text, reply_markup=InlineKeyboardMarkup(keyboard))

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "shop":
        await query.message.reply_text("🛒 Shop - Keys jaldi aayenge...")
    elif query.data == "my_keys":
        await query.message.reply_text("🗝️ My Keys: Koi keys nahi hai")
    elif query.data == "add_balance":
        await query.message.reply_text("💰 Add Balance - UPI se add karo, Support pe msg karo")
    elif query.data == "profile":
        await query.message.reply_text(f"👤 Profile\nID: {query.from_user.id}\nName: {query.from_user.first_name}\nBalance: Rs 0.00")
    elif query.data == "support":
        await query.message.reply_text("🎧 Support: @vnlxpanel")
    elif query.data == "orders":
        await query.message.reply_text("📦 All My Orders: Koi order nahi hai")
    elif query.data == "refresh":
        await start(update, context)

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    app.run_polling()

if __name__ == "__main__":
    main()
