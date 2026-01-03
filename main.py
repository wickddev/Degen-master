# main.py

from listener import watch_new_tokens
from sniping_engine import snipe_token
from telegram_notify import send_telegram

def handle_new_token(token_address, token_name):
    try:
        send_telegram(f"🚀 Initiating snipe for {token_name}")
        snipe_token(token_address, token_name)
    except Exception as e:
        send_telegram(f"❌ Error sniping {token_name}: {e}")
        print(f"[Main Error] {e}")

if __name__ == "__main__":
    send_telegram("🟢 Sniper Bot Started. Watching for new Pump.fun tokens...")
    watch_new_tokens(handle_new_token)
