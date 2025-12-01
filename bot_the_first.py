import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from telegram import ReplyKeyboardMarkup
# Включим логирование (опционально, но полезно для отладки)
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
# Обработчик команды /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global current_room
    current_room = 1
    user = update.effective_user
    first_name = user.first_name
    username = user.username if user.username else "без username"
    keybord = [
        ['направо','налево']
    ]
    reply_markup = ReplyKeyboardMarkup(keybord, resize_keyboard=True)
    
    await update.message.reply_text(
        f"Привет, {first_name}! Твой username: @{username}\n\n"
        "Ты в комнате 1. Куда пойдёшь? Нажми кнопку👇",
        reply_markup=reply_markup
    )
current_room = 1
# Обработчик всех текстовых сообщений и кнопок
async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global current_room
    text = update.message.text.strip()
    if text == "направо":
        if current_room == 1:
            current_room = 2
            await update.message.reply_text(f"Ты пошел направо из комнаты {1}")
        elif current_room == 2:
            current_room = 4
            await update.message.reply_text(f"Ты пошел направо из комнаты {2}")
        elif current_room == 3:
            current_room = 5
            await update.message.reply_text(f"Ты пошел направо из комнаты {3}")
        else:
            await update.message.reply_text("Ты уже в конечной комнате. Нет пути направо.")

    elif text == "налево":
        if current_room == 1:
            current_room = 3
            await update.message.reply_text(f"Ты пошел налево из комнаты {1}")
        elif current_room == 2:
            current_room = 5
            await update.message.reply_text(f"Ты пошел налево из комнаты {2}")
        elif current_room == 3:
            current_room = 6
            await update.message.reply_text(f"Ты пошел налево из комнаты {3}")
        else:
            await update.message.reply_text("Ты уже в конечной комнате. Нет пути налево.")

    else:
        # Если не кнопка 
        num_chars = len(text)
        num_words = len(text.split())
        await update.message.reply_text(
            f"!Такой кнопки нет! В Вашем сообщении {num_chars} символов и {num_words} слов."
        )
    )

# Основная функция запуска бота
def main():
    # Вставьте сюда ваш токен от BotFather
    TOKEN = "8405679886:AAGAGjG11I4xnlFtQkyOuhHNbxb5Jy2Uwk0"

    # Создаём приложение
    application = Application.builder().token(TOKEN).build()

    # Регистрируем обработчики
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    # Запускаем бота
    print("Бот запущен...")
    application.run_polling()

if __name__ == '__main__':

    main()

