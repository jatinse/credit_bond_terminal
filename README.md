# Credit Bond Trading Terminal

Streamlit demo for **NEWDV 3.000% 10-Mar-2028 MTN**, NWD MTN LTD, HKD, ISIN `HK0000707171`.

## Features
- Bond terms, coupon, maturity, currency, seniority, ESG label and day-count convention
- Bid/ask and contributor quotes (LSEG Composite Asia, LSEG Evaluated, Tradeweb)
- REPS valuation fields and historical valuation snapshot
- Benchmark, G, swap, asset-swap, interpolated, OTR, OAS and Z-spreads
- Effective, modified and Macaulay duration; convexity; DV01/PVBP; spread duration/convexity; average life
- Yield shock sensitivity grid
- Issuer debt maturity table and chart
- Comparable bond table
- Editable BUY/SELL ticket, source, clean price, face amount, trade/settlement dates and accrued-interest input
- Clean consideration, accrued interest and dirty settlement calculation

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```
Open `http://localhost:8501`.

## Deploy to Streamlit Community Cloud
1. Upload the ZIP contents to a GitHub repository.
2. In Streamlit Community Cloud choose **New app**.
3. Select the repository, branch and `app.py`.
4. Deploy.

## Data caveat
Values are manually transcribed from the screenshots and represent a historical snapshot, not live market data. Unreadable maturity/comparable fields are left blank rather than invented. The app has no connection to LSEG, Tradeweb, Bloomberg, dealers or an order-management system.
