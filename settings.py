# settings.py

# 🔐 Wallet Settings (your private key from Phantom/Backpack)
# Converted from base58 to 64-byte array if needed
# This is mock data, do NOT use in real trades
PRIVATE_KEY = [
    55, 165, 110, 142, 66, 59, 183, 91, 197, 118, 222, 233, 85, 206, 2, 203,
    7, 64, 88, 95, 155, 19, 229, 158, 64, 100, 41, 88, 193, 14, 176, 93,
    23, 109, 233, 63, 111, 222, 221, 43, 198, 73, 3, 133, 158, 148, 96, 212,
    182, 105, 57, 31, 42, 86, 213, 203, 205, 26, 107, 123, 58, 91, 21, 20
]
# Note: Normally you'd convert this from base58 using solana-keygen or Phantom exports

# 🌐 RPC Endpoint
RPC_ENDPOINT = "https://api.mainnet-beta.solana.com"

# 💰 Trading Configs
BUY_AMOUNT_SOL = 0.01            # Amount per snipe
SLIPPAGE = 0.5                   # Not yet used (for swap-based upgrades)
AUTO_SELL_ENABLED = True         # Enable auto-sell
AUTO_SELL_MULTIPLIER = 2.0       # Sell if token doubles

# 🕒 Bot Poll Interval
POLL_INTERVAL = 2                # Seconds between token checks

# 📲 Telegram Bot Config
TELEGRAM_TOKEN = "8239088682:AAHjaKksLiCidHZ7nig_nv6UcJsW4XaL4no"
TELEGRAM_CHAT_ID = "8461935419"
