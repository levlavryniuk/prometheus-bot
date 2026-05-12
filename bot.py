import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

BOOK = {
    "title": "The Pragmatic Programmer",
    "author": "David Thomas & Andrew Hunt",
    "year": 1999,
    "genre": "Software Engineering",
    "description": (
        "A timeless guide to software craftsmanship — covering everything from "
        "personal responsibility and career development to practical coding techniques. "
        "Required reading for any serious developer."
    ),
    "rating": "10/10",
    "isbn": "978-0-13-595705-9",
}


def get_book_text() -> str:
    return (
        f"\U0001f4da *My Favourite Book*\n\n"
        f"*Title:* {BOOK['title']}\n"
        f"*Author:* {BOOK['author']}\n"
        f"*Year:* {BOOK['year']}\n"
        f"*Genre:* {BOOK['genre']}\n"
        f"*ISBN:* {BOOK['isbn']}\n"
        f"*Rating:* {BOOK['rating']}\n\n"
        f"_{BOOK['description']}_"
    )


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "\U0001f44b Hello! I'm a book recommendation bot.\n\n"
        "Commands:\n"
        "/book \u2014 get my favourite book\n"
        "/help \u2014 show this message"
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Available commands:\n"
        "/start \u2014 welcome message\n"
        "/book  \u2014 favourite book info\n"
        "/help  \u2014 show this help"
    )


async def book_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(get_book_text(), parse_mode="Markdown")


def build_app(token: str) -> Application:
    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("book", book_command))
    return app


def main() -> None:
    token = os.environ.get("TELEGRAM_TOKEN")
    if not token:
        raise ValueError("TELEGRAM_TOKEN environment variable is not set")
    logger.info("Starting bot...")
    build_app(token).run_polling()


if __name__ == "__main__":
    main()
