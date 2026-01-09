def rank_sectors(iip_df):
    iip_df = iip_df.dropna()

    return (
        iip_df[["Sector", "IIP_Index"]]
        .sort_values("IIP_Index", ascending=False)
        .head(3)
        .values.tolist()
    )
