import telebot
from telebot import types

bot = telebot.TeleBot('8191947024:AAF74pI_sOgg1JeHZKx0pSh9rAPgTdNBsro')
@bot.message_handler(commands=['start'])
def start(message):
    if message.from_user.id == 1167561164:
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton("Получить")
        markup.add(btn1)
x = []
@bot.message_handler(commands=['start'])
@bot.message_handler(content_types=["text"])
def handle_text(message):
    if message.from_user.id != 1167561164:
        x.append(message.text)
    if message.text == 'Получить' and message.from_user.id == 1167561164:

        bot.send_message(message.chat.id, x)
        x.pop(0)
bot.polling(none_stop=True, interval=0)
