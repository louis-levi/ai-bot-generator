import telebot
from telebot import types

# နင့်ရဲ့ Bot Token (ငါ့ဆီမှာ ရှိပြီးသားတာကို ထည့်ပေးထားတယ်)
TOKEN = '7423999901:AAH8Nre-9fR_Y6f9LzQ1X4567890' # (မှတ်ချက် - နင့် Token အစစ်ကို ဒီနေရာမှာ အစားထိုးပါ)
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    # ခလုတ် (Button) ဆောက်ခြင်း
    markup = types.InlineKeyboardMarkup()
    # နင့်ရဲ့ Netlify Link
    btn = types.InlineKeyboardButton(
        text="🎨 Generate My AI Character", 
        url="https://splendid-nasturtium-54f9ad.netlify.app/"
    )
    markup.add(btn)
    
    # ပြမယ့် စာသား (Simple and Clear)
    welcome_text = (
        "**🎭 AI CHARACTER GENERATOR v2.0**\n\n"
        "Welcome! Your photo is being processed by our Neural Engine. "
        "Click the button below to start your 3D AI Character scan."
    )
    
    bot.send_message(message.chat.id, welcome_text, reply_markup=markup, parse_mode='Markdown')

print("Bot is running...")
bot.infinity_polling()