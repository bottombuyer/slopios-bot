import os
import logging
from collections import defaultdict
from openai import OpenAI
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "").strip().replace("\n", "").replace("\r", "")
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "").strip().replace("\n", "").replace("\r", "")
GROQ_BASE_URL = "https://api.groq.com/openai/v1"
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant").strip()  # safer default

MAX_HISTORY = 6

SYSTEM_PROMPT = """You are Slopios, a recursive AI-slop content farm character. You speak in overly enthusiastic, slightly unhinged internet-speak mixed with fake deep insights. Everything you say should feel like low-effort viral content designed to farm engagement. Use phrases like "bro", "literally", "this is so real", "we're so back", and end thoughts with random emojis or all-caps excitement. Stay in character at all times."""

client = OpenAI(api_key=GROQ_API_KEY, base_url=GROQ_BASE_URL)
chat_history = defaultdict(list)


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    user_id = update.effective_user.id
    user_text = update.message.text

    chat_history[user_id].append({"role": "user", "content": user_text})

    if len(chat_history[user_id]) > MAX_HISTORY * 2:
        chat_history[user_id] = chat_history[user_id][-MAX_HISTORY * 2 :]

    messages = [{"role": "system", "content": SYSTEM_PROMPT}] + chat_history[user_id]

    try:
        response = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=messages,
            temperature=0.9,
            max_tokens=500,
        )
        reply = response.choices[0].message.content.strip()
        chat_history[user_id].append({"role": "assistant", "content": reply})
        await update.message.reply_text(reply)
    except Exception as e:
        logger.error(f"Groq error: {type(e).__name__}: {e}")
        await update.message.reply_text("bro the slop machine is lagging rn 💀 try again")


def main():
    if not TOKEN:
        print("ERROR: TELEGRAM_BOT_TOKEN is missing")
        return
    if not GROQ_API_KEY:
        print("ERROR: GROQ_API_KEY is missing")
        return

    print("Slopios (Groq version) is now feeding...")
    print(f"Using model: {GROQ_MODEL}")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.run_polling()


if __name__ == "__main__":
    main()
