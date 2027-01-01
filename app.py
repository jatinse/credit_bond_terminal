
import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from datetime import date

st.set_page_config(page_title="Credit Bond Trading Terminal", page_icon="📈", layout="wide")
st.title("Credit Bond Trading Terminal")
st.caption("NEWDV 3.000% 10-Mar-2028 MTN · NWD MTN LTD · HKD · ISIN HK0000707171")
st.info("Snapshot-based demo built from your screenshots. It is not connected to live LSEG, Tradeweb, Bloomberg or dealer feeds.")

# Screenshot reference data
quotes = pd.DataFrame([
 ["LSEG Composite Asia","05:49",89.583,13.1367,92.083,10.5112],
 ["LSEG Evaluated","05:49",89.583,13.1367,92.083,10.5112],
 ["Tradeweb","Dec-26",89.491,13.2030,91.040,11.5620]],
 columns=["Contributor","Time","Bid","Bid yield (%)","Ask","Ask yield (%)"])
terms = pd.DataFrame([
 ["Issuer / obligor","New World Development Company Limited","Domicile","Hong Kong"],
 ["Instrument","Note / MTN","ISIN","HK0000707171"],
 ["Coupon","3.000% fixed","Frequency","Annual"],
 ["Issue date","10-Mar-2021","Maturity","10-Mar-2028"],
 ["Principal / coupon currency","HKD / HKD","Day count","Actual/365 Fixed"],
 ["Settlement","Trade date + 3 business days","Rank","Senior unsecured"],
 ["ESG type","Self-labelled Green Bond","Prospectus","No (per screenshot)"],
 ["Amount outstanding","HKD 550,000,000","Issuer domicile","British Virgin Islands"]],
 columns=["Field","Value","Field ","Value "])
spreads = pd.DataFrame([
 ["Benchmark spread",985.0074,"bp"],["G-spread",961.2354,"bp"],
 ["Swap spread",905.0880,"bp"],["Asset swap spread",792.9735,"bp"],
 ["REPS interpolated spread",916.6,"bp"],["REPS OTR spread",925.2,"bp"],
 ["OAS (historical snapshot)",932.8,"bp"],["Z-spread (calculator snapshot)",759.0,"bp"]],
 columns=["Measure","Value","Unit"])
risk = pd.DataFrame([
 ["Effective duration",1.008,"years"],["Modified duration",1.078,"years"],
 ["Macaulay duration",1.146,"years"],["Effective convexity",0.0169,"model convention"],
 ["Convexity",0.0170,"model convention"],["DV01 / PVBP",0.0099,"HKD per HKD 100 par"],
 ["Spread duration",1.008,"years"],["Spread convexity",0.0169,"model convention"],
 ["Average life",1.17,"years"]],
 columns=["Measure","Value","Unit"])
maturities = pd.DataFrame([
 ["2027",1,1114042810,1568500000],["2028",2,2328788795,3687000000],
 ["2029",3,6214417205,9050375000],["2030",None,None,None],
 ["2031",None,None,None],["2034",None,None,None],["2049",None,None,None],["2051",None,None,None]],
 columns=["Maturity","Issues","Outstanding (HKD)","Issued (HKD)"])
comparables = pd.DataFrame([
 ["MTR Corporation",4.25,"30-May-2027","HK001021226",100.019,4.0957,69.382],
 ["HKCG Finance Ltd",2.84,"15-Nov-2027","HK0000735300",98.934,4.1556,76.704],
 ["Swire Properties",2.55,"02-Apr-2030","HK0000596020",93.665,None,None],
 ["Swire Properties",2.55,"14-Apr-2030","HK0000596301",93.585,None,None],
 ["Swire Properties",2.45,"22-Jun-2028","HK0000611902",97.254,4.5733,87.178],
 ["HLP Finance Ltd",3.01,"26-Feb-2027","XS2129054347",99.816,4.3029,89.297],
 ["HLP Finance Ltd",2.28,"05-Feb-2027","XS2125090464",99.794,None,None],
 ["Hysan MTN Ltd",3.05,"10-Jun-2029","HK0000508769",95.538,5.1189,145.678]],
 columns=["Issuer","Coupon (%)","Maturity","ISIN / ID","Bid","Bid yield (%)","G-spread (bp)"])

# Sidebar ticket controls
st.sidebar.header("Trade ticket")
direction = st.sidebar.radio("Direction",["BUY","SELL"],horizontal=True)
source = st.sidebar.selectbox("Pricing source",["LSEG Composite","LSEG Evaluated","Tradeweb","Manual"])
source_price = {"LSEG Composite":90.833,"LSEG Evaluated":90.833,"Tradeweb":90.2655,"Manual":90.833}[source]
clean = st.sidebar.number_input("Clean price (% par)",0.0,200.0,float(source_price),step=0.001,format="%.6f")
face = st.sidebar.number_input("Face amount (HKD)",1000.0,1_000_000_000_000.0,1_000_000.0,step=1_000_000.0,format="%.2f")
trade_date = st.sidebar.date_input("Trade date",date(2027,1,1))
settle_date = st.sidebar.date_input("Settlement date",date(2027,1,6))
override = st.sidebar.checkbox("Override accrued interest to screenshot value",True)
accrued_pct = st.sidebar.number_input("Accrued interest (% par)",0.0,20.0,2.48219178 if override else 2.49041096,step=0.000001,format="%.8f")

clean_cash=face*clean/100
accrued_cash=face*accrued_pct/100
dirty=clean+accrued_pct
dirty_cash=clean_cash+accrued_cash

tabs=st.tabs(["Overview","Quotes & Valuation","Risk & Spreads","Issuer & Comparables","Trade Ticket"])
with tabs[0]:
    st.subheader("Bond snapshot")
    a,b,c,d=st.columns(4)
    a.metric("Bid / Ask","89.583 / 92.083")
    b.metric("Mid","90.833")
    c.metric("Bid / Ask yield","13.1367% / 10.5112%")
    d.metric("Outstanding","HKD 550.0m")
    st.markdown("**Terms and conventions**")
    st.dataframe(terms,use_container_width=True,hide_index=True)
    st.markdown("**Market contributors**")
    st.dataframe(quotes,use_container_width=True,hide_index=True)
    st.caption("Bid/ask spread is 250.0 price points as shown in the REPS screen. Calculator clean price 90.833 produced 11.807230% yield in the supplied screenshot.")
with tabs[1]:
    st.subheader("Quotes and REPS valuation")
    st.dataframe(quotes,use_container_width=True,hide_index=True)
    valuation=pd.DataFrame([
      ["Bid / ask price","89.583000 / 92.083000"],["Bid / ask spread","250.0"],
      ["Priced using","906.0 bp yield spread off 1.17Y / 4.07% interpolated HK IRS (Mar-2028)"],
      ["REPS valuation score","7"],["Pricing source","Refinitiv End of Day Pricing (EJV)"],
      ["Valuation date / settlement","31-Dec-2026 / 06-Jan-2027"],
      ["Accrued interest","2.48219178% (302 days)"],["Calculator mid clean price / yield","90.833 / 11.807230%"]],
      columns=["Field","Snapshot value"])
    st.markdown("**REPS price information**")
    st.dataframe(valuation,use_container_width=True,hide_index=True)
    hist=pd.DataFrame([
      ["Price",89.499,89.305],["Price change",0.084,0.278],["OAS",932.8,870.9],
      ["OAS change",-12.86,None],["YTW",12.733384,12.226773],["YTW change",-0.061188,0.445423],
      ["Price return",0.091,0.304],["Coupon return",0.009,0.305],["Total return",0.100,0.609]],
      columns=["Metric","Previous day","End of month"])
    st.markdown("**Historical valuation**")
    st.dataframe(hist,use_container_width=True,hide_index=True)
with tabs[2]:
    st.subheader("Spread and risk analytics")
    x,y=st.columns(2)
    with x:
        st.markdown("**Spread measures**")
        st.dataframe(spreads,use_container_width=True,hide_index=True)
    with y:
        st.markdown("**Duration, convexity and DV01**")
        st.dataframe(risk,use_container_width=True,hide_index=True)
    st.caption("Metrics are transcribed from the REPS valuation screen. The calculator panel in the screenshot showed a different model output (duration 1.1411y, modified duration 1.0206y, convexity 1.9788, average life 1.1726y); these model outputs are kept distinct from the REPS table.")
    shock=np.array([-100,-50,-25,0,25,50,100],dtype=float)
    dur=1.008; conv=0.0169
    pct=(-dur*shock/10000+0.5*conv*(shock/10000)**2)*100
    sens=pd.DataFrame({"Yield shock (bp)":shock.astype(int),"Approx. price change (%)":pct})
    st.markdown("**Illustrative duration + convexity shock grid**")
    st.dataframe(sens,use_container_width=True,hide_index=True)
    fig=go.Figure(go.Bar(x=sens["Yield shock (bp)"],y=sens["Approx. price change (%)"]))
    fig.update_layout(height=280,margin=dict(l=10,r=10,t=10,b=10),xaxis_title="Yield shock (bp)",yaxis_title="Approx. price change (%)")
    st.plotly_chart(fig,use_container_width=True)
with tabs[3]:
    st.subheader("Issuer debt structure")
    p,q,r=st.columns(3)
    p.metric("Total outstanding","HKD 18.924bn")
    q.metric("Total issued","HKD 26.310bn")
    r.metric("Inactive bonds","15")
    st.dataframe(maturities,use_container_width=True,hide_index=True)
    visible=maturities.dropna(subset=["Outstanding (HKD)"])
    fig=go.Figure(go.Bar(x=visible["Maturity"],y=visible["Outstanding (HKD)"]/1e9))
    fig.update_layout(height=250,margin=dict(l=10,r=10,t=10,b=10),yaxis_title="HKD bn",xaxis_title="Maturity")
    st.plotly_chart(fig,use_container_width=True)
    st.subheader("Related instruments / comparable bonds")
    st.dataframe(comparables,use_container_width=True,hide_index=True)
    st.caption("Only clearly legible maturity-bucket values are populated; unreadable values remain blank rather than being estimated.")
with tabs[4]:
    st.subheader("Trade ticket and settlement")
    a,b,c,d=st.columns(4)
    a.metric("Direction",direction); b.metric("Clean price",f"{clean:.6f}")
    c.metric("Accrued interest",f"{accrued_pct:.8f}%"); d.metric("Dirty price",f"{dirty:.8f}")
    ticket=pd.DataFrame([
      ["Face amount (HKD)",face],["Clean price (% par)",clean],["Clean consideration (HKD)",clean_cash],
      ["Accrued interest (% par)",accrued_pct],["Accrued interest (HKD)",accrued_cash],
      ["Dirty price (% par)",dirty],["Dirty consideration (HKD)",dirty_cash],
      ["Trade date",trade_date.isoformat()],["Settlement date",settle_date.isoformat()],
      ["Cash direction","Payable" if direction=="BUY" else "Receivable"]],
      columns=["Item","Value"])
    st.dataframe(ticket,use_container_width=True,hide_index=True)
    st.metric("Cash settlement",f"HKD {dirty_cash:,.2f}","Payable" if direction=="BUY" else "Receivable")
    st.caption("The default accrued interest reproduces the screenshot's 2.48219178%. Change it in the sidebar to test other accrued amounts. Clean price, accrued interest and dirty consideration recalculate automatically.")

st.divider()
st.caption("Limitations: educational/demo terminal only. No live market-data connection, executable quotes, dealer axes, order routing or trade execution. The YTM shown in the original screenshot is retained as a snapshot reference; this app does not claim to reproduce a production pricing engine. Production deployment requires validated cash-flow schedules, market calendars, curve data, spread conventions and licensed data connectivity.")
