import telebot
from telebot import types

bot = telebot.TeleBot("8316073566:AAHXzouJIl77bkoHqTLNkszMqZ6odX0PmBs")

movies = {
    "Inception": "🎥 Inception (2010)\nФильм Кристофера Нолана про сны во сне.\n▶️ Трейлер: https://www.youtube.com/watch?v=YoHD9XEInc0",
    "Interstellar": "🎥 Interstellar (2014)\nЭпический фильм о космосе и любви.\n▶️ Трейлер: https://www.youtube.com/watch?v=zSWdZVtXT7E"
}

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    for m in movies.keys():
        markup.add(m)
    bot.send_message(message.chat.id, "🎬 Привет! Я Cinemax Bot. Выбери фильм:", reply_markup=markp)
g
@bot.message_handler(func=lambda message: message.text in movies.keys())
def movie_info(message):
    bot.send_message(message.chat.id, movies[message.text])

@bot.message_handler(func=lambda message: True)
def echo(message):
    bot.send_message(message.chat.id, "Выбери фильм из списка ☝️")

# Запуск
print("bot zapushen..")
bot.polling(non_stop=True)


"""
origin - eto imia tvoego udalenngo repo(po umalcheniu tak i nazyvaetsa)
fetch - prosto skachivaet vse izmenenia, no ne slivaet ih s tvoei vetkoi
"""

"""
merge - slivanie


"""