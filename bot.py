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
GROQ_KEY = os.
