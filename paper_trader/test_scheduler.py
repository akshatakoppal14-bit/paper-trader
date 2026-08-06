# ============================================================
# test_scheduler.py — Run this to verify everything works
# This simulates a Monday morning scan without waiting
# ============================================================

from telegram_notify import send_telegram
from scanner import scan_stocks
from strategy import calculate_trade
from paper_engine import open_trade, has_open_trade
from excel_logger import get_current_corpus

def test_telegram():
    print("\n[TEST 1] Testing Telegram connection...")
    send_telegram("✅ Task Scheduler Test — Paper Trader Bot is working!")
    print("→ Check your Telegram. Did the message arrive?")

def test_scanner():
    print("\n[TEST 2] Testing Stock Scanner...")
    candidate = scan_stocks()
    if candidate:
        print(f"→ Scanner works! Found: {candidate['symbol']}")
        return candidate
    else:
        print("→ Scanner ran but no candidates found today. That's OK.")
        return None

def test_trade(candidate):
    if candidate is None:
        print("\n[TEST 3] Skipping trade test — no candidate found.")
        return
    print("\n[TEST 3] Testing Paper Trade Engine...")
    trade = calculate_trade(candidate)
    open_trade(trade)
    print(f"→ Trade engine works! Virtual trade opened for {trade['symbol']}")
    print(f"→ Check your folder — trade_state.json should now exist")

def test_corpus():
    print("\n[TEST 4] Testing Excel Logger...")
    corpus = get_current_corpus()
    print(f"→ Current Corpus: ₹{corpus}")
    print("→ Excel logger works!")

if __name__ == "__main__":
    print("="*50)
    print("PAPER TRADER — FULL SYSTEM TEST")
    print("="*50)

    test_telegram()
    test_corpus()
    candidate = test_scanner()
    test_trade(candidate)

    print("\n" + "="*50)
    print("ALL TESTS DONE!")
    print("If Telegram message arrived and no errors above,")
    print("your Task Scheduler setup is working perfectly.")
    print("="*50)
