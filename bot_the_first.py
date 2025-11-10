import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Включим логирование (опционально, но полезно для отладки)
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# Обработчик команды /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    first_name = user.first_name
    username = user.username if user.username else "без username"
    await update.message.reply_text(
        f"Привет, {first_name}! Твой username: @{username}"
    )

# Обработчик всех остальных текстовых сообщений
async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    num_chars = len(text)
    num_words = len(text.split())
    await update.message.reply_text(
        f"В Вашем сообщении {num_chars} символов и {num_words} слов."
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