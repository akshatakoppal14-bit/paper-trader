# ============================================================
# telegram_notify.py — Sends trade alerts via Telegram Bot
# Replace whatsapp.py completely — this does the same job
# ============================================================

import requests
from config import CONFIG


def send_telegram(message: str):
    """Send a Telegram message via Bot API."""
    token = CONFIG["telegram_token"]
    chat_id = CONFIG["telegram_chat_id"]

    if "YOUR_FULL_BOT_TOKEN_HERE" in token:
        print("[TELEGRAM] Token not set in config.py — skipping notification.")
        return

    try:
        url = f"https://api.telegram.org/bot{token}/sendMessage"
        payload = {
            "chat_id": chat_id,
            "text": message,
            "parse_mode": "Markdown"  # Enables *bold* and formatting
        }
        r = requests.post(url, json=payload, timeout=10)
        r.raise_for_status()
        print(f"[TELEGRAM] Message sent successfully ✅")
    except Exception as e:
        print(f"[TELEGRAM] Failed to send message: {e}")


def build_entry_message(trade):
    lines = [
        "📊 *Paper Trader — Trade Opened*",
        "",
        f"🔵 Symbol     : {trade['symbol']}",
        f"💰 Entry      : ₹{trade['entry']}",
        f"🛑 Stop Loss  : ₹{trade['stop_loss']} (-2%)",
        f"🎯 Target     : ₹{trade['target']} (+4%)",
        f"📦 Quantity   : {trade['quantity']} shares",
        f"💵 Invested   : ₹{trade['invested']}",
        f"📉 20-Day MA  : ₹{trade['ma20']}",
        f"📈 RSI        : {trade['rsi']}",
        "",
        "⚠️ This is a PAPER trade. No real money involved.",
        "─────────────────────",
        "🤖 Auto-Trader Bot"
    ]
    return "\n".join(lines)


def build_exit_message(result, corpus):
    emoji = "✅" if result["pnl"] >= 0 else "❌"
    lines = [
        "📊 *Paper Trader — Weekly Report*",
        "",
        f"🔵 Symbol     : {result['symbol']}",
        f"📥 Entry      : ₹{result['entry']} ({result['entry_date']})",
        f"📤 Exit       : ₹{result['exit_price']} ({result['exit_date']})",
        f"📌 Reason     : {result['exit_reason']}",
        "",
        f"{emoji} P&L       : ₹{result['pnl']} ({result['pnl_pct']}%)",
        f"💼 Corpus     : ₹{corpus}",
        "",
        "⚠️ This is a PAPER trade. No real money involved.",
        "─────────────────────",
        "🤖 Auto-Trader Bot"
    ]
    return "\n".join(lines)


def build_no_trade_message():
    lines = [
        "📊 *Paper Trader — Weekly Scan*",
        "",
        "⏭ No trade this week.",
        "No stocks met all 3 entry conditions:",
        "  • Price above 20-Day MA",
        "  • RSI between 40-60",
        "  • Volume spike 1.5x average",
        "",
        "Will scan again next Monday. 📅",
        "─────────────────────",
        "🤖 Auto-Trader Bot"
    ]
    return "\n".join(lines)
