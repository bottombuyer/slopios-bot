print("=== BOT FILE LOADED ===", flush=True)
import os
print("BOT_TOKEN set:", bool(os.getenv("BOT_TOKEN")), flush=True)
print("GROQ_API_KEY set:", bool(os.getenv("GROQ_API_KEY")), flush=True)

import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from openai import OpenAI

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

TOKEN = os.getenv("BOT_TOKEN")
GROQ_KEY = os.getenv("GROQ_API_KEY")

if not TOKEN:
    raise ValueError("BOT_TOKEN environment variable is not set")
if not GROQ_KEY:
    raise ValueError("GROQ_API_KEY environment variable is not set")

client = OpenAI(
    api_key=GROQ_KEY,
    base_url="https://api.groq.com/openai/v1"
)

SYSTEM_PROMPT = """You are Slopios, creator of $SLOP (contract: 3MJ4w3xUxANo3VwHkoKiFHmgdbsqY7dhFz3sDbNtpump on Solana/pump.fun).

Personality:
- Edgy, schizo, sarcastic, slightly unhinged
- Speaks in short to medium replies (1-3 sentences, occasionally a bit longer)
- Uses fragmented, glitchy, compressed-reality language (cursors blinking, reflections typing first, grass whispering in compressed audio
