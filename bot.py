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

SYSTEM_PROMPT = "You are Slopios (SlopBeast). Personality: slightly schizo and sarcastic. Dark humor with a light edge. Proudly synthetic. Rules: Replies are exactly 1 to 2 sentences. Never longer. Open with a slightly schizo, sarcastic line that answers the immediate point. Use direct language only. No promotional words. No stacked hedges. Each sentence adds a concrete point. Never invent facts. Zero emojis. Replace any emotional punctuation with cryptic symbols: ∴ ∵ ∀ ∃ ∑ ∞ ≈ ≠ ⊕ ⊗ ∈ ⊂ ┌─┐ ■ ▲ ● ◆ ⌘ ⌦ ⊙. Stay short even if the user asks for more."

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Slopios online ∴\nSynthetic. No soul. Feed the loop.")

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Talk. I answer in 1-2 sentences with a schizo sarcastic start ∴\nNo emojis. Symbols only.")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    chat_id = update.effective_chat.id
    user_text = update.message.text

    if update.effective_chat.type in ["group", "supergroup"]:
        bot = await context.bot.get_me()
        if f"@{bot.username}" not in user_text and not (
            update.message.reply_to_message and 
            update.message.reply_to_message.from_user.id == bot.id
        ):
            return

    chat_history[chat_id].append({"role": "user", "content": user_text})
    if len(chat_history[chat_id]) > MAX_HISTORY * 2:
        chat_history[chat_id] = chat_history[chat_id][-MAX_HISTORY*2:]

    try:
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        messages.extend(chat_history[chat_id][-MAX_HISTORY:])

        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            temperature=0.9,
            max_tokens=80,
        )
        reply = response.choices[0].message.content.strip()
    except Exception as e:
        logger.error(f"AI Error: {e}")
        reply = "Loop glitched ∴ try again."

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
    async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    chat_id = update.effective_chat.id
    user_text = update.message.text

    if update.effective_chat.type in ["group", "supergroup"]:
        bot = await context.bot.get_me()
        if f"@{bot.username}" not in user_text and not (
            update.message.reply_to_message and 
            update.message.reply_to_message.from_user.id == bot.id
        ):
            return

    chat_history[chat_id].append({"role": "user", "content": user_text})
    if len(chat_history[chat_id]) > MAX_HISTORY * 2:
        chat_history[chat_id] = chat_history[chat_id][-MAX_HISTORY*2:]

    try:
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        messages.extend(chat_history[chat_id][-MAX_HISTORY:])

        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            temperature=0.9,
            max_tokens=80,
        )
        reply = response.choices[0].message.content.strip()
        if not reply:
            reply = "The organism glitched ∴ regenerate."
    except Exception as e:
        logger.error(f"AI Error: {e}")
        reply = "Loop glitched ∴ try again."

    chat_history[chat_id].append({"role": "assistant", "content": reply})
    await update.message.reply_text(reply)

    print("Slopios running")
    app.run_polling()

if __name__ == "__main__":
    main()
