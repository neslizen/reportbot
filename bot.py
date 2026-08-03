import telebot

# ================= НАСТРОЙКИ =================
# 1. Токен от @BotFather
TOKEN = "8967539918:AAGcjq9KwVE4fwj8qK5tEovOD3gLD3KfOm8"

# 2. Ваш ID (узнать у @userinfobot)
ADMIN_ID ="1635763115"   # СЮДА ВАШ ЦИФРОВОЙ ID

# ================= КОД =================
bot = telebot.TeleBot(TOKEN)

# Словарь для хранения user_id пользователей, чтобы отвечать им
# (работает пока бот запущен, без базы данных)
users = {}

@bot.message_handler(commands=['start'])
def start(message):
    """Приветствие нового пользователя"""
    user_id = message.from_user.id
    users[user_id] = True  # запоминаем пользователя
    bot.send_message(
        message.chat.id,
        "👋 напиши то что хочешь отправить админу\n"
        "если это жалоба пометь хештегом вот так #report"
    )

@bot.message_handler(func=lambda msg: msg.chat.id != ADMIN_ID)
def forward_to_admin(message):
    """Пересылает сообщения от пользователей админу"""
    user_id = message.from_user.id
    username = message.from_user.username or "без_юзернейма"
    text = message.text or "⚠️ Сообщение без текста (возможно фото/стикер)"

    # Сохраняем ID пользователя, чтобы потом ответить
    users[user_id] = True

    # Отправляем админу
    bot.send_message(
        ADMIN_ID,
        f"📩 Новое сообщение от @{username} (ID: {user_id}):\n\n{text}"
    )

    # Подтверждаем пользователю
    bot.reply_to(message, "✅ Ваше сообщение передано админу")

@bot.message_handler(func=lambda msg: msg.chat.id == ADMIN_ID)
def admin_reply(message):
    """
    Админ отвечает пользователю.
    Чтобы ответить — нажмите "Ответить" на сообщении от бота в личке.
    """
    if message.reply_to_message:
        # Парсим ID пользователя из сообщения, на которое отвечаем
        reply_text = message.reply_to_message.text
        try:
            # Ищем ID в формате "ID: 123456789"
            import re
            match = re.search(r"ID:\s*(\d+)", reply_text)
            if match:
                user_id = int(match.group(1))
                bot.send_message(
                    user_id,
                    f"📨 Ответ от админа:\n\n{message.text}"
                )
                bot.reply_to(message, "✅ Ответ отправлен пользователю!")
            else:
                bot.reply_to(message, "❌ Не удалось найти ID пользователя в этом сообщении.")
        except Exception as e:
            bot.reply_to(message, f"❌ Ошибка: {e}")
    else:
        bot.reply_to(
            message,
            "Чтобы ответить пользователю, нажмите 'Ответить' на его сообщении в этом чате."
        )

print("🤖 Бот запущен! Жду сообщений...")
bot.infinity_polling()