from importlib.resources import open_binary

from telebot import telebot, types

bot = telebot.TeleBot('7972978960:AAEiIpX7Sh2voh9fJPsqbi-nSXqolVx911g')
@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kn1 = types.KeyboardButton('Выбрать певца')
    kn2 = types.KeyboardButton('Список')
    markup.add(kn1, kn2)
    bot.send_message(message.chat.id, text='Послушаем песни?', reply_markup=markup)

@bot.message_handler(content_types=['text'])
def obrabotka(message):
    if message.text == 'Список':
        bot.send_message(message.chat.id, text="1.  Олег Газманов\n2.  Филип Киркоров\n3.  Николай Басков\n4.  Дима Билан\n5.  Вера Брежнева\n6.  Сергей Лазарев\n7.  Полина Гагарина\n8.  Валерия\n9.  Натали\n10. София Ротару\nИнтересный выбор, да?")
    elif message.text =='Выбрать певца':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton('Олег Газманов')
        btn2 = types.KeyboardButton("Филип Киркоров")
        btn3 = types.KeyboardButton("Николай Басков")
        btn4 = types.KeyboardButton("Дима Билан")
        btn5 = types.KeyboardButton("Вера Брежнева")
        btn6 = types.KeyboardButton("Сергей Лазарев")
        btn7 = types.KeyboardButton("Полина Гагарина")
        btn8 = types.KeyboardButton("Валерия")
        btn9 = types.KeyboardButton("Натали")
        btn10 = types.KeyboardButton("София Ротару")
        btn11 = types.KeyboardButton("Вернуться назад")
        markup.add(btn1, btn2, btn3, btn4, btn5, btn6, btn7, btn8, btn9, btn10, btn11)
        bot.send_message(message.chat.id, text='Выберите, пожалуйста.', reply_markup=markup)
    elif message.text =='Олег Газманов':
        gaz = open('media/music/Олег Газманов - А Я Девочек Люблю.mp3', 'rb')
        bot.send_audio(message.chat.id, gaz)
        gaz2 = open('media/music/Олег Газманов - Морячка.mp3', 'rb')
        bot.send_audio(message.chat.id, gaz2)

    elif message.text == 'Филип Киркоров':
        fip = open('media/music/Филипп Киркоров - Единственная.mp3', 'rb')
        bot.send_audio(message.chat.id, fip)
        fip2 = open('media/music/Филипп Киркоров - Просто Подари.mp3', 'rb')
        bot.send_audio(message.chat.id, fip2)

    elif message.text =='Николай Басков':
        bas = open('media/music/Николай Басков - Натуральный Блондин.mp3', 'rb')
        bot.send_audio(message.chat.id, bas)
        bas2 = open('media/music/Николай Басков - Ты Далеко.mp3', 'rb')
        bot.send_audio(message.chat.id, bas2)

    elif message.text =='Дима Билан':
        bi = open('media/music/Дима Билан - Болен Тобой.mp3', 'rb')
        bot.send_audio(message.chat.id, bi)
        bi2 = open('media/music/Dan Balan & Вера Брежнева - Лепестками.mp3', 'rb')
        bot.send_message(message.chat.id, bi2)

    elif message.text =='Сергей Лазарев':
        la = open('media/music/Сергей Лазарев - Идеальный Мир.mp3', 'rb')
        bot.send_audio(message.chat.id, la)
        la2 = open('media/music/Сергей Лазарев - Это всё она.mp3', 'rb')
        bot.send_audio(message.chat.id, la2)

    elif message.text =='Полина Гагарина':
        gag = open('media/music/Полина Гагарина - Смотри.mp3', 'rb')
        bot.send_audio(message.chat.id, gag)
        gag2 = open('media/music/Полина Гагарина - Шагай.mp3', 'rb')
        bot.send_audio(message.chat.id, gag2)

    elif message.text =='Валерия':
        val = open('media/music/Валерия feat. Анна Шульгина - Ты Моя.mp3', 'rb')
        bot.send_audio(message.chat.id, val)
        val2 = open('media/music/Валерия - Капелькою.mp3', 'rb')
        bot.send_audio(message.chat.id, val2)

    elif message.text =="Вера Брежнева":
        ver = open('media/music/Вера Брежнева - Ты мой человек.mp3', 'rb')
        bot.send_audio(message.chat.id, ver)
        ver2 = open('media/music/Вера Брежнева - Близкие люди.mp3', 'rb')
        bot.send_audio(message.chat.id, ver2)

    elif message.text =='София Ротару':
        sof = open('media/music/София Ротару - Первый снег пушистый.mp3', 'rb')
        bot.send_audio(message.chat.id, sof)
        sof2 = open('media/music/София Ротару - Я Назову Планету Именем Твоим.mp3', 'rb')
        bot.send_audio(message.chat.id, sof2)

    elif message.text =='Натали':
        na = open('media/music/Натали - О Боже Какой Мужчина.mp3', 'rb')
        bot.send_audio(message.chat.id, na)
        na2 = open('media/music/MC Doni feat. Натали - Ты Такой.mp3', 'rb')
        bot.send_audio(message.chat.id, na2)
    elif message.text =="Вернуться назад":
        start(message)

    else:
        bot.send_message(message.chat.id, text="Извините, я могу отправлять только музыку")

bot.polling(non_stop=True)