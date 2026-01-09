import yfinance as yf
import math

SECTOR_UNIVERSE = {
    "Capital Goods": ["LT.NS", "SIEMENS.NS", "ABB.NS", "BHEL.NS"],
    "Chemicals": ["SRF.NS", "DEEPAKNTR.NS", "AARTIIND.NS"],
    "Metals": ["TATASTEEL.NS", "JSWSTEEL.NS", "HINDALCO.NS"]
}

def pick_stocks(sector):
    tickers = SECTOR_UNIVERSE.get(sector, [])
    results = []

    for ticker in tickers:
        try:
            df = yf.download(ticker, period="6mo", progress=False)

            if df is None or df.empty:
                continue

            close = float(df["Close"].iloc[-1])

            sma_series = df["Close"].rolling(50).mean()
            sma_val = sma_series.iloc[-1]

            if sma_val is None or math.isnan(sma_val):
                continue

            sma50 = float(sma_val)

            # ✅ BALANCED LOGIC (NO FILTERING OUT)
            strength = close / sma50
            results.append((ticker.replace(".NS", ""), strength))

        except Exception:
            continue

    # Rank by relative strength
    results.sort(key=lambda x: x[1], reverse=True)

    # Always return top 2
    return results[:2]
