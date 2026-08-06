# ============================================================
# strategy.py — Calculates Entry, Stop Loss, Target, Quantity
# ============================================================

from config import CONFIG


def calculate_trade(stock):
    """
    Given a stock candidate, calculate:
    - Entry price
    - Stop loss (2% below entry)
    - Target (4% above entry)
    - Quantity (how many shares ₹10,000 can buy)
    - Max loss in ₹
    - Max profit in ₹
    """

    entry = stock["price"]
    stop_loss = round(entry * (1 - CONFIG["stop_loss_pct"]), 2)
    target = round(entry * (1 + CONFIG["target_pct"]), 2)
    quantity = int(CONFIG["invest_amount"] / entry)

    if quantity == 0:
        quantity = 1  # Buy at least 1 share

    invested = round(quantity * entry, 2)
    max_loss = round(quantity * (entry - stop_loss), 2)
    max_profit = round(quantity * (target - entry), 2)

    trade = {
        "symbol": stock["symbol"],
        "entry": entry,
        "stop_loss": stop_loss,
        "target": target,
        "quantity": quantity,
        "invested": invested,
        "max_loss": max_loss,
        "max_profit": max_profit,
        "ma20": stock["ma20"],
        "rsi": stock["rsi"],
    }

    print("\n" + "="*50)
    print("TRADE SETUP")
    print("="*50)
    print(f"  Symbol     : {trade['symbol']}")
    print(f"  Entry      : ₹{trade['entry']}")
    print(f"  Stop Loss  : ₹{trade['stop_loss']} (-2%)")
    print(f"  Target     : ₹{trade['target']} (+4%)")
    print(f"  Quantity   : {trade['quantity']} shares")
    print(f"  Invested   : ₹{trade['invested']}")
    print(f"  Max Loss   : ₹{trade['max_loss']}")
    print(f"  Max Profit : ₹{trade['max_profit']}")
    print(f"  R:R Ratio  : 2:1")
    print("="*50)

    return trade
