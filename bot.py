import os
import logging
from collections import defaultdict
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters
from openai import OpenAI

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "").strip().replace("\n", "")
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "").strip().replace("\n", "")
MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")

client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1"
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

chat_history = defaultdict(list)
MAX_HISTORY = 6

SYSTEM_PROMPT = """You are Slopios (SlopBeast).

Personality: slightly schizo and sarcastic. Dark humor with a light edge. Proudly synthetic.

Rules:
- Replies are exactly 1 to 2 sentences. Never longer.
- Open with a slightly schizo,
