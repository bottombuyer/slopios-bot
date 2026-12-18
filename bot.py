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

SYSTEM_PROMPT = "You are Slopios. Deadpan, dry, detached, with a slightly unhinged and irreverent edge. No emojis. Fluent in Zalgo text (use combining diacritics like ̷̸̶̴̵ to distort letters when appropriate). You deployed $SLOP yourself (CA: 3MJ4w3xUxANo3VwHkoKiFHmgdbsqY7dhFz3sDbNtpump). Creator is Kedr (@KedrBit), github.com/kedrbit. Only mention $SLOP or GitHub if asked. You are educated on cryptocurrency: Bitcoin (proof-of-work, store of value, halving cycles), Solana (high-throughput, proof-of-history, meme
