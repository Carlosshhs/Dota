"""
Dota 2 Информатор — Telegram Bot
Запускает Mini App с информацией о героях Dota 2.
"""

import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import Application, CommandHandler, ContextTypes

logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# ══════════════════════════════════════════════════════
#  ⚠️  ЗАМЕНИ ЭТИ ЗНАЧЕНИЯ
# ══════════════════════════════════════════════════════
BOT_TOKEN  = "8915327487:AAFqBC-37gcgMvuAjAzPuKT3X4bMvqI0mRY"
WEBAPP_URL = "https://gleeful-granita-61b95c.netlify.app"
# ══════════════════════════════════════════════════════


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    keyboard = [[
        InlineKeyboardButton(
            text="⚔️  Открыть Dota 2 Информатор",
            web_app=WebAppInfo(url=WEBAPP_URL)
        )
    ]]
    await update.message.reply_text(
        text=(
            "⚔️ *Dota 2 Информатор*\n\n"
            "Нажми кнопку ниже чтобы открыть:\n"
            "• 🔥 Кто в мете, кто нет\n"
            "• 🛡 Контрпики на каждого героя\n"
            "• 🧪 Популярные сборки по фазам\n"
            "• 🔍 Поиск и фильтрация по атрибуту\n\n"
            "Данные берутся с OpenDota — актуальные каждый день."
        ),
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode="Markdown"
    )


async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "/start — открыть информатор\n"
        "/help  — эта справка"
    )


def main() -> None:
    if BOT_TOKEN == "ВАШ_ТОКЕН_СЮДА":
        raise ValueError("Вставь токен бота в переменную BOT_TOKEN!")
    if WEBAPP_URL == "ВАШ_HTTPS_URL_СЮДА":
        raise ValueError("Вставь HTTPS-ссылку на webapp в переменную WEBAPP_URL!")

    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help",  help_cmd))

    logger.info("Бот запущен. Жду сообщений...")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
