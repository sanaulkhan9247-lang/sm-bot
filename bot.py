import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "9087708523:AAF-0W3RwA2b7SoLXGIyY11AZDqfv7frdsw"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = "👋 Welcome to SM PANEL SHOP BOT\n\n🛒 Panel kharidne ke liye /buy likho\n💸 Payment ke liye /payment likho\n📞 Help ke liye /help likho\nCare: 9717130342"
    await update.message.reply_text(text)

async def buy(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🛒 SM PANEL SHOP\nPanel price ke liye DM karo: 9717130342")

async def payment(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("💸 Payment ke liye QR bhejo, screenshot bhejo. Care: 9717130342")

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Help: 9717130342 pe message karo")

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("buy", buy))
app.add_handler(CommandHandler("payment", payment))
app.add_handler(CommandHandler("help", help_cmd))
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot is alive")
    def log_message(self, *args):
        pass
def run_web():
    port = int(os.environ.get("PORT", 10000))
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()

threading.Thread(target=run_web, daemon=True).start()
app.run_polling()
