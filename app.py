import streamlit as st

from iip_fetch import fetch_iip
from sector_rank import rank_sectors
from stock_picker import pick_stocks

st.set_page_config(page_title="Sector Rotation Engine", layout="wide")

st.title("📊 Sector Rotation Prediction Engine")
st.write("Click & Beat the market, made with ❤️by Syed Abdhaheer")

if st.button("Get Analysis"):
    with st.spinner("Fetching important data & market data..."):
        iip_df = fetch_iip()
        top_sectors = rank_sectors(iip_df)

    st.subheader("Top 3 Sectors")
    st.table(
        [{"Sector": s[0], "Index": s[1]} for s in top_sectors]
    )

    st.subheader("Stock Suggestions")

    for sector, iip_val in top_sectors:
        st.markdown(f"### 📌 {sector}")

        stocks = pick_stocks(sector)

        if isinstance(stocks, list) and len(stocks) > 0:
            for stock, score in stocks:
                if score >= 1.08:
                    action = "Buy aggressively (strong leader, momentum confirmed)"
                elif score >= 1.03:
                    action = "Accumulate on dips (trend positive)"
                elif score >= 0.98:
                    action = "Buy small / starter position (early or sideways)"
                elif score >= 0.94:
                    action = "Hold / wait for confirmation"
                else:
                    action = "Avoid or sell on rallies (weak momentum)"

                st.write(f"- {stock} → {action}")


        else:
            st.info("No stocks fetched for this sector")
