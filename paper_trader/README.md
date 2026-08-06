# 📈 Paper Trader Bot

An automated **paper trading bot** for Indian stock markets built in Python.
Scans Nifty 50 stocks every Monday, picks the best swing trade candidate based on technical indicators, tracks the trade through the week, and sends alerts via Telegram.

> ⚠️ This is a paper trading bot — no real money is involved. Built for learning and strategy validation before going live.

---

## 🚀 Features

- **Automated Stock Scanner** — Scans Nifty 50 every Monday morning
- **Technical Analysis** — Entry signals based on 20-Day MA, RSI, and Volume spike
- **Risk Management** — 2% stop loss and 4% target baked in (2:1 reward-to-risk ratio)
- **Paper Trade Engine** — Simulates trade execution without real money
- **Excel Logging** — All trades logged to a local `.xlsx` file with running P&L
- **Telegram Alerts** — Real-time notifications on trade open, close, and weekly report
- **Windows Task Scheduler** — Fully automated, runs Mon–Fri at 9:30 AM IST

---

## 🧠 Strategy Logic

| Condition | Rule |
|-----------|------|
| Trend | Price must be **above 20-Day Moving Average** |
| Momentum | RSI must be **between 40 and 60** (neutral zone) |
| Volume | Today's volume must be **1.5x the 20-day average** |
| Stop Loss | **2% below entry price** |
| Target | **4% above entry price** |
| Exit | Friday 3:15 PM IST if neither SL nor target is hit |

**Why 2:1 reward-to-risk?**
Even with a 50% win rate, the strategy is profitable:
- 5 wins × ₹400 = ₹2,000
- 5 losses × ₹200 = ₹1,000
- Net = **+₹1,000** per 10 trades

---

## 📁 Project Structure

```
paper_trader/
├── main.py              # Master file — run this daily
├── config.py            # All settings (API keys, strategy params) — NOT pushed to GitHub
├── data_feed.py         # Fetches live data via yfinance (free)
├── scanner.py           # Scans watchlist, scores and picks best stock
├── strategy.py          # Calculates entry, stop loss, target, quantity
├── paper_engine.py      # Simulates trade open/close, tracks state
├── excel_logger.py      # Logs all trades to Excel with running corpus
├── telegram_notify.py   # Sends Telegram alerts via Bot API
├── test_excel.py        # Test script for Excel logging
├── test_scheduler.py    # Test script for full system verification
└── README.md
```

---

## ⚙️ Setup Instructions

### 1. Prerequisites
- Python 3.10+
- VS Code (recommended)
- Telegram account

### 2. Install Dependencies
```bash
pip install yfinance pandas openpyxl gspread oauth2client requests pytz schedule
```

### 3. Configure the Bot
Create a `config.py` file in the project root (not pushed to GitHub for security):

```python
CONFIG = {
    "starting_corpus": 10000,
    "invest_amount": 10000,
    "ma_period": 20,
    "rsi_period": 14,
    "rsi_min": 40,
    "rsi_max": 60,
    "stop_loss_pct": 0.02,
    "target_pct": 0.04,
    "volume_spike_multiplier": 1.5,
    "watchlist": [
        "RELIANCE.NS", "TCS.NS", "HDFCBANK.NS", ...
    ],
    "excel_file": "paper_trading_ledger.xlsx",
    "telegram_token": "YOUR_BOT_TOKEN",
    "telegram_chat_id": "YOUR_CHAT_ID",
    "entry_time": "09:30",
    "exit_time": "15:15",
}
```

### 4. Set Up Telegram Bot
1. Open Telegram → search **BotFather**
2. Type `/newbot` and follow instructions
3. Copy the token into `config.py`
4. Send a message to your bot → get Chat ID from:
```
https://api.telegram.org/botYOUR_TOKEN/getUpdates
```

### 5. Test the Setup
```bash
python test_scheduler.py
```
Check your Telegram — you should receive a test message.

### 6. Run the Bot
```bash
python main.py
```

### 7. Automate with Windows Task Scheduler
- Program: `C:\Path\To\python.exe`
- Arguments: `main.py`
- Start in: `C:\Path\To\paper_trader`
- Schedule: Mon–Fri at 9:30 AM

---

## 📊 How It Works — Weekly Flow

```
Monday 9:30 AM
    └── Scans all Nifty 50 stocks
    └── Picks best candidate (MA + RSI + Volume)
    └── Opens virtual trade
    └── Sends Telegram alert 📲

Tuesday to Thursday 9:30 AM
    └── Checks if Stop Loss hit → exits and logs
    └── Checks if Target hit → exits and logs
    └── Sends Telegram alert if trade closed 📲

Friday 3:15 PM
    └── Force exits any open trade at market price
    └── Logs trade to Excel
    └── Sends weekly P&L report on Telegram 📲
```

---

## 📈 Sample Telegram Alert

```
📊 Paper Trader — Trade Opened

🔵 Symbol    : TCS.NS
💰 Entry     : ₹3850
🛑 Stop Loss : ₹3773 (-2%)
🎯 Target    : ₹4004 (+4%)
📦 Quantity  : 2 shares
💵 Invested  : ₹7700
📉 20-Day MA : ₹3780
📈 RSI       : 52.3

⚠️ This is a PAPER trade. No real money involved.
```

---

## 🗺️ Roadmap

- [x] Paper trading engine
- [x] Telegram notifications
- [x] Excel logging
- [x] Windows Task Scheduler automation
- [ ] Backtesting against 2 years of historical data
- [ ] Web dashboard for trade history
- [ ] Live trading via Zerodha Kite Connect API
- [ ] Options strategy (Iron Condor) integration

---

## ⚠️ Disclaimer

This project is for **educational and paper trading purposes only**.
It is not financial advice. Past performance of any strategy does not guarantee future results.
Always do your own research before investing real money.

---

## 🛠️ Built With

- [Python](https://python.org)
- [yfinance](https://github.com/ranaroussi/yfinance) — Free market data
- [pandas](https://pandas.pydata.org) — Data analysis
- [Telegram Bot API](https://core.telegram.org/bots/api) — Notifications
- [openpyxl](https://openpyxl.readthedocs.io) — Excel logging

---

*Built as part of a personal algo trading learning journey 🚀*