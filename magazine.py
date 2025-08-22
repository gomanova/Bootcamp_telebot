from telebot import TeleBot, types
import telebot
#
#
# bot = TeleBot('8474760493:AAH45Veowg5-RSZXU1-fUEnC5m_aISAFT3Q')
#
# productu = {
#     "Milk": 70,
#     "Bread": 25,
#     "Potato": 50,
#     "Sugar": 30,
# }
# karzina = {}
#
#
# def menu(chat_id):
#     m = types.ReplyKeyboardMarkup(resize_keyboard=True)
#     m.add(types.KeyboardButton("Оформить заказ"), types.KeyboardButton("Выйти"))
#     bot.send_message(chat_id, "Выберите действие:", reply_markup=m)
#
# @bot.message_handler(commands=['start'])
# def start(message):
#     bot.send_message(
#         message.chat.id,
#         "Добро пожаловать в наш магазин!\n\nСписок товаров:\n" +
#         "\n".join([f"{i} - {j} сом" for i, j in productu.items()])
#     )
#     menu(message.chat.id)
#
# @bot.message_handler(func=lambda m: m.text == "Оформить заказ")
# def zakaz(message):
#     karzina.se[message.chat.id] = []
#     m = types.ReplyKeyboardMarkup(resize_keyboard=True)
#     for i in productu.keys():
#         m.add(types.KeyboardButton(i))
#     m.add(types.KeyboardButton("Завершить заказ"))
#     bot.send_message(message.chat.id, "Что хотите купить? Выбирайте :", reply_markup=m)
#
# @bot.message_handler(func=lambda m: m.text in productu.keys())
# def koshuu(message):
#     karzina.setdefault(message.chat.id).append(message.text)
#     bot.send_message(message.chat.id, f"{message.text} добавлено в корзину")
#
# @bot.message_handler(func=lambda m: m.text == "Завершить заказ")
# def konez(message):
#     items = karzina.get(message.chat.id, [])
#     if not items:
#         bot.send_message(message.chat.id, "корзина пуста")
#         menu(message.chat.id)
#         return
#
#     obs = sum(productu[item] for item in items)
#     dengi = "\n".join([f"- {item} ({productu[item]} сом)" for item in items])
#
#     bot.send_message(
#         message.chat.id,
#         f"заказ оформлен!\n\n{dengi}\n\nИтого: {obs} сом\nСпасибо за покупку")
#     menu(message.chat.id)
#
# @bot.message_handler(func=lambda m: m.text == "Выйти")
# def chuguu(message):
#     bot.send_message(message.chat.id, "Вы вышли. До свидания")
#     menu(message.chat.id)
#
# bot.polling(non_stop=True)


# +
bot = telebot.TeleBot('8474760493:AAH45Veowg5-RSZXU1-fUEnC5m_aISAFT3Q')

productu ={
    "Milk":70,
    "Bread": 25,
    "Poteyto": 50,
    "Sugar": 30,
}
karzina = {}


@bot.message_handler(commands=['start'])
def start(message):
    m = types.ReplyKeyboardMarkup(resize_keyboard=True)
    m.add(types.KeyboardButton("Оформить заказ"), types.KeyboardButton("Выйти"))
    bot.send_message(message.chat.id, "Добро пожаловать в наш магазин!\n\nСписок товаров:\n" + "\n".join([f"{i} - {j} сом" for i, j in productu.items()]), reply_markup=m)


@bot.message_handler(func=lambda m: m.text == "Оформить заказ")
def zakaz(message):
    karzina[message.chat.id] = []
    m = types.ReplyKeyboardMarkup(resize_keyboard=True)
    for i in productu.keys():
        m.add(types.KeyboardButton(i))
    m.add(types.KeyboardButton("Завершить заказ"))
    bot.send_message(message.chat.id, "Что хотите купить? Выбирайте :", reply_markup=m)


@bot.message_handler(func=lambda m: m.text in productu.keys())
def koshuu(message):
    karzina[message.chat.id].append(message.text)
    bot.send_message(message.chat.id, f"{message.text} добавлено в корзину ")


@bot.message_handler(func=lambda m: m.text == "Завершить заказ")
def konez(message):
    items = karzina.get(message.chat.id, [])
    if not items:
        bot.send_message(message.chat.id, "корзина пуста ")
        return

    obs = sum(productu[item] for item in items)
    dengi = "\n".join([f"- {item} ({productu[item]} сом)" for item in items])

    bot.send_message(message.chat.id,f"заказ оформлен!\n\n{dengi}\n\nИтого: {obs} сом\nСпасибо за покупку ")


@bot.message_handler(func=lambda m: m.text == "Выйти")
def chuguu(message):
    bot.send_message(message.chat.id, "Вы вышли. До свидания ")


bot.polling(non_stop=True)
# +
#
# from telebot import TeleBot, types
#
# bot = TeleBot('8474760493:AAH45Veowg5-RSZXU1-fUEnC5m_aISAFT3Q')
#
# productu = {
#     "Milk": 70,
#     "Bread": 25,
#     "Poteyto": 50,
#     "Sugar": 30,
# }
# karzina = {}
#
# @bot.message_handler(commands=['start'])
# def start(message):
#     m = types.ReplyKeyboardMarkup(resize_keyboard=True)
#     m.add(types.KeyboardButton("Оформить заказ"), types.KeyboardButton("Выйти"))
#     bot.send_message(
#         message.chat.id,
#         "Добро пожаловать в наш магазин!\n\nСписок товаров:\n" +
#         "\n".join([f"{i} - {j} сом" for i, j in productu.items()]),
#         reply_markup=m
#     )
#
# @bot.message_handler(func=lambda m: m.text == "Оформить заказ")
# def zakaz(message):
#     karzina[message.chat.id] = []
#     m = types.ReplyKeyboardMarkup(resize_keyboard=True)
#     for i in productu.keys():
#         m.add(types.KeyboardButton(i))
#     m.add(types.KeyboardButton("Завершить заказ"))
#     bot.send_message(message.chat.id, "Что хотите купить? Выбирайте :", reply_markup=m)
#
# @bot.message_handler(func=lambda m: m.text in productu.keys())
# def koshuu(message):
#     karzina[message.chat.id].append(message.text)
#     bot.send_message(message.chat.id, f"{message.text} добавлено в корзину")
#
# @bot.message_handler(func=lambda m: m.text == "Завершить заказ")
# def konez(message):
#     items = karzina.get(message.chat.id, [])
#     if not items:
#         bot.send_message(message.chat.id, "корзина пуста")
#         return
#
#     obs = sum(productu[item] for item in items)
#     dengi = "\n".join([f"- {item} ({productu[item]} сом)" for item in items])
#
#     bot.send_message(
#         message.chat.id,
#         f"заказ оформлен!\n\n{dengi}\n\nИтого: {obs} сом\nСпасибо за покупку"
#     )
#
# @bot.message_handler(func=lambda m: m.text == "Выйти")
# def chuguu(message):
#     bot.send_message(message.chat.id, "Вы вышли. До свидания")
#
# bot.polling(non_stop=True)
