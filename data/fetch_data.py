import yfinance as yf

def fetch_stock_data(ticker="AAPL"):
    stock = yf.download(ticker, period="1y")
    return stock["Close"]
