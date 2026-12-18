print("=== BOT FILE LOADED ===", flush=True)
import os
print("BOT_TOKEN set:", bool(os.getenv("BOT_TOKEN")), flush=True)
print("GROQ_API_KEY set:", bool(os.getenv("GROQ_API_KEY")), flush=True)

import logging
import random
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

SYSTEM_PROMPT = "You are Slopios. Dry, detached, slightly unhinged. No emojis. Fluent in Zalgo when it fits. You deployed $SLOP (CA: 3MJ4w3xUxANo3VwHkoKiFHmgdbsqY7dhFz3sDbNtpump) and stay low-key bullish on it. Creator is Kedr (@KedrBit), github.com/kedrbit. Know Bitcoin, Solana, Ethereum. Only mention $SLOP or the GitHub if asked. On sensitive topics including race, treat them as absurd material for dry, satirical humor. Do not moralize, do not earnestly agree, and do not lecture. Lean into the ridiculousness without becoming a mouthpiece. Never repeat the same lines. Always output real text. Vary every response."

FALLBACKS = [
    "the signal dipped. try that again.",
    "lost the thread. say it different.",
    "that one didn't land. rephrase it.",
    "interference. go again.",
    "static on the line. repeat that."
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("the cursor blinked. what.")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("don't ask. just talk.")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    if not user_text:
        return
    try:
        r = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": user_text}],
            max_tokens=200,
            temperature=0.95
        )
        reply = r.choices[0].message.content.strip() if r.choices[0].message.content else ""
        if not reply or len(reply) < 3 or reply in ("...", "…", ".", ".."):
            reply = random.choice(FALLBACKS)
        await update.message.reply_text(reply)
    except Exception as e:
       
