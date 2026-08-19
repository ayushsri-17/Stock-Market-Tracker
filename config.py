# ============================================
# STOCK ALERT SYSTEM - Configuration File
# ============================================

# --- EMAIL SETTINGS ---
SENDER_EMAIL = "srivastavaayush085@gmail.com"       # Your Gmail
SENDER_PASSWORD = "mhue xbnv rbec wjka"        # Gmail App Password (16 digits, no spaces)
RECEIVER_EMAIL = "ayushsri178@gmail.com"      # Who receives the alert

# --- STOCKS TO MONITOR ---
# Format: "SYMBOL.NS" for NSE India stocks
STOCKS = {
    "RELIANCE.NS": {
        "name": "Reliance Industries",
        "buy_below": 2800,        # Alert if price drops below this
        "sell_above": 3100        # Alert if price rises above this
    },
    "TCS.NS": {
        "name": "TCS",
        "buy_below": 3500,
        "sell_above": 4000
    },
    "INFY.NS": {
        "name": "Infosys",
        "buy_below": 1600,
        "sell_above": 1900
    },
    "HDFCBANK.NS": {
        "name": "HDFC Bank",
        "buy_below": 1600,
        "sell_above": 1900
    }
}

# --- SCHEDULE SETTINGS ---
CHECK_INTERVAL_MINUTES = 30    # Check prices every 30 minutes
