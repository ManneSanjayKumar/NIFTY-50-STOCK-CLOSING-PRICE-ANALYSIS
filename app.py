import yfinance as yf
import matplotlib.pyplot as plt

# NIFTY 50 stock symbols
stocks = [
    "RELIANCE.NS","TCS.NS","HDFCBANK.NS","ICICIBANK.NS","INFY.NS","HINDUNILVR.NS","ITC.NS","SBIN.NS","BHARTIARTL.NS","BAJFINANCE.NS",
    "MARUTI.NS","LT.NS","AXISBANK.NS","SUNPHARMA.NS","NTPC.NS","POWERGRID.NS","ULTRACEMCO.NS","ASIANPAINT.NS","WIPRO.NS","HCLTECH.NS",
    "JSWSTEEL.NS","BAJAJ-AUTO.NS","DIVISLAB.NS","TECHM.NS","CIPLA.NS","INDUSINDBK.NS","GRASIM.NS","SHREECEM.NS","TATACONSUM.NS","EICHERMOT.NS",
    "ADANIGREEN.NS","HDFCLIFE.NS","UPL.NS","TATAPOWER.NS","BAJAJFINSV.NS","ADANIPORTS.NS","COALINDIA.NS","IOC.NS","ONGC.NS","BPCL.NS",
    "GAIL.NS","RECLTD.NS","NMDC.NS","HINDALCO.NS","VEDL.NS","JSWENERGY.NS","BEL.NS"
]
# "TATAMETALI.NS","MOTHERSUMI.NS",,"MM.NS"
# Fetch last 30 days closing prices
data = yf.download(stocks, period="30d")['Close']

# Show last 30 days
print("📈 Last 30 Days Closing Prices:")
print(data.tail(30))

# Show today's close
today_close = data.iloc[-1]
print("\n📌 Today's Closing Prices:")
print(today_close)

# Plot all NIFTY 50 closing prices
data.plot(figsize=(15,7), legend=True, title="NIFTY 50 Last 30 Days Closing Prices")
plt.xlabel("Date")
plt.ylabel("Price (INR)")
plt.grid(True)
plt.show()











# C:\Users\sanjay\AppData\Local\Programs\Python\Python312\python.exe c:\Users\sanjay\OneDrive\Desktop\Stocks_price_analysis\app.py
