import telebot
from telebot import types
import time

# --- الإعدادات ---
TOKEN = "8640062857:AAGnwKsmgX7n3TvkUglOYrQ9BKJeJaFnWw4"
CHANNEL_ID = "@qrk088"
# ----------------

bot = telebot.TeleBot(TOKEN)

def is_subscribed(user_id):
    try:
        status = bot.get_chat_member(CHANNEL_ID, user_id).status
        return status in ['member', 'administrator', 'creator']
    except:
        return False

# قفل البوت في الخاص مع منشن
@bot.message_handler(commands=['start'])
def start_private(message):
    if message.chat.type == 'private':
        user_id = message.from_user.id
        # المنشن هنا (اسم الشخص باللون الأزرق)
        user_name = f"[{message.from_user.first_name}](tg://user?id={user_id})"
        
        if is_subscribed(user_id):
            bot.send_message(message.chat.id, f"✅ أهلاً بك يا {user_name}!\n\nأنت مشترك بالفعل في القناة. يمكنك الآن إضافة البوت لمجموعتك.", parse_mode="Markdown")
        else:
            markup = types.InlineKeyboardMarkup()
            markup.add(types.InlineKeyboardButton("انضم للقناة لتفعيل البوت 🔓", url=f"https://t.me/qrk088"))
            text = f"⚠️ عذراً يا {user_name}\n\nلا يمكنك استخدام البوت إلا بعد الانضمام لقناتنا الرسمية.\n\nاشترك ثم أرسل /start مجدداً."
            bot.send_message(message.chat.id, text, reply_markup=markup, parse_mode="Markdown")

# حماية المجموعات مع منشن
@bot.message_handler(func=lambda m: True)
def group_protection(message):
    if message.chat.type in ['group', 'supergroup']:
        user_id = message.from_user.id
        user_name = f"[{message.from_user.first_name}](tg://user?id={user_id})"
        
        try:
            member = bot.get_chat_member(message.chat.id, user_id)
            if member.status in ['administrator', 'creator']: return
        except: pass

        if not is_subscribed(user_id):
            try:
                bot.delete_message(message.chat.id, message.message_id)
                markup = types.InlineKeyboardMarkup()
                markup.add(types.InlineKeyboardButton("اضغط هنا للاشتراك ✅", url=f"https://t.me/qrk088"))
                
                # هنا التعديل: parse_mode="Markdown" عشان المنشن يظهر أزرق
                warn = bot.send_message(message.chat.id, f"⚠️ عذراً يا {user_name}\n\nاشترك في القناة لتتمكن من الإرسال هنا.", reply_markup=markup, parse_mode="Markdown")
                
                time.sleep(10)
                bot.delete_message(message.chat.id, warn.message_id)
            except: pass

print("✅ البوت شغال بالمنشن الأزرق!")
bot.polling()
e