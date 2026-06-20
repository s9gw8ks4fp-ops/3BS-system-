import telebot
import os

API_TOKEN = '8873459435:AAEVYECuIicj5-FYSj1jflwXhkURQDrsO3Q'
bot = telebot.TeleBot(API_TOKEN, threaded=True, num_threads=4)

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    text = (
        "أهلاً بك في نظام 3bs .🤖\n\n"
        "اضغط على زر القائمة (Menu) لرؤية الأوامر المتاحة، أو استخدم الأوامر التالية مباشرة:\n"
        "🔹 /live - أوقات البثوث المباشرة ورابط كيك\n"
        "🔹 /social - حسابات التواصل الاجتماعي الرسمية\n"
        "🔹 /support - التواصل مع الدعم الفني\n\n"
        "شكراً لتواجدك معنا ."
    )
    bot.reply_to(message, text)

@bot.message_handler(commands=['live'])
def send_live_info(message):
    text = (
        "احنا حاليًا معكم في ثابثون ستين_عالسكرين . 🎬\n\n"
        "🔗 **تابع البث المباشر على كيك من هنا:**\n"
        "https://kick.com/absi"
    )
    bot.reply_to(message, text, disable_web_page_preview=False)

@bot.message_handler(commands=['social'])
def send_social_links(message):
    text = (
        "📱 **حسابات التواصل الاجتماعي الرسمية لـ عبسي:**\n\n"
        "🟢 [منصة كيك - Kick](https://kick.com/absi)\n"
        "📸 [حساب الإنستغرام](https://www.instagram.com/hanialqablan)\n"
        "🔴 [قناة اليوتيوب](https://youtube.com/@3ABSI2)\n"
        "⚫ [حساب التيك توك](https://tiktok.com/@3absi1999)\n"
        "🔵 [سيرفر الديسكورد](https://discord.gg/ABSI)\n"
        "🔵 [صفحة الفيسبوك](https://facebook.com/3ABSI2)\n"
        "🐦 [حساب منصة X](https://x.com/absi_151)\n\n"
        "تابعنا لتصلك آخر التحديثات وبداية البثوث!"
    )
    bot.reply_to(message, text, parse_mode='Markdown', disable_web_page_preview=True)

@bot.message_handler(commands=['support'])
def send_support_info(message):
    text = (
        "🛠️ **الدعم الفني والتواصل:**\n\n"
        "إذا واجهتك أي مشكلة أو للاستفسارات، يمكنك التواصل مباشرة مع مطور النظام عبر الحساب التالي:\n"
        "👤 @Zaid_Qattan"
    )
    bot.reply_to(message, text)

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, f"نظام 3bs استلم رسالتك: {message.text}")

if __name__ == "__main__":
    print("البوت السحابي السريع يعمل الآن...")
    bot.skip_pending = True
    bot.infinity_polling(timeout=10, long_polling_timeout=5)

