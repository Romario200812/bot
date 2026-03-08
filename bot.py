#!/usr/bin/python

import config, telebot
import random

API_TOKEN = config.token
bot = telebot.TeleBot(API_TOKEN)



@bot.message_handler(commands=['help', 'start'])
def send_welcome(message):
    bot.reply_to(message, """\
Привет, я EchoBot.
Я здесь для того, чтобы повторить ваши добрые слова!
""")



@bot.message_handler(commands=['joke'])
def send_joke(message):
    jokes = [
        "почему программисты любят темный режим? Потому что свет притягивает баги.",
        "есть 10 типов людей: те, кто понимает двоичную систему, и те, кто нет.",
        "программист — это человек, который решает проблему, о которой вы не знали, способом, который вы не понимаете."
    ]
    
    joke = random.choice(jokes)
    bot.reply_to(message, joke)


@bot.message_handler(commands=['info'])
def send_info(message):
    bot.reply_to(message, "Я простой бот, который повторяет сообщения и умеет рассказывать шутки!")


# Эхо для остальных сообщений
@bot.message_handler(func=lambda message: True)
def echo_message(message):
    bot.reply_to(message, message.text)


bot.infinity_polling()