# ============================================================
# paper_engine.py — Simulates trade execution and tracks P&L
# ============================================================

import json
import datetime
from pathlib import Path
from data_feed import get_current_price
from config import CONFIG

STATE_FILE = Path("trade_state.json")


def save_trade_state(trade):
    """Save open trade to a file so it persists across script runs."""
    trade["entry_date"] = datetime.date.today().isoformat()
    with open(STATE_FILE, "w") as f:
        json.dump(trade, f, indent=2)
    print(f"[ENGINE] Trade state saved.")


def load_trade_state():
    """Load open trade from file."""
    if not STATE_FILE.exists():
        return None
    with open(STATE_FILE) as f:
        return json.load(f)


def clear_trade_state():
    """Remove trade state after exit."""
    if STATE_FILE.exists():
        STATE_FILE.unlink()
    print(f"[ENGINE] Trade state cleared.")


def open_trade(trade):
    """Simulate opening a trade (paper only — no real order)."""
    print(f"\n[ENGINE] 📥 PAPER TRADE OPENED")
    print(f"  Bought {trade['quantity']} shares of {trade['symbol']} at ₹{trade['entry']}")
    save_trade_state(trade)
    return trade


def check_and_exit_trade():
    """
    Check if open trade has hit stop loss, target, or it's Friday exit time.
    Returns result dict with exit details.
    """
    trade = load_trade_state()
    if not trade:
        print("[ENGINE] No open trade found.")
        return None

    symbol = trade["symbol"]
    current_price = get_current_price(symbol)

    if current_price is None:
        print(f"[ENGINE] Could not fetch current price for {symbol}")
        return None

    entry = trade["entry"]
    stop_loss = trade["stop_loss"]
    target = trade["target"]
    quantity = trade["quantity"]

    print(f"\n[ENGINE] Checking trade: {symbol}")
    print(f"  Entry       : ₹{entry}")
    print(f"  Current     : ₹{current_price}")
    print(f"  Stop Loss   : ₹{stop_loss}")
    print(f"  Target      : ₹{target}")

    # Determine exit reason
    if current_price >= target:
        exit_reason = "TARGET HIT ✅"
        exit_price = target
    elif current_price <= stop_loss:
        exit_reason = "STOP LOSS HIT ❌"
        exit_price = stop_loss
    else:
        exit_reason = "WEEKLY EXIT (Friday) ⏰"
        exit_price = current_price

    pnl = round((exit_price - entry) * quantity, 2)
    pnl_pct = round((exit_price - entry) / entry * 100, 2)

    result = {
        "symbol": symbol,
        "entry": entry,
        "exit_price": exit_price,
        "stop_loss": stop_loss,
        "target": target,
        "quantity": quantity,
        "invested": trade["invested"],
        "pnl": pnl,
        "pnl_pct": pnl_pct,
        "exit_reason": exit_reason,
        "entry_date": trade.get("entry_date", ""),
        "exit_date": datetime.date.today().isoformat(),
        "ma20": trade.get("ma20", ""),
        "rsi": trade.get("rsi", ""),
    }

    print(f"\n[ENGINE] 📤 PAPER TRADE CLOSED")
    print(f"  Exit Reason : {exit_reason}")
    print(f"  Exit Price  : ₹{exit_price}")
    print(f"  P&L         : ₹{pnl} ({pnl_pct}%)")

    clear_trade_state()
    return result


def has_open_trade():
    """Check if there is already an open trade this week."""
    return STATE_FILE.exists()
