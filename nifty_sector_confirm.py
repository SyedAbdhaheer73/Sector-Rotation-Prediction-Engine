import yfinance as yf

NIFTY_SECTOR_MAP = {
    "Capital Goods": "^CNXINFRA",
    "Chemicals": "^CNXCHEM",
    "Metals": "^CNXMETAL",
    "Pharma": "^CNXPHARMA",
    "FMCG": "^CNXFMCG",
    "Auto": "^CNXAUTO",
    "IT": "^CNXIT",
    "Energy": "^CNXENERGY",
    "Banking": "^CNXBANK"
}


def confirm_sector(sector):
    symbol = NIFTY_SECTOR_MAP.get(sector)
    if symbol is None:
        return False

    df = yf.download(symbol, period="6mo", progress=False)

    if df.empty or "Close" not in df:
        return False

    close = float(df["Close"].iloc[-1])
    sma50_series = df["Close"].rolling(50).mean()

    if sma50_series.isna().all():
        return False

    sma50 = float(sma50_series.iloc[-1])

    return close > sma50
