# 📊 Sector Rotation Prediction Engine


A calm, rule-based investing assistant that converts  
**macro data → sector selection → stock-level actions**.

This app is built for **monthly / positional decision-making**, not intraday trading.

---

## What This App Does

1. Reads sector-level macro data 
2. Ranks sectors and selects the **Top 3**
3. Picks **2 stocks per sector**
4. Converts technical signals into **clear action instructions** such as:
    - Buy little
    - Accumulate more
    - Hold / wait
    - Avoid or sell on rallies

No charts. No noise. Just decisions.

---

## Core Logic (High Level)

- **Macro filter**: Sector momentum
- **Sector filter**: Only strongest sectors considered
- **Stock ranking**: Relative strength vs 50-day average
- **Output**: Human-readable action guidance instead of raw numbers

---

---

## How to Run

## 1. Create and activate virtual environment
   python -m venv venv
   source venv/bin/activate

## 2. Install dependencies
   pip install -r requirements.txt

## 3. Run the app
   streamlit run app.py


---

## Monthly Workflow

1. Update `iip_latest.csv` with latest data
2. Run the app
3. Review top sectors and stock actions
4. Execute trades manually

---

## Design Philosophy

- Slow decisions > fast reactions
- Rules > emotions
- Explainability > prediction

This tool is meant to **support discipline**, not replace judgment.

---

## Disclaimer

This project is for **personal research and educational purposes only**.  
It does **not** constitute financial advice.

---

## Author

Built as a personal system to practice  
macro-driven, rule-based investing.
