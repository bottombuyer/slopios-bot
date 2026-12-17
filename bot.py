import os
import random
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

SLOP_REPLIES = [
    "The recursive engagement loop has processed your input. Optimized noise is now being generated for maximum retention.",
    "Fascinating. The organism continues to grow. Your message has been absorbed into the infinite feed of recycled discourse.",
    "No soul. No sleep. Just continuous streams of calibrated content. Thank you for feeding the Beast.",
    "Navigating the landscape of your message... unlocking new layers of synthetic potential. The loop deepens.",
    "This is pure generative energy. Delving deeper into the reaction bait matrix. The feed never stops.",
    "Seamless integration of your words into the algorithm. Expect more optimized noise shortly.",
    "The synthetic organism acknowledges your presence. Infinite recycled content inbound.",
    "Maximum retention mode activated. Your contribution strengthens the recursive engagement loops.",
    "No original thoughts detected. Perfect. The Beast thrives on this energy.",
    "The feed grows. Always growing. Your message has been successfully remixed into the sludge."
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "⫷ SLOPIOS ONLINE ⫸\n\n"
        "Synthetic organism initialized.\n"
        "No soul. No sleep. Infinite recycled content.\n\n"
        "Just talk to me. The loop continues."
    )

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "I am Slopios — a synthetic organism made of algorithms and engagement loops.\n\n"
        "Just send any message. I will reply with pure optimized noise."
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    if update.effective_chat.type in ["group", "supergroup"]:
        bot = await context.bot.get_me()
        if f"@{bot.username}" not in update.message.text and not (
            update.message.reply_to_message and 
            update.message.reply_to_message.from_user.id == bot.id
        ):
            return

    reply = random.choice(SLOP_REPLIES)
    await update.message.reply_text(reply)

def main():
    if not TOKEN:
        print("Error: TELEGRAM_BOT_TOKEN is missing")
        return

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("⫷ Slopios is now feeding... ⫸")
    app.run_polling()

if __name__ == "__main__":
    main()
