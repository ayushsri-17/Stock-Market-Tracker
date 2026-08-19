# ============================================
# STOCK MARKET ALERT SYSTEM
# Author: Ayush Srivastav
# Description: Monitors NSE stock prices in real-time,
#              logs price history to CSV for Power BI,
#              and sends email alerts on threshold breach
# ============================================

import yfinance as yf
import smtplib
import schedule
import time
import csv
import os
from datetime import datetime
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import config  # Import all settings from config.py

# CSV file to store price history (Power BI reads this)
CSV_FILE = "price_history.csv"


# ============================================
# FUNCTION 1: Setup CSV File
# ============================================
def setup_csv():
    """Creates the CSV file with headers if it doesn't exist"""
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([
                "Date",
                "Time",
                "Symbol",
                "Company Name",
                "Current Price",
                "Buy Threshold",
                "Sell Threshold",
                "Status",
                "Alert Triggered"
            ])
        print(f"  📄 Created {CSV_FILE} for Power BI")


# ============================================
# FUNCTION 2: Log Price to CSV
# ============================================
def log_to_csv(symbol, name, price, buy_below, sell_above, status, alert):
    """Appends a new price record to the CSV file"""
    with open(CSV_FILE, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([
            datetime.now().strftime("%d-%m-%Y"),   # Date
            datetime.now().strftime("%I:%M %p"),   # Time
            symbol,                                 # Stock Symbol
            name,                                   # Company Name
            price,                                  # Current Price
            buy_below,                              # Buy Threshold
            sell_above,                             # Sell Threshold
            status,                                 # Within Range / BUY / SELL
            alert                                   # Yes / No
        ])


# ============================================
# FUNCTION 3: Fetch Live Stock Price
# ============================================
def get_stock_price(symbol):
    """Fetches the current live price of a stock from Yahoo Finance"""
    try:
        stock = yf.Ticker(symbol)
        data = stock.history(period="1d", interval="1m")
        if not data.empty:
            price = round(data['Close'].iloc[-1], 2)
            return price
        else:
            print(f"  No data found for {symbol}")
            return None
    except Exception as e:
        print(f"  Error fetching {symbol}: {e}")
        return None


# ============================================
# FUNCTION 4: Send Email Alert
# ============================================
def send_email(subject, body):
    """Sends an email alert using Gmail SMTP"""
    try:
        msg = MIMEMultipart()
        msg['From'] = config.SENDER_EMAIL
        msg['To'] = config.RECEIVER_EMAIL
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'html'))

        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(config.SENDER_EMAIL, config.SENDER_PASSWORD)
        server.sendmail(config.SENDER_EMAIL, config.RECEIVER_EMAIL, msg.as_string())
        server.quit()

        print(f"  ✅ Email sent: {subject}")

    except Exception as e:
        print(f"  ❌ Email failed: {e}")


# ============================================
# FUNCTION 5: Build Email Body
# ============================================
def build_email_body(alert_type, stock_name, symbol, current_price, threshold):
    """Creates a formatted HTML email body"""

    if alert_type == "BUY":
        color = "#2ecc71"
        emoji = "📉"
        action = "BUY OPPORTUNITY"
        message = f"Price has dropped BELOW your buy threshold of ₹{threshold}"
    else:
        color = "#e74c3c"
        emoji = "📈"
        action = "SELL OPPORTUNITY"
        message = f"Price has risen ABOVE your sell threshold of ₹{threshold}"

    body = f"""
    <html>
    <body style="font-family: Arial, sans-serif; padding: 20px;">
        <h2 style="color: {color};">{emoji} Stock Alert — {action}</h2>
        <table style="border-collapse: collapse; width: 100%;">
            <tr style="background-color: #f2f2f2;">
                <td style="padding: 10px; border: 1px solid #ddd;"><b>Stock</b></td>
                <td style="padding: 10px; border: 1px solid #ddd;">{stock_name} ({symbol})</td>
            </tr>
            <tr>
                <td style="padding: 10px; border: 1px solid #ddd;"><b>Current Price</b></td>
                <td style="padding: 10px; border: 1px solid #ddd; color: {color};">
                    <b>₹{current_price}</b>
                </td>
            </tr>
            <tr style="background-color: #f2f2f2;">
                <td style="padding: 10px; border: 1px solid #ddd;"><b>Your Threshold</b></td>
                <td style="padding: 10px; border: 1px solid #ddd;">₹{threshold}</td>
            </tr>
            <tr>
                <td style="padding: 10px; border: 1px solid #ddd;"><b>Alert Time</b></td>
                <td style="padding: 10px; border: 1px solid #ddd;">
                    {datetime.now().strftime("%d %B %Y, %I:%M %p")}
                </td>
            </tr>
            <tr style="background-color: #f2f2f2;">
                <td style="padding: 10px; border: 1px solid #ddd;"><b>Message</b></td>
                <td style="padding: 10px; border: 1px solid #ddd;">{message}</td>
            </tr>
        </table>
        <p style="color: #888; font-size: 12px; margin-top: 20px;">
            This is an automated alert from your Stock Market Tracker system.
        </p>
    </body>
    </html>
    """
    return body


# ============================================
# FUNCTION 6: Check All Stocks
# ============================================
def check_all_stocks():
    """Main function — checks all stocks, logs to CSV, triggers alerts"""

    print(f"\n{'='*50}")
    print(f"  Checking stocks at {datetime.now().strftime('%d-%m-%Y %I:%M %p')}")
    print(f"{'='*50}")

    for symbol, details in config.STOCKS.items():
        name       = details['name']
        buy_below  = details['buy_below']
        sell_above = details['sell_above']

        print(f"\n  📊 {name} ({symbol})")
        current_price = get_stock_price(symbol)

        if current_price is None:
            continue

        print(f"     Current Price : ₹{current_price}")
        print(f"     Buy Below     : ₹{buy_below}")
        print(f"     Sell Above    : ₹{sell_above}")

        # --- Check BUY alert ---
        if current_price <= buy_below:
            print(f"     🟢 BUY ALERT TRIGGERED!")
            log_to_csv(symbol, name, current_price, buy_below, sell_above, "BUY SIGNAL", "Yes")
            subject = f"📉 BUY ALERT: {name} at ₹{current_price}"
            body = build_email_body("BUY", name, symbol, current_price, buy_below)
            send_email(subject, body)

        # --- Check SELL alert ---
        elif current_price >= sell_above:
            print(f"     🔴 SELL ALERT TRIGGERED!")
            log_to_csv(symbol, name, current_price, buy_below, sell_above, "SELL SIGNAL", "Yes")
            subject = f"📈 SELL ALERT: {name} at ₹{current_price}"
            body = build_email_body("SELL", name, symbol, current_price, sell_above)
            send_email(subject, body)

        # --- Within range ---
        else:
            print(f"     ✅ Price within range — no alert needed")
            log_to_csv(symbol, name, current_price, buy_below, sell_above, "Within Range", "No")

    print(f"\n  📄 Price history saved to {CSV_FILE}")
    print(f"  ⏰ Next check in {config.CHECK_INTERVAL_MINUTES} minutes\n")


# ============================================
# MAIN: Run Once + Schedule
# ============================================
if __name__ == "__main__":
    print("\n🚀 Stock Market Alert System Started!")
    print(f"   Monitoring {len(config.STOCKS)} stocks")
    print(f"   Checking every {config.CHECK_INTERVAL_MINUTES} minutes")
    print(f"   Alerts sent to : {config.RECEIVER_EMAIL}")
    print(f"   Data logged to : {CSV_FILE}\n")

    # Create CSV file with headers
    setup_csv()

    # Run immediately on start
    check_all_stocks()

    # Schedule to run every X minutes
    schedule.every(config.CHECK_INTERVAL_MINUTES).minutes.do(check_all_stocks)

    print(f"⏰ Scheduler running — press Ctrl+C to stop\n")

    while True:
        schedule.run_pending()
        time.sleep(1)