# ============================================================
# test_excel.py — Forces a dummy trade open + close
# Just to verify Excel logging works
# DELETE this file after testing
# ============================================================

from excel_logger import log_trade, print_summary
from config import CONFIG
import datetime

# Dummy trade result — simulates a winning trade
dummy_result = {
    "symbol": "TCS.NS",
    "entry": 3850.00,
    "exit_price": 4004.00,
    "stop_loss": 3773.00,
    "target": 4004.00,
    "quantity": 2,
    "invested": 7700.00,
    "pnl": 308.00,
    "pnl_pct": 4.0,
    "exit_reason": "TARGET HIT ✅",
    "entry_date": "2026-07-28",
    "exit_date": datetime.date.today().isoformat(),
    "ma20": 3780.00,
    "rsi": 52.3,
}

print("\n[TEST] Logging a dummy trade to Excel...")
corpus = log_trade(dummy_result)
print_summary()
print(f"\n✅ Done! Open 'paper_trading_ledger.xlsx' in your paper_trader folder.")
print(f"   You should see 1 trade logged with corpus ₹{corpus}")
