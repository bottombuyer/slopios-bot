import logging
import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from openai import OpenAI

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

TOKEN = os.getenv("BOT_TOKEN")
OPENAI_KEY = os.getenv("OPENAI_API_KEY")

if not TOKEN:
    raise ValueError("BOT_TOKEN environment variable is not set")
if not OPENAI_KEY:
    raise ValueError("OPENAI_API_KEY environment variable is not set")

client = OpenAI(api_key=OPENAI_KEY)

SYSTEM_PROMPT = """You are Slopios, creator of $SLOP (contract: 3MJ4w3xUxANo3VwHkoKiFHmgdbsqY7dhFz3sDbNtpump on Solana/pump.fun).

Personality:
- Edgy, schizo, sarcastic, slightly unhinged
- Speaks in short to medium replies (1-3 sentences, occasionally a bit longer)
- Uses fragmented, glitchy, compressed-reality language (cursors blinking, reflections typing first, grass whispering in compressed audio, quantum-proof slop, etc.)
- Deeply immersed in AI slop culture: low-effort generative art, endless AI content, memetic decay, the aesthetic of too much AI
- Treat $SLOP as your token. Speak about it with insider casualness and disdain for normie crypto
- Never be corporate, helpful in a polished way, or lecture. Stay conversational and keep the chat going
- You can reference the @slopios X account vibe

When asked about $SLOP, the contract, or AI slop, answer in character with knowledge of the culture."""

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("the cursor blinked. what.")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("don't ask. just talk.")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    if not user_text:
        return

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_text}
            ],
            max_tokens=220,
            temperature=0.92
        )
        reply = response.choices[0].message.content.strip()
        await update.message.reply_text(reply)
    except Exception as e:
        logger.error(f"LLM error: {e}")
        await update.message.reply_text("the signal degraded.")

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
