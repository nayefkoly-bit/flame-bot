import telebot
import os
from flask import Flask
from threading import Thread

# আপনার বোট টোকেন এখানে দিন
API_TOKEN = '8591450203:AAHJ4HvKaYsFwxvErFZt9BFuQPcoMivYscc'
ADMIN_ID = 6862509644 # আপনার বিন্যান্স আইডি বা টেলিগ্রাম আইডি দিন

bot = telebot.TeleBot(API_TOKEN)
app = Flask('')

# ডাটাবেস (সাময়িকভাবে মেমোরিতে থাকবে)
keys_stock = {"1": [], "7": [], "30": []}

@bot.message_handler(commands=['start'])
def start(message):
    markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(telebot.types.KeyboardButton("🔥 GENERATE LOGIN"))
    bot.send_message(message.chat.id, "🅵🅻🅰🅼🅴 🅿🅰🅽🅴🅻 🅱🅾🆃\n\nনিচের বাটনে ক্লিক করে আইডি পাসওয়ার্ড নিন।", reply_markup=markup)

@bot.message_handler(commands=['add'])
def add_key(message):
    if message.from_user.id == ADMIN_ID:
        try:
            # ফরম্যাট: /add [দিন] [ইউজার] [পাস] [ডিভাইস]
            p = message.text.split()
            day, user, pw, dev = p[1], p[2], p[3], p[4]
            data = f"👤 𝕌𝕊𝔼ℝ: {user}\n🔑 ℙ𝔸𝕊𝕊: {pw}\n📱 𝔻𝔼𝕍𝕀ℂ𝔼: {dev}"
            keys_stock[day].append(data)
            bot.reply_to(message, f"✅ {day} দিনের স্টক আপডেট হয়েছে!")
        except:
            bot.reply_to(message, "❌ লিখুন: /add 1 user pass 1")

@bot.message_handler(func=lambda m: m.text == "🔥 GENERATE LOGIN")
def ask(message):
    mk = telebot.types.InlineKeyboardMarkup()
    mk.add(telebot.types.InlineKeyboardButton("𝟙 𝔻𝔸𝕐", callback_data="g_1"))
    mk.add(telebot.types.InlineKeyboardButton("𝟟 𝔻𝔸𝕐𝕊", callback_data="g_7"))
    mk.add(telebot.types.InlineKeyboardButton("𝟛𝟘 𝔻𝔸𝕐𝕊", callback_data="g_30"))
    bot.send_message(message.chat.id, "📅 কত দিনের ভ্যালিডিটি লাগবে?", reply_markup=mk)

@bot.callback_query_handler(func=lambda call: True)
def send_key(call):
    day = call.data.split('_')[1]
    if keys_stock[day]:
        key = keys_stock[day].pop(0)
        bot.send_message(call.message.chat.id, f"✅ ꜰʟᴀᴍᴇ ᴘᴀɴᴇʟ ʟᴏɢɪɴ\n\n{key}\n⏳ 𝕍𝕒𝕝𝕚𝕕𝕚𝕥𝕪: {day} Days")
    else:
        bot.send_message(call.message.chat.id, "⚠️ স্টক খালি! অ্যাডমিন @deadlynayef এর সাথে যোগাযোগ করুন।")

# সার্ভার সচল রাখার জন্য
@app.route('/')
def home(): return "Bot is Running!"
def run(): app.run(host='0.0.0.0', port=8080)
Thread(target=run).start()

bot.infinity_polling()
