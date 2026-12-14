import telebot, os, time
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

bot = telebot.TeleBot("9237366848:AAGnp41lHIkGsbsRhODPcYBVVbSMGP0VIlo")

FOLDER = "songs"
files = os.listdir(FOLDER)

@bot.message_handler(commands=['start'])
def start(message):
    markup = InlineKeyboardMarkup()
    for i, f in enumerate(files):
        markup.add(InlineKeyboardButton(f"🎵 {f}", callback_data=str(i)))
    bot.send_message(message.chat.id, "اختار يا وحش", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def play(call):
    f = files[int(call.data)]
    path = f"{FOLDER}/{f}"
    bot.send_message(call.message.chat.id, f"ببعت {f} استنى...")
    try:
        with open(path, "rb") as audio:
            bot.send_audio(call.message.chat.id, audio, caption=f, timeout=120)
    except Exception as e:
        bot.send_message(call.message.chat.id, "النت فصل، جرب تاني")

print("شغال...")
bot.polling(non_stop=True)
