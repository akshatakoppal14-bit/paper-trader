# ============================================================
# data_feed.py — Fetches stock data from Yahoo Finance (free)
# ============================================================

import yfinance as yf
import pandas as pd


def get_stock_data(symbol, period="60d", interval="1d"):
    """
    Fetch historical daily data for a stock.
    Returns a DataFrame with Open, High, Low, Close, Volume columns.
    """
    try:
        ticker = yf.Ticker(symbol)
        df = ticker.history(period=period, interval=interval)
        if df.empty:
            print(f"[DATA] No data found for {symbol}")
            return None
        return df
    except Exception as e:
        print(f"[DATA] Error fetching {symbol}: {e}")
        return None


def get_current_price(symbol):
    """
    Get the latest closing price for a stock.
    """
    try:
        ticker = yf.Ticker(symbol)
        df = ticker.history(period="2d", interval="1d")
        if df.empty:
            return None
        return round(df["Close"].iloc[-1], 2)
    except Exception as e:
        print(f"[DATA] Error getting price for {symbol}: {e}")
        return None


def calculate_rsi(closes, period=14):
    """
    Calculate RSI (Relative Strength Index) from a list of closing prices.
    RSI above 70 = overbought (avoid buying)
    RSI below 30 = oversold
    RSI between 40-60 = neutral zone (ideal for our strategy)
    """
    if len(closes) < period + 1:
        return None

    closes = pd.Series(closes)
    delta = closes.diff()
    gain = delta.where(delta > 0, 0).rolling(window=period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()

    rs = gain / loss
    rsi = 100 - (100 / (1 + rs))
    return round(rsi.iloc[-1], 2)


def calculate_ma(closes, period=20):
    """
    Calculate simple moving average for given period.
    """
    if len(closes) < period:
        return None
    return round(sum(closes[-period:]) / period, 2)


def calculate_avg_volume(volumes, period=20):
    """
    Calculate average volume over the given period.
    """
    if len(volumes) < period:
        return None
    return round(sum(volumes[-period:]) / period, 2)
