# listener.py

import requests
import time
from settings import POLL_INTERVAL
from telegram_notify import send_telegram

seen_tokens = set()

def get_new_pumpfun_tokens():
    try:
        url = "https://pump.fun/api/tokens"
        response = requests.get(url)
        tokens = response.json()
        return tokens
    except Exception as e:
        print(f"[Listener ERROR] {e}")
        return []

def watch_new_tokens(callback):
    while True:
        tokens = get_new_pumpfun_tokens()
        for token in tokens:
            token_address = token.get("id")
            token_name = token.get("name")
            if token_address not in seen_tokens:
                seen_tokens.add(token_address)
                msg = f"🆕 New Token Detected: {token_name}\n🔗 {token_address}"
                send_telegram(msg)
                callback(token_address, token_name)  # Trigger sniping
        time.sleep(POLL_INTERVAL)
