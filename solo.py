import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton

bot = telebot.TeleBot("8615896541:AAGUihRp6gOrTsrtGO6OqG2ooYWrJCriwoA")

def language_keyboard():
    kb = ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(KeyboardButton("🇺🇿 Uzb"), KeyboardButton("🇬🇧 Eng"), KeyboardButton("🇷🇺 Rus"))
    return kb


def menu_keyboard(lang):
    kb = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)

    if lang == "uz":
        kb.add(
            KeyboardButton("📚 Biz bilan tanishish"),
            KeyboardButton("📖 Bizning kurslar"),
            KeyboardButton("📞 Bog'lanish"),
            KeyboardButton("⚙️ Sozlamalar")
        )
        
    elif lang == "en":
        kb.add(
            KeyboardButton("📚 About us"),
            KeyboardButton("📖 Courses"),
            KeyboardButton("📞 Contact"),
            KeyboardButton("⚙️ Settings")
        )

    elif lang == "ru":
        kb.add(
            KeyboardButton("📚 О нас"),
            KeyboardButton("📖 Курсы"),
            KeyboardButton("📞 Связь"),
            KeyboardButton("⚙️ Настройки")
        )

    return kb



user_lang = {}


@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Tilni tanlang / Choose language", reply_markup=language_keyboard())



@bot.message_handler(func=lambda message: True)
def handler(message):
    text = message.text
    chat_id = message.chat.id

    # 🔹 TIL TANLASH
    if text in ["🇺🇿 Uzb", "🇬🇧 Eng", "🇷🇺 Rus"]:
        if "Uzb" in text:
            user_lang[chat_id] = "uz"
            bot.send_message(chat_id, "Til tanlandi 🇺🇿", reply_markup=menu_keyboard("uz"))
        elif "Eng" in text:
            user_lang[chat_id] = "en"
            bot.send_message(chat_id, "Language selected 🇬🇧", reply_markup=menu_keyboard("en"))
        elif "Rus" in text:
            user_lang[chat_id] = "ru"
            bot.send_message(chat_id, "Язык выбран 🇷🇺", reply_markup=menu_keyboard("ru"))
        return
    lang = user_lang.get(chat_id, "uz")

    # 🔹 UZBEK
    if lang == "uz":
        if text == "📚 Biz bilan tanishish":
            bot.send_message(chat_id,
                "Bizning o'quv markazimizda professional o'quvchilar va aniq fanlar o'qitiladi va viloyat bo'ylab filiallarimiz bor")

        elif text == "📖 Bizning kurslar":
            bot.send_message(chat_id,
"""Bizning kurslar:
- SAT
- Tarix
- Fizika
- Kimyo
- Rus tili
- Biologiya
- Ingliz tili
- Koreys tili
- Dasturlash
- Matematika
- Mental arifmetika
- Ona tili-Adabiyot
- Prezident maktabiga tayyorlov""")
        elif text == "📞 Bog'lanish":
            bot.send_message(chat_id,
"""📞 55-202-73-73

Instagram:
https://www.instagram.com/bright_future.asaka

Telegram:
https://t.me/Bright_future_asaka""")
        elif text == "⚙️ Sozlamalar":
            bot.send_message(chat_id, "Tilni tanlang:", reply_markup=language_keyboard())

    elif lang == "en":
        if text == "📚 About us":
            bot.send_message(chat_id,
                "Our learning center has professional teachers and science subjects. We have branches across the region.")

        elif text == "📖 Courses":
            bot.send_message(chat_id,
"""Our courses:
- SAT
- History
- Physics
- Chemistry
- Russian
- Biology
- English
- Korean
- Programming
- Math
- Mental arithmetic
- Native language & Literature
- Presidential school preparation""")

        elif text == "📞 Contact":
            bot.send_message(chat_id,
"""📞 55-202-73-73

Instagram:
https://www.instagram.com/bright_future.asaka

Telegram:
https://t.me/Bright_future_asaka""")

        elif text == "⚙️ Settings":
            bot.send_message(chat_id, "Choose language:", reply_markup=language_keyboard())


    
    elif lang == "ru":
        if text == "📚 О нас":
            bot.send_message(chat_id,
                "В нашем учебном центре работают профессиональные преподаватели и есть филиалы по области.")

        elif text == "📖 Курсы":
            bot.send_message(chat_id,
"""Наши курсы:
- SAT
- История
- Физика
- Химия
- Русский язык
- Биология
- Английский
- Корейский
- Программирование
- Математика
- Ментальная арифметика
- Родной язык и литература
- Подготовка в президентскую школу""")

        elif text == "📞 Связь":
            bot.send_message(chat_id,
"""📞 55-202-73-73

Instagram:
https://www.instagram.com/bright_future.asaka

Telegram:
https://t.me/Bright_future_asaka""")

        elif text == "⚙️ Настройки":
            bot.send_message(chat_id, "Выберите язык:", reply_markup=language_keyboard())



bot.polling()
