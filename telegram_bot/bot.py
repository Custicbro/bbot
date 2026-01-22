# -*- coding: utf-8 -*-
"""
Telegram Bot - PPMO Bot Clone
Основной файл бота
"""

import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    filters
)

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик команды /start"""
    user = update.effective_user
    
    # Создаем клавиатуру с кнопками
    keyboard = [
        [InlineKeyboardButton("📋 Главное меню", callback_data='main_menu')],
        [InlineKeyboardButton("ℹ️ Информация", callback_data='info')],
        [InlineKeyboardButton("🔗 Ссылки", callback_data='links')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    welcome_text = f"""
👋 Привет, {user.first_name}!

Добро пожаловать в PPMO Bot!

Выберите действие из меню ниже.
    """
    
    await update.message.reply_text(
        welcome_text,
        reply_markup=reply_markup
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик команды /help"""
    help_text = """
📖 Справка по боту:

/start - Начать работу с ботом
/help - Показать эту справку
/info - Информация о боте
/links - Полезные ссылки

Используйте кнопки меню для навигации.
    """
    await update.message.reply_text(help_text)


async def info_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик команды /info"""
    info_text = """
ℹ️ Информация о боте:

PPMO Bot - многофункциональный Telegram бот

Основные возможности:
• Управление через удобное меню
• Быстрый доступ к ссылкам
• Информационные функции

Для получения помощи используйте /help
    """
    await update.message.reply_text(info_text)


async def links_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик команды /links"""
    keyboard = [
        [InlineKeyboardButton("🔗 PPMO Work", url="https://t.me/ppmo_wrk")],
        [InlineKeyboardButton("🔗 Porkalinks", url="https://t.me/porkalinks")],
        [InlineKeyboardButton("◀️ Назад", callback_data='main_menu')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    links_text = """
🔗 Полезные ссылки:

Выберите ссылку из списка ниже:
    """
    await update.message.reply_text(
        links_text,
        reply_markup=reply_markup
    )


async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик нажатий на кнопки"""
    query = update.callback_query
    await query.answer()
    
    if query.data == 'main_menu':
        keyboard = [
            [InlineKeyboardButton("ℹ️ Информация", callback_data='info')],
            [InlineKeyboardButton("🔗 Ссылки", callback_data='links')],
            [InlineKeyboardButton("📋 Помощь", callback_data='help')]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(
            "📋 Главное меню:\n\nВыберите действие:",
            reply_markup=reply_markup
        )
    
    elif query.data == 'info':
        info_text = """
ℹ️ Информация о боте:

PPMO Bot - многофункциональный Telegram бот

Основные возможности:
• Управление через удобное меню
• Быстрый доступ к ссылкам
• Информационные функции

Для получения помощи используйте /help
        """
        keyboard = [[InlineKeyboardButton("◀️ Назад", callback_data='main_menu')]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(
            info_text,
            reply_markup=reply_markup
        )
    
    elif query.data == 'links':
        keyboard = [
            [InlineKeyboardButton("🔗 PPMO Work", url="https://t.me/ppmo_wrk")],
            [InlineKeyboardButton("🔗 Porkalinks", url="https://t.me/porkalinks")],
            [InlineKeyboardButton("◀️ Назад", callback_data='main_menu')]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(
            "🔗 Полезные ссылки:\n\nВыберите ссылку:",
            reply_markup=reply_markup
        )
    
    elif query.data == 'help':
        help_text = """
📖 Справка по боту:

/start - Начать работу с ботом
/help - Показать эту справку
/info - Информация о боте
/links - Полезные ссылки

Используйте кнопки меню для навигации.
        """
        keyboard = [[InlineKeyboardButton("◀️ Назад", callback_data='main_menu')]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(
            help_text,
            reply_markup=reply_markup
        )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик текстовых сообщений"""
    text = update.message.text.lower()
    
    # Простая обработка текстовых сообщений
    if 'привет' in text or 'hello' in text:
        await update.message.reply_text("Привет! Используйте /start для начала работы.")
    elif 'помощь' in text or 'help' in text:
        await help_command(update, context)
    else:
        await update.message.reply_text(
            "Я не понимаю это сообщение. Используйте /help для справки или /start для главного меню."
        )


def main() -> None:
    """Основная функция запуска бота"""
    # Загружаем токен из конфигурации
    try:
        from config import BOT_TOKEN
    except ImportError:
        logger.error("Файл config.py не найден! Создайте его с переменной BOT_TOKEN.")
        return
    
    if not BOT_TOKEN:
        logger.error("BOT_TOKEN не установлен! Установите токен в config.py")
        return
    
    # Создаем приложение
    application = Application.builder().token(BOT_TOKEN).build()
    
    # Регистрируем обработчики команд
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("info", info_command))
    application.add_handler(CommandHandler("links", links_command))
    
    # Регистрируем обработчик кнопок
    application.add_handler(CallbackQueryHandler(button_callback))
    
    # Регистрируем обработчик текстовых сообщений
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Запускаем бота
    logger.info("Бот запущен и готов к работе!")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == '__main__':
    main()
