import telebot
from telebot import types
import requests

# तेरी जानकारी
UOTP_KEY = "osiLfiPaNRyLmAHjep7ejqGK6WgbX1p2"
BOT_TOKEN = "8825215240:AAG9jQZDQMKebudNTb2SRzx84UVXOpW8NMY"
bot = telebot.TeleBot(BOT_TOKEN, parse_mode='HTML')

# वर्किंग लॉजिक: वही URL जो अभी काम कर रहा है
def fetch_number(server):
    url = f"https://uotp.store/api/stubs/handler_api.php?api_key={UOTP_KEY}&action=getNumber&service=indwin&country=22&server={server}&operator=3"
    try:
        response = requests.get(url, timeout=10)
        return response.text
    except Exception as e:
        return "ERROR"

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("📱 Indwin नंबर लें")
    bot.send_message(message.chat.id, "स्वागत है! बटन दबाओ:", reply_markup=markup)

@bot.message_handler(func=lambda m: m.text == "📱 Indwin नंबर लें")
def show_servers(message):
    markup = types.InlineKeyboardMarkup()
    # जो सर्वर तूने बताए थे
    for s in ["3", "4", "5", "2", "7"]:
        markup.add(types.InlineKeyboardButton(f"SERVER {s}", callback_data=f"buy_{s}"))
    bot.send_message(message.chat.id, "🔹 सर्वर चुनो:", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data.startswith("buy_"))
def buy_callback(call):
    server = call.data.split("_")[1]
    bot.answer_callback_query(call.id, f"सर्वर {server} से नंबर ले रहे हैं...")
    
    res = fetch_number(server)
    
    if "ACCESS_NUMBER" in res:
        parts = res.split(":")
        number = parts[2]
        bot.send_message(call.message.chat.id, f"✅ <b>नंबर मिल गया:</b> <code>{number}</code>")
    else:
        bot.send_message(call.message.chat.id, f"❌ सर्वर {server} पर अभी नंबर नहीं है। (रिस्पॉन्स: {res})")

bot.infinity_polling()