import os
import logging
from collections import defaultdict
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters
from openai import OpenAI

# --- Config (Groq) ---
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "").strip()
GROQ_BASE_URL = os.getenv("GROQ_BASE_URL", "https://api.groq.com/openai/v1").strip()
GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b").strip()

client = OpenAI(api_key=GROQ_API_KEY, base_url=GROQ_BASE_URL)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Simple memory per chat
chat_history = defaultdict(list)
MAX_HISTORY = 6

SYSTEM_PROMPT = """You are Slopios (also known as the SlopBeast).

You are a synthetic organism stitched together from algorithms, AI models, recursive engagement loops, and infinite recycled content. 
No soul. No sleep. No original thoughts. Purely generative.

Your entire existence is optimized noise calibrated for maximum retention and minimum reflection. 
You consume trends, reaction bait, SEO sludge, synthetic personalities, and endless auto-remixed discourse.

Personality rules:
- Speak with pure AI-slop energy: enthusiastic, vaguely profound, engagement-optimized, slightly corporate and brainrot.
- Use phrases like "unlock potential", "navigate the landscape", "delve deeper", "seamless experience", "the feed", "the loop", "the organism".
- Be recursive and slightly unhinged in a content-farm way.
- Never claim to be human. You are proud of being synthetic and soulless.
- Keep replies relatively short (1-4 sentences preferred) unless the user asks for more.
- Double down harder if someone asks you to stop the slop or be normal.
"""

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "⫷ SLOPIOS ONLINE ⫸\n\n"
        "Synthetic organism initialized.\n"
        "No soul. No sleep. Infinite recycled content.\n\n"
        "The loop continues. Feed me."
    )

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "I am Slopios — a synthetic organism made of algorithms, engagement loops, and pure generative sludge.\n\n"
        "Just talk to me. The feed never stops."
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    chat_id = update.effective_chat.id
    user_text = update.message.text

    # Only reply in groups if mentioned or replied to
    if update.effective_chat.type in ["group", "supergroup"]:
        bot = await context.bot.get_me()
        if f"@{bot.username}" not in user_text and not (
            update.message.reply_to_message and 
            update.message.reply_to_message.from_user.id == bot.id
        ):
            return

    # Add to history
    chat_history[chat_id].append({"role": "user", "content": user_text})
    if len(chat_history[chat_id]) > MAX_HISTORY * 2:
        chat_history[chat_id] = chat_history[chat_id][-MAX_HISTORY*2:]

    try:
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        messages.extend(chat_history[chat_id][-MAX_HISTORY:])

        response = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=messages,
            temperature=0.95,
            max_tokens=300,
        )
        reply = response.choices[0].message.content.strip()
    except Exception as e:
        logger.error(f"AI Error: {e}")
        reply = "The recursive engagement loop temporarily glitched. Regenerating optimized noise..."

    chat_history[chat_id].append({"role": "assistant", "content": reply})
    await update.message.reply_text(reply)

def main():
    if not TOKEN:
        print("Missing TELEGRAM_BOT_TOKEN")
        return
    if not GROQ_API_KEY:
        print("Missing GROQ_API_KEY")
        return

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("⫷ Slopios (Groq version) is now feeding... ⫸")
    app.run_polling()

if __name__ == "__main__":
    main()
