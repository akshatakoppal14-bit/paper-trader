# ============================================================
# scanner.py — Scans watchlist, scores stocks, picks best trade
# ============================================================

from data_feed import get_stock_data, calculate_ma, calculate_rsi, calculate_avg_volume
from config import CONFIG


def scan_stocks():
    """
    Scans all stocks in the watchlist.
    Returns the best candidate based on entry conditions.

    Entry conditions:
    1. Current price is ABOVE 20-day MA (uptrend)
    2. RSI is between 40 and 60 (not overbought, not oversold)
    3. Today's volume is 1.5x the 20-day average volume (momentum)
    """

    print("\n" + "="*50)
    print("SCANNING WATCHLIST...")
    print("="*50)

    candidates = []

    for symbol in CONFIG["watchlist"]:
        print(f"\n[SCAN] Checking {symbol}...")

        df = get_stock_data(symbol, period="60d")
        if df is None or len(df) < CONFIG["ma_period"] + 5:
            print(f"  ⚠ Skipping — not enough data")
            continue

        closes = list(df["Close"])
        volumes = list(df["Volume"])

        current_price = round(closes[-1], 2)
        ma20 = calculate_ma(closes, CONFIG["ma_period"])
        rsi = calculate_rsi(closes, CONFIG["rsi_period"])
        avg_volume = calculate_avg_volume(volumes[:-1], CONFIG["ma_period"])
        today_volume = volumes[-1]

        if None in [ma20, rsi, avg_volume]:
            print(f"  ⚠ Skipping — could not calculate indicators")
            continue

        volume_spike = today_volume >= (avg_volume * CONFIG["volume_spike_multiplier"])

        print(f"  Price     : ₹{current_price}")
        print(f"  20-Day MA : ₹{ma20}")
        print(f"  RSI       : {rsi}")
        print(f"  Vol Spike : {'YES ✅' if volume_spike else 'NO ❌'}")

        # Check all 3 conditions
        above_ma = current_price > ma20
        rsi_ok = CONFIG["rsi_min"] <= rsi <= CONFIG["rsi_max"]

        if above_ma and rsi_ok and volume_spike:
            score = (current_price - ma20) / ma20 * 100  # % above MA
            candidates.append({
                "symbol": symbol,
                "price": current_price,
                "ma20": ma20,
                "rsi": rsi,
                "score": round(score, 2),
            })
            print(f"  ✅ CANDIDATE — Score: {score:.2f}%")
        else:
            reasons = []
            if not above_ma:
                reasons.append("Price below MA")
            if not rsi_ok:
                reasons.append(f"RSI {rsi} out of range")
            if not volume_spike:
                reasons.append("No volume spike")
            print(f"  ❌ Skipped — {', '.join(reasons)}")

    if not candidates:
        print("\n[SCAN] No candidates found this week. No trade.")
        return None

    # Pick the stock with the highest score
    best = sorted(candidates, key=lambda x: x["score"], reverse=True)[0]
    print(f"\n[SCAN] Best Candidate: {best['symbol']} (Score: {best['score']}%)")
    return best
