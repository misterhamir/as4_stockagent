import yfinance as yf
import talib
import numpy as np


def fetch_ohlcv(ticker: str, period: str = "3mo") -> dict:
    stock = yf.Ticker(ticker)
    df = stock.history(period=period)

    if df.empty:
        raise ValueError(f"No price data found for ticker: {ticker}")

    current_price = df["Close"].iloc[-1]
    ref_price = df["Close"].iloc[-5] if len(df) >= 5 else df["Close"].iloc[0]
    price_change_5d_pct = ((current_price - ref_price) / ref_price) * 100

    # Compute technical indicators using ta-lib
    close = df["Close"].values.astype(float)
    high = df["High"].values.astype(float)
    low = df["Low"].values.astype(float)

    # RSI (14-period)
    rsi_values = talib.RSI(close, timeperiod=14)
    current_rsi = float(rsi_values[-1]) if not np.isnan(rsi_values[-1]) else 50.0

    # ATR (14-period)
    atr_values = talib.ATR(high, low, close, timeperiod=14)
    current_atr = float(atr_values[-1]) if not np.isnan(atr_values[-1]) else 0.0

    return {
        "ticker": ticker,
        "current_price": round(current_price, 2),
        "price_change_5d_pct": round(price_change_5d_pct, 2),
        "volume_avg": int(df["Volume"].mean()),
        "high_period": round(df["High"].max(), 2),
        "low_period": round(df["Low"].min(), 2),
        "recent_data": df.tail(10)[["Open", "High", "Low", "Close", "Volume"]].to_string(),
        # Technical indicators
        "rsi_14": round(current_rsi, 2),
        "atr_14": round(current_atr, 2),
    }