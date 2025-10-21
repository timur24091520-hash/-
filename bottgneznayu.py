import telebot
from telebot import types
import requests
import json

# Замените 'YOUR_TELEGRAM_BOT_TOKEN' на токен вашего бота от @BotFather
BOT_TOKEN = 'YOUR_TELEGRAM_BOT_TOKEN'

# Создаем экземпляр бота
bot = telebot.TeleBot(BOT_TOKEN)

# Обработчик команды /start
@bot.message_handler(commands=['start'])
def send_welcome(message):
    # Создаем клавиатуру
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("ℹ️ О боте")
    btn2 = types.KeyboardButton("📞 Контакты")
    btn3 = types.KeyboardButton("🎲 Случайное число")
    markup.add(btn1, btn2, btn3)
    
    welcome_text = """
🤖 Добро пожаловать в тестового бота!

Я умею:
• Отвечать на сообщения
• Показывать информацию
• Генерировать случайные числа

Выберите действие из меню или просто напишите мне что-нибудь!
    """
    
    bot.send_message(message.chat.id, welcome_text, reply_markup=markup)

# Обработчик команды /help
@bot.message_handler(commands=['help'])
def send_help(message):
    help_text = """
📋 Доступные команды:
/start - начать работу
/help - показать эту справку
/cat - получить случайное фото котика
/weather - узнать погоду
    """
    bot.send_message(message.chat.id, help_text)

# Обработчик команды /cat
@bot.message_handler(commands=['cat'])
def send_cat(message):
    try:
        # Получаем случайное фото кота с The Cat API
        response = requests.get('https://api.thecatapi.com/v1/images/search')
        if response.status_code == 200:
            cat_data = response.json()
            cat_url = cat_data[0]['url']
            bot.send_photo(message.chat.id, cat_url, caption="Вот ваш случайный котик! 🐱")
        else:
            bot.send_message(message.chat.id, "Не удалось получить фото котика 😿")
    except:
        bot.send_message(message.chat.id, "Ошибка при получении фото котика")

# Обработчик команды /weather
@bot.message_handler(commands=['weather'])
def ask_city(message):
    msg = bot.send_message(message.chat.id, "В каком городе хотите узнать погоду?")
    bot.register_next_step_handler(msg, get_weather)

def get_weather(message):
    city = message.text
    try:
        # Используем OpenWeatherMap API (нужен API ключ)
        # Для демонстрации просто эмулируем ответ
        weather_info = f"🌤️ Погода в {city}:\nТемпература: +20°C\nВлажность: 65%\nВетер: 3 м/с"
        bot.send_message(message.chat.id, weather_info)
    except:
        bot.send_message(message.chat.id, "Не удалось получить данные о погоде")

# Обработчик текстовых сообщений
@bot.message_handler(content_types=['text'])
def handle_text(message):
    text = message.text.lower()
    
    if text == "ℹ️ о боте":
        bot_info = """
🤖 О боте:
Это демонстрационный телеграм бот
Создан на Python с использованием библиотеки pyTelegramBotAPI
        """
        bot.send_message(message.chat.id, bot_info)
        
    elif text == "📞 контакты":
        contacts = """
📞 Контакты:
Email: example@email.com
Телефон: +7 (999) 999-99-99
        """
        bot.send_message(message.chat.id, contacts)
        
    elif text == "🎲 случайное число":
        import random
        number = random.randint(1, 100)
        bot.send_message(message.chat.id, f"🎲 Ваше случайное число: {number}")
        
    elif "привет" in text:
        bot.send_message(message.chat.id, f"Привет, {message.from_user.first_name}! 👋")
        
    elif "как дела" in text:
        bot.send_message(message.chat.id, "У меня всё отлично! А у вас? 😊")
        
    elif "спасибо" in text:
        bot.send_message(message.chat.id, "Пожалуйста! Рад помочь! 🤗")
        
    else:
        bot.send_message(message.chat.id, "Извините, я не понял ваше сообщение. Попробуйте использовать меню или команды!")

# Обработчик голосовых сообщений
@bot.message_handler(content_types=['voice'])
def handle_voice(message):
    bot.send_message(message.chat.id, "🎤 Я получил ваше голосовое сообщение! Пока я не умею их обрабатывать.")

# Обработчик фото
@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    bot.send_message(message.chat.id, "📸 Классное фото! Спасибо за sharing!")

# Инлайн режим
@bot.inline_handler(lambda query: query.query)
def query_text(inline_query):
    try:
        r1 = types.InlineQueryResultArticle(
            id='1', 
            title="Показать помощь",
            description="Показать список команд",
            input_message_content=types.InputTextMessageContent(
                message_text="📋 Доступные команды:\n/start - начать работу\n/help - показать справку\n/cat - получить фото котика"
            )
        )
        r2 = types.InlineQueryResultArticle(
            id='2',
            title="Случайное число",
            description="Сгенерировать случайное число от 1 до 100",
            input_message_content=types.InputTextMessageContent(
                message_text=f"🎲 Случайное число: {import random; random.randint(1, 100)}"
            )
        )
        bot.answer_inline_query(inline_query.id, [r1, r2])
    except Exception as e:
        print(e)

# Запуск бота
if __name__ == '__main__':
    print("Бот запущен...")
    bot.infinity_polling()
