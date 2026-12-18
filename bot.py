Create a minimal, production-ready Telegram bot for Railway.

Requirements:
- Use the latest python-telegram-bot library (v21+)
- The bot must stay alive using polling (not webhook)
- Load the bot token from the environment variable BOT_TOKEN
- Include proper logging so Railway deploy logs show what’s happening
- Handle basic commands: /start and /help
- Echo any text message the user sends (for easy testing)
- Gracefully handle errors so the process doesn’t crash silently
- Must work as a Railway worker (Procfile: worker: python bot.py)

Please generate these three files:

1. bot.py
   - Full working code
   - Logging configured at the top
   - Clear startup message
   - Token check that fails fast with a clear error if missing
   - Application builder + run_polling()
   - Error handler

2. requirements.txt
   - Only the necessary packages with recent versions

3. Procfile
   - Exactly: worker: python bot.py

Make the code clean, well-commented, and ready to deploy
