import telebot
from telebot.types import ReactionTypeEmoji
import random
import os

# Замени 'TOKEN' на токен твоего бота
# Этот токен ты получаешь от BotFather, чтобы бот мог работать
bot = telebot.TeleBot("")

@bot.message_handler(commands=['eco'])
def eco_hint(message):
    bot.reply_to(message, "Вот советы, как можно сортировать отходы: ............")


bot.polling()
