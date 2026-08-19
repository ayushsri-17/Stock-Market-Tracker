# 📈 Real-Time Stock Market Alert System & Live Dashboard

An automated end-to-end stock monitoring pipeline that tracks NSE stock prices in real-time, logs price histories, triggers automated HTML email notifications on threshold breaches, and visualizes live market trends in Power BI.

---

## 🚀 Key Features

- **Live Market Data Ingestion:** Fetches real-time price data for major NSE stocks (Reliance, TCS, Infosys, HDFC Bank) using Yahoo Finance API (`yfinance`).
- **Automated Threshold Monitoring:** Checks real-time prices against user-defined Buy/Sell limits.
- **Smart HTML Email Alerts:** Dispatches formatted email alerts via SMTP (`smtplib`) instantly when buy/sell opportunities are detected.
- **Continuous Logging:** Appends live price snapshots with timestamps to `price_history.csv` for data persistence.
- **Interactive Power BI Dashboard:** Reads live price logs to visualize price trends, calculate KPIs (Latest Price, AOV), and monitor live alert status across stocks.
- **Hands-Free Automation:** Runs on a scheduled background worker (`schedule`) every 30 minutes without manual intervention.

---

## 🛠️ Tech Stack & Architecture

- **Language:** Python 3.x
- **Libraries:** `yfinance`, `pandas`, `schedule`, `smtplib`, `email`
- **Visualization:** Microsoft Power BI (DAX, Power Query, Dynamic Visuals)
- **Data Pipeline:** `Yahoo Finance API` ➔ `Python Engine` ➔ `price_history.csv` ➔ `Power BI Dashboard` & `Email Alerts`

```
┌──────────────────────┐
│  Yahoo Finance API   │
└──────────┬───────────┘
           │ (Real-time prices)
           ▼
┌──────────────────────────────────────────────┐
│           Python Automation Engine           │
│  • Compares prices vs Buy/Sell thresholds    │
│  • Logs data to CSV                          │
└──────────┬───────────────────────────┬───────┘
           │                           │
           │ (On Threshold Breach)      │ (Continuous logging)
           ▼                           ▼
┌──────────────────────┐    ┌──────────────────────┐
│  HTML Email Alerts   │    │  price_history.csv   │
│     (Gmail SMTP)     │    └──────────┬───────────┘
└──────────────────────┘               │
                                       ▼
                            ┌──────────────────────┐
                            │ Power BI Dashboard   │
                            │ • Live KPI Cards     │
                            │ • Stock Price Trends │
                            │ • Monitor Matrix     │
                            └──────────────────────┘
```

---

## 📂 Project Structure

```
📁 Stock Market Tracker/
├── 📄 alert_system.py       # Core engine: data fetcher, threshold checker, mailer & scheduler
├── 📄 config.py             # Configuration file: credentials, target stocks & threshold settings
├── 📄 price_history.csv     # Auto-generated historical log for dashboard integration
└── 📄 README.md             # Project documentation & setup guide
```

---

## ⚙️ Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/ayushsri-17/stock-market-alert-system.git
cd stock-market-alert-system
```

### 2. Install Dependencies
```bash
pip install yfinance pandas schedule
```

### 3. Configure Email & Stock Targets
Open `config.py` and update your settings:
```python
# Email Configuration
SENDER_EMAIL = "your_email@gmail.com"
SENDER_PASSWORD = "your_16_digit_app_password"
RECEIVER_EMAIL = "your_email@gmail.com"

# Stock Targets (NSE Symbols)
STOCKS = {
    "RELIANCE.NS": {"name": "Reliance Industries", "buy_below": 2800, "sell_above": 3100},
    "TCS.NS":      {"name": "TCS",                 "buy_below": 3500, "sell_above": 4000},
    "INFY.NS":     {"name": "Infosys",             "buy_below": 1600, "sell_above": 1900},
    "HDFCBANK.NS": {"name": "HDFC Bank",           "buy_below": 1600, "sell_above": 1900}
}

CHECK_INTERVAL_MINUTES = 30
```

> **Note:** Generate a Google App Password via [Google Account Security](https://myaccount.google.com/security) (under 2-Step Verification) for secure SMTP transmission.

---

## 🚦 Running the System

Start the automated monitoring service:
```bash
python alert_system.py
```

---

## 📊 Power BI Dashboard Setup

1. Open **Power BI Desktop**.
2. Click **Get Data** ➔ **Text/CSV** ➔ Select `price_history.csv`.
3. Load the dataset and set up:
   - **KPI Cards:** Latest price for each monitored stock.
   - **Line Chart:** `Time` (X-axis) vs `CurrentPrice` (Y-axis) split by `CompanyName` (Legend).
   - **Status Table:** Detailed view of current prices, threshold benchmarks, and active alert statuses.

---

## 👤 Author

**Ayush Srivastav**  
- **LinkedIn:** [linkedin.com/in/ayushsrivastav17](https://www.linkedin.com/in/ayushsrivastav17/)  
- **GitHub:** [github.com/ayushsri-17](https://github.com/ayushsri-17/)
