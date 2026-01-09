import pandas as pd
import os

IIP_FILE = "iip_latest.csv"

def fetch_iip():
    if not os.path.exists(IIP_FILE):
        raise RuntimeError(
            "iip_latest.csv not found. Place latest MOSPI IIP CSV here."
        )

    df = pd.read_csv(IIP_FILE)

    df["IIP_Index"] = pd.to_numeric(df["IIP_Index"], errors="coerce")
    df = df.dropna()

    return df
