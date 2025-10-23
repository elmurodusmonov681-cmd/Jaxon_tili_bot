import telebot
from googletrans import Translator
from gtts import gTTS
import os

# 🔑 Bot tokenini shu yerga yoz!
TOKEN = "7671323648:AAHZD8vM4flnrEspVFc8K6UveZgakXzufKE"

bot = telebot.TeleBot(TOKEN)
translator = Translator()

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, f"👋 Salom {message.from_user.first_name}!\n"
                          "Men tarjima va ovozli botman 🎧\n"
                          "Menga so‘z yoz — men uni tarjima qilib, ovozda aytaman 💬🔊")

@bot.message_handler(func=lambda message: True)
def translate_and_speak(message):
    text = message.text

    # 🔄 Faqat inglizcha -> o‘zbekcha tarjima
    result = translator.translate(text, src='en', dest='uz')
    tarjima = result.text

    # 🔊 Tarjima matnini ovozga aylantirish
    tts = gTTS(tarjima, lang='uz')
    tts.save("audio.mp3")

    # 🗣 Tarjima va ovozni yuborish
    bot.reply_to(message, f"Tarjima: {tarjima}")
    with open("audio.mp3", 'rb') as audio:
        bot.send_voice(message.chat.id, audio)

    os.remove("audio.mp3")

bot.polling(non_stop=True)
