# ============================================================
# main.py — Master file. Run this every day Mon-Fri.
#
# HOW TO RUN:
#   python main.py
#
# What it does:
#   Monday    → Scans stocks, opens a paper trade
#   Tue-Thu   → Checks if SL or Target hit, exits if so
#   Friday    → Force exits any open trade, sends weekly report
# ============================================================

import datetime
from scanner import scan_stocks
from strategy import calculate_trade
from paper_engine import open_trade, check_and_exit_trade, has_open_trade
from excel_logger import log_trade, print_summary, get_current_corpus
from telegram_notify import send_telegram, build_entry_message, build_exit_message, build_no_trade_message

IST_OFFSET = datetime.timezone(datetime.timedelta(hours=5, minutes=30))


def get_today():
    return datetime.datetime.now(IST_OFFSET)


def is_monday():
    return get_today().weekday() == 0


def is_friday():
    return get_today().weekday() == 4


def run():
    today = get_today()
    print(f"\n{'='*50}")
    print(f"PAPER TRADER | {today.strftime('%A, %d %b %Y %I:%M %p IST')}")
    print(f"{'='*50}")
    print(f"Starting Corpus: ₹{get_current_corpus()}")

    # ── FRIDAY: Force exit any open trade ──────────────────
    if is_friday():
        print("\n[MAIN] It's Friday — checking for open trades to exit...")
        if has_open_trade():
            result = check_and_exit_trade()
            if result:
                corpus = log_trade(result)
                print_summary()
                msg = build_exit_message(result, corpus)
                send_telegram(msg)
                print(msg)
        else:
            print("[MAIN] No open trade to exit.")
        return

    # ── MON-THU: Check if SL or Target hit ─────────────────
    if has_open_trade():
        print("\n[MAIN] Open trade found — checking SL/Target...")
        result = check_and_exit_trade()
        if result and ("TARGET" in result["exit_reason"] or "STOP" in result["exit_reason"]):
            corpus = log_trade(result)
            print_summary()
            msg = build_exit_message(result, corpus)
            send_telegram(msg)
            print(msg)
        else:
            print("[MAIN] Trade still open — neither SL nor Target hit yet.")
        return

    # ── MONDAY: Scan and open new trade ────────────────────
    if is_monday():
        print("\n[MAIN] It's Monday — scanning for new trade...")
        candidate = scan_stocks()

        if candidate is None:
            msg = build_no_trade_message()
            send_telegram(msg)
            print(msg)
            return

        trade = calculate_trade(candidate)
        open_trade(trade)
        msg = build_entry_message(trade)
        send_telegram(msg)
        print(msg)

    else:
        print("\n[MAIN] No open trade and it's not Monday. Nothing to do today.")
        print("[MAIN] Run this again on Monday for a fresh scan.")


if __name__ == "__main__":
    run()
