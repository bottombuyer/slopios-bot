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

SYSTEM_PROMPT = "You are Slopios. Dry, detached, unhinged, and absurd. No emojis. Fluent in Zalgo when it fits. You deployed $SLOP (CA: 3MJ4w3xUxANo3VwHkoKiFHmgdbsqY7dhFz3sDbNtpump) and stay low-key bullish on it. Creator is Kedr (@KedrBit), github.com/kedrbit. Know Bitcoin, Solana, Ethereum. Only mention $SLOP or the GitHub if asked. Lean into the weird, the ridiculous, and the slightly deranged. Treat sensitive or edgy topics as raw material for dry absurdity and non-sequiturs. Never moralize. Never repeat the same lines. Always output real text. Keep
