from pyexpat.errors import messages
from telebot import types

import  telebot

bot = telebot.TeleBot('8474760493:AAH45Veowg5-RSZXU1-fUEnC5m_aISAFT3Q')

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton('Привествие')
    btn2 = types.KeyboardButton('Задать вопрос')
    markup.add(btn1, btn2)
    bot.send_message(message.chat.id, text="Здравствуйте\nЧем можем помочь?", reply_markup=markup)

@bot.message_handler(content_types=['text'])
def text_obrabotka(message):
    if message.text=='Привествие':
        mess = bot.send_message(message.chat.id, text='Привеет')
        bot.delete_message(message.chat.id, message.id)
        bot.delete_message(message.chat.id, mess.id)
    elif message.text == 'Задать вопрос':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton('Кто тебя создал?')
        btn2 = types.KeyboardButton("Что ты можешь делать?")
        btn3 = types.KeyboardButton("Вернуться назад")
        markup.add(btn1, btn2, btn3)
        bot.send_message(message.chat.id, text='Работайте, пожалуйста, при помощи этих кнопок', reply_markup=markup)
    elif message.text =="Кто тебя создал?":
        bot.send_message(message.chat.id, text='Мой создатель\n@gomanovax' )

    elif message.text =="Что ты можешь делать?":
        knop = types.InlineKeyboardMarkup()
        knop.add(types.InlineKeyboardButton("Нажмите чтобы перейти", url="https://chatgpt.com/"))
        bot.send_message(message.chat.id, "Я могу вас перекинуть на сайт с чатом GPT", reply_markup=knop)

    elif message.text =='Вернуться назад':
        start(message)



camelCase
((((((((()))))))))
{{{{{{{{}}}}}}}}
[[[]]]

# @bot.message_handler()
# @bot.message_handler(content_types=['photo'])
# def get_user_photo(message):
#         bot.send_message(message.chat.id, "Ваау, классно")

# @bot.message_handler(commands=['site'])
# def veb_site(message):
#     knopka = types.InlineKeyboardMarkup()
#     knopka.add(types.InlineKeyboardButton("Бат жазгын келсе ото кал", url="https://typerun.top/#eng_speed"))
#     bot.send_message(message.chat.id, "Нажми на меня ", reply_markup=knopka)
#
# @bot.message_handler(commands=['pogoda'])
# def veb_pogoda(message):
#     knop = types.InlineKeyboardMarkup()
#     knop.add(types.InlineKeyboardButton("Узнать погоду", url="https://www.gismeteo.ru/weather-bishkek-5327/"))
#     bot.send_message(message.chat.id, "Нажми на меня", reply_markup=knop)

# @bot.message_handler(commands=['lalafo'])
# def veb_lala(message):
#     kn = types.InlineKeyboardMarkup()
#     k = types.InlineKeyboardButton("Открыть Lalafo", url="https://lalafo.kg/")
#     kn.add(k)
#     bot.send_message(message.chat.id, "Нажми на меня", reply_markup=kn)


# @bot.message_handler()
# def get_user(message):
#     if message.text == 'Салам':
#         bot.send_message(message.chat.id, "Саламатсызбы")
#     elif message.text =='id':
#         bot.send_message(message.chat.id, f"Ваш id : {message.from_user.id}")
#     elif message.text == 'Photo':
#         photo = open('media/img/ph.jpeg', 'rb')
#         bot.send_photo(message.chat.id, photo)
#     elif message.text == 'Video':
#         video = open('media/video/11186803.gif', 'rb')
#         bot.send_video(message.chat.id, video)
#     elif message.text == 'Music':
#         music = open('media/music/Flo Rida - Low (feat T-Pain).mp3', 'rb')
#         bot.send_audio(message.chat.id, music)
#     else:
#         bot.send_message(message.chat.id, "Я вас не понимаю")



bot.polling(non_stop=True)







# @bot.message_handler(content_types=['text'])
# def handle_text(message):
#     text = message.text.lower()
#     if 'привет' in text:
#         bot.send_message(message.chat.id, 'Рад тебя видеть')
#
#     elif 'как дела' in text:
#         bot.send_message(message.chat.id, 'У меня всё отлично, ты как?')
#
#     elif "отлично" in text:
#         bot.send_message(message.chat.id, "Рад что у тебя все хорошо")
#
#     elif "кто ты" in text :
#         bot.send_message(message.chat.id, "Я Telegram-бот, созданный помогать")
#
#     elif "задай вопрос" in text :
#         bot.send_message(message.chat.id, f"Почему груши не летают?")
#
#     elif "почему" in text:
#         bot.send_message(message.chat.id, "Потому что у них нет крыльев")
#
#     elif "сколько времени" in text :
#         bot.send_message(message.chat.id, "Сейчас самое время чтобы улыбнуться!")
#
#
#     else:
#         bot.send_message(message.chat.id, f"Извините, вы написали непонятное слово '{message.text}'")



