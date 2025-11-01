import yfinance as yf
import matplotlib.pyplot as plt
import warnings

# Suppress warnings
warnings.simplefilter(action='ignore', category=FutureWarning)

# NIFTY 50 stock symbols
stocks = [
    "RELIANCE.NS","TCS.NS","HDFCBANK.NS","ICICIBANK.NS","INFY.NS","HINDUNILVR.NS","ITC.NS","SBIN.NS","BHARTIARTL.NS","BAJFINANCE.NS",
    "MARUTI.NS","LT.NS","AXISBANK.NS","SUNPHARMA.NS","NTPC.NS","POWERGRID.NS","ULTRACEMCO.NS","ASIANPAINT.NS","WIPRO.NS","HCLTECH.NS",
    "JSWSTEEL.NS","BAJAJ-AUTO.NS","DIVISLAB.NS","TECHM.NS","CIPLA.NS","INDUSINDBK.NS","GRASIM.NS","SHREECEM.NS","TATACONSUM.NS","EICHERMOT.NS",
    "ADANIGREEN.NS","HDFCLIFE.NS","UPL.NS","TATAPOWER.NS","BAJAJFINSV.NS","ADANIPORTS.NS","COALINDIA.NS","IOC.NS","ONGC.NS","BPCL.NS",
    "GAIL.NS","RECLTD.NS","NMDC.NS","HINDALCO.NS","VEDL.NS","JSWENERGY.NS","BEL.NS"
]

# Fetch last 30 days closing prices
data = yf.download(stocks, period="30d", auto_adjust=False)['Close']

# Remove stocks with all missing data (failed downloads)
data = data.dropna(axis=1, how='all')

# Show last 30 days
print("📈 Last 30 Days Closing Prices:")
print(data.tail(30))

# Show today's close sorted descending
today_close = data.iloc[-1].sort_values(ascending=False)
print("\n📌 Today's Closing Prices:")
print(today_close)

# -------------------------
# Dynamic stock plot
# -------------------------
stock_to_plot = input("Enter the stock symbol to plot (e.g., RELIANCE.NS): ").upper()

if stock_to_plot in data.columns:
    plt.figure(figsize=(10,5))
    plt.plot(data.index, data[stock_to_plot], marker='o')
    plt.title(f"{stock_to_plot} - Last 30 Days Closing Prices")
    plt.xlabel("Date")
    plt.ylabel("Price (INR)")
    plt.grid(True)
    plt.show()
else:
    print(f"❌ Stock symbol {stock_to_plot} not found in the available data.")
