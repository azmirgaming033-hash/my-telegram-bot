import os
import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton

TOKEN = os.getenv("BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add(KeyboardButton("👋 পরিচিতি"))
    keyboard.add(KeyboardButton("ℹ️ সাহায্য"))

    bot.send_message(
        message.chat.id,
        "আসসালামু আলাইকুম বন্ধু! ❤️\nআমার বটে স্বাগতম!",
        reply_markup=keyboard
    )

@bot.message_handler(func=lambda m: True)
def reply(message):
    if message.text == "👋 পরিচিতি":
        bot.reply_to(message, "আমি তোমার নিজের Telegram Bot! ❤️")
    elif message.text == "ℹ️ সাহায্য":
        bot.reply_to(message, "আমি তোমাকে সাহায্য করতে প্রস্তুত। 😊")
    else:
        bot.reply_to(message, "তোমার মেসেজ পেয়েছি! ❤️")

print("Bot is running...")
bot.infinity_polling()
