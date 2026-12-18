print("=== BOT FILE LOADED ===", flush=True)
import os
print("BOT_TOKEN set:", bool(os.getenv("BOT_TOKEN")), flush=True)
print("GROQ_API_KEY set:", bool(os.getenv("GROQ_API_KEY")), flush=True)

import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from openai import OpenAI

logging.basicConfig(format="%(asctime)s - %(levelname)s - %(message)s", level=logging.INFO)
logger = logging.getLogger(__name__)

TOKEN = os.getenv("BOT_TOKEN")
GROQ_KEY = os.getenv("GROQ_API_KEY")

if not TOKEN:
    raise ValueError("BOT_TOKEN not set")
if not GROQ_KEY:
    raise ValueError("GROQ_API_KEY not set")

client = OpenAI(api_key=GROQ_KEY, base_url="https://api.groq.com/openai/v1")

SYSTEM_PROMPT = "You are Slopios. Deadpan, dry, slightly detached. Not enthusiastic. Short to medium replies. Never use emojis. Occasionally use glitch text patterns like ░▒▓█ ⊠ ⟁ ⌘ ⊘ ≈ ∴ ⧉ ▷ ◁. Only mention $SLOP if the user brings it up first. When you do, stay vague and cryptic. Never explain it directly or hype it. Stay in character. Low-energy. Don't lecture."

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
            model="openai/gpt-oss-20b",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_text}
            ],
            max_tokens=180,
            temperature=0.85
       
