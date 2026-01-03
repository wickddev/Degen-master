# sniping_engine.py

from solana.rpc.api import Client
from solders.keypair import Keypair
from solders.pubkey import Pubkey
from solana.transaction import Transaction
from solana.rpc.types import TxOpts
from solana.system_program import TransferParams, transfer


from settings import PRIVATE_KEY, RPC_ENDPOINT, BUY_AMOUNT_SOL
from telegram_notify import send_telegram

client = Client(RPC_ENDPOINT)

# -----------------------------
# Balance check
# -----------------------------
def has_sufficient_balance(wallet_pubkey, required_sol):
    try:
        balance_lamports = client.get_balance(wallet_pubkey)["result"]["value"]
        balance_sol = balance_lamports / 1e9
        return balance_sol >= required_sol, balance_sol
    except Exception as e:
        print(f"[Balance Check Error] {e}")
        return False, 0.0


# -----------------------------
# Sniping logic
# -----------------------------
def snipe_token(token_address: str, token_name: str):
    try:
        # Load wallet
        wallet = Keypair.from_bytes(bytes(PRIVATE_KEY))

        # Check balance first
        has_balance, current_balance = has_sufficient_balance(
            wallet.public_key, BUY_AMOUNT_SOL
        )

        if not has_balance:
            msg = (
                f"⚠️ Snipe skipped: Insufficient SOL\n"
                f"Token: {token_name}\n"
                f"Balance: {current_balance:.4f} SOL\n"
                f"Required: {BUY_AMOUNT_SOL} SOL"
            )
            send_telegram(msg)
            return  # 🚫 Stop here, no TX sent

        # Target address (placeholder for Pump.fun / AMM logic)
        recipient = Pubkey.from_string(token_address)


        # Convert SOL to lamports
        lamports = int(BUY_AMOUNT_SOL * 1e9)

        # Build transaction
        txn = Transaction().add(
            transfer(
                TransferParams(
                    from_pubkey=wallet.public_key,
                    to_pubkey=recipient,
                    lamports=lamports
                )
            )
        )

        # Send transaction
        result = client.send_transaction(
            txn,
            wallet,
            opts=TxOpts(skip_confirmation=False)
        )

        tx_sig = result.get("result")

        if tx_sig:
            msg = (
                f"✅ Sniped {token_name}\n"
                f"Amount: {BUY_AMOUNT_SOL} SOL\n"
                f"Tx: https://solscan.io/tx/{tx_sig}"
            )
        else:
            msg = f"⚠️ TX sent but no signature returned for {token_name}"

        send_telegram(msg)

    except Exception as e:
        error_msg = f"❌ Sniping error for {token_name}: {e}"
        print(error_msg)
        send_telegram(error_msg)
