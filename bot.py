import os
import threading
import telebot
from flask import Flask

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("BOT_TOKEN is missing")

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@app.route("/")
def home():
    return "Telegram Bot is running!"

@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        "আসসালামু আলাইকুম বন্ধু! ❤️\n"
        "আমার Telegram Bot-এ স্বাগতম!"
    )

@bot.message_handler(commands=["help"])
def help_command(message):
    bot.reply_to(message, "আমি তোমাকে সাহায্য করতে প্রস্তুত! 😊")

@bot.message_handler(func=lambda m: True)
def reply(message):
    bot.reply_to(message, "তোমার মেসেজ পেয়েছি! ❤️")

def run_bot():
    bot.infinity_polling(skip_pending=True)

if __name__ == "__main__":
    threading.Thread(target=run_bot, daemon=True).start()
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 10000))
    )
