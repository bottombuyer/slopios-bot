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

   
