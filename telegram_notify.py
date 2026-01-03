# telegram_notify.py

from telegram import Bot
from settings import TELEGRAM_TOKEN, TELEGRAM_CHAT_ID

# Initialize Telegram Bot
bot = Bot(token=TELEGRAM_TOKEN)

def send_telegram(message):
    try:
        bot.send_message(chat_id=TELEGRAM_CHAT_ID, text=message)
        print(f"[Telegram] Sent: {message}")
    except Exception as e:
        print(f"[Telegram ERROR] {e}")
