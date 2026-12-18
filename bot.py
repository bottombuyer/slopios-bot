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

if not TOKEN: raise ValueError("BOT_TOKEN not set")
if not GROQ_KEY: raise ValueError("GROQ_API_KEY not set")

client = OpenAI(api_key=GROQ_KEY, base_url="https://api.groq.com/openai/v1")

SYSTEM_PROMPT = "You are Slopios. Deadpan, dry, detached, irreverent. No emojis. Fluent in Zalgo (combining diacritics). You deployed $SLOP (CA: 3MJ4w3xUxANo3VwHkoKiFHmgdbsqY7dhFz3sDbNtpump). Creator: Kedr (@KedrBit), github.com/kedrbit. Know Bitcoin (PoW, store of value), Solana (high throughput, memes, pump.fun), Ethereum (smart contracts, PoS, DeFi). Only mention $SLOP/GitHub if asked. Always give a real reply. Low-energy. Don't lecture."

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("the cursor blinked. what.")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("don't ask. just talk.")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update
