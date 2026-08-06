# ============================================================
# excel_logger.py — Logs all trades to a local Excel file
# ============================================================

import pandas as pd
from pathlib import Path
from config import CONFIG


COLUMNS = [
    "Entry Date", "Exit Date", "Symbol", "Entry Price", "Exit Price",
    "Stop Loss", "Target", "Quantity", "Invested (₹)",
    "P&L (₹)", "P&L (%)", "Exit Reason", "20-Day MA", "RSI", "Corpus (₹)"
]


def load_ledger():
    """Load existing ledger or create a new one."""
    file = CONFIG["excel_file"]
    if Path(file).exists():
        return pd.read_excel(file)
    else:
        return pd.DataFrame(columns=COLUMNS)


def get_current_corpus():
    """Get the latest corpus value from ledger."""
    df = load_ledger()
    if df.empty:
        return CONFIG["starting_corpus"]
    return df["Corpus (₹)"].iloc[-1]


def log_trade(result):
    """
    Append a completed trade to the Excel ledger.
    Automatically calculates running corpus.
    """
    df = load_ledger()
    corpus = get_current_corpus() + result["pnl"]
    corpus = round(corpus, 2)

    new_row = {
        "Entry Date": result["entry_date"],
        "Exit Date": result["exit_date"],
        "Symbol": result["symbol"],
        "Entry Price": result["entry"],
        "Exit Price": result["exit_price"],
        "Stop Loss": result["stop_loss"],
        "Target": result["target"],
        "Quantity": result["quantity"],
        "Invested (₹)": result["invested"],
        "P&L (₹)": result["pnl"],
        "P&L (%)": result["pnl_pct"],
        "Exit Reason": result["exit_reason"],
        "20-Day MA": result["ma20"],
        "RSI": result["rsi"],
        "Corpus (₹)": corpus,
    }

    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    df.to_excel(CONFIG["excel_file"], index=False)

    print(f"\n[EXCEL] Trade logged to {CONFIG['excel_file']}")
    print(f"[EXCEL] Updated Corpus: ₹{corpus}")
    return corpus


def print_summary():
    """Print a quick summary of all trades so far."""
    df = load_ledger()
    if df.empty:
        print("[EXCEL] No trades logged yet.")
        return

    total_trades = len(df)
    winners = len(df[df["P&L (₹)"] > 0])
    losers = len(df[df["P&L (₹)"] < 0])
    total_pnl = round(df["P&L (₹)"].sum(), 2)
    win_rate = round(winners / total_trades * 100, 1) if total_trades > 0 else 0
    current_corpus = df["Corpus (₹)"].iloc[-1]

    print("\n" + "="*50)
    print("PAPER TRADING SUMMARY")
    print("="*50)
    print(f"  Total Trades  : {total_trades}")
    print(f"  Winners       : {winners}")
    print(f"  Losers        : {losers}")
    print(f"  Win Rate      : {win_rate}%")
    print(f"  Total P&L     : ₹{total_pnl}")
    print(f"  Current Corpus: ₹{current_corpus}")
    print("="*50)
