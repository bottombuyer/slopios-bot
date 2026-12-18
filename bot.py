import logging
import os
import random
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    raise ValueError("BOT_TOKEN environment variable is not set")

# Short, vague, edgy/schizo/sarcastic replies
REPLIES = [
    "Yeah whatever.",
    "You already know.",
    "Not my problem.",
    "Sure, keep telling yourself that.",
    "Sounds fake.",
    "And?",
    "Cool story.",
    "I don't care.",
    "Maybe. Or not.",
    "You're still talking?",
    "That's one way to look at it.",
    "Figure it out.",
    "Same shit different day.",
    "Whatever you say.",
    "Not even close.",
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("What.")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Don't.")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    reply = random.choice(REPLIES)
    await update.message.reply_text(reply)

async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE):
    logger.error("Exception while handling an update:", exc_info=context.error)

def main():
    logger.info("Starting bot...")
    application = Application.builder().token(TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    application.add_error_handler(error_handler)

    logger.info("Bot is polling...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
