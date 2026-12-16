from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from src.config import CLEAN_PARQUET
from src.analytics.core import kpis, monthly, orders, revenue_decomposition, rfm, cohorts, pareto, products, countries, anomalies, forecast, statistical_tests

st.set_page_config(page_title="Commerce360",page_icon="◈",layout="wide",initial_sidebar_state="expanded")
st.markdown("""<style>:root{--ink:#0B1F33;--blue:#247BA0;--teal:#2A9D8F;--gold:#E9C46A}.stApp{background:#F5F7FA}.block-container{padding-top:1.2rem}.hero{padding:1.25rem 1.5rem;border-radius:18px;background:linear-gradient(120deg,#081C2C,#123B55);color:white;margin-bottom:1rem}.hero h1{margin:0;font-size:2.1rem}.hero p{opacity:.78;margin:.25rem 0 0}.card{background:white;padding:1rem 1.1rem;border:1px solid #E4EAF0;border-radius:14px;box-shadow:0 4px 14px rgba(11,31,51,.05)}[data-testid="stMetric"]{background:white;padding:14px;border:1px solid #E4EAF0;border-radius:14px}</style>""",unsafe_allow_html=True)

@st.cache_data(show_spinner="Loading the analytics model…")
def load():
    x=pd.read_parquet(CLEAN_PARQUET); x.invoice_date=pd.to_datetime(x.invoice_date); return x

raw=load(); st.sidebar.markdown("## ◈ Commerce360")
page=st.sidebar.radio("Command center",["Executive Overview","Revenue Analysis","Customer Intelligence","RFM Segmentation","Cohort & Retention","Product Intelligence","Geographic Analysis","Time & Seasonality","Anomalies","Forecasting","Business Insights"])
date=st.sidebar.date_input("Date range",(raw.invoice_date.min().date(),raw.invoice_date.max().date()),min_value=raw.invoice_date.min().date(),max_value=raw.invoice_date.max().date())
countries_filter=st.sidebar.multiselect("Countries",sorted(raw.country.unique()),placeholder="All markets")
x=raw[(raw.invoice_date.dt.date>=date[0])&(raw.invoice_date.dt.date<=date[-1])]; x=x[x.country.isin(countries_filter)] if countries_filter else x
if x.empty: st.warning("No transactions match these filters."); st.stop()
st.markdown(f'<div class="hero"><h1>{page}</h1><p>Management view · {date[0]:%d %b %Y} to {date[-1]:%d %b %Y} · {len(x):,} invoice lines</p></div>',unsafe_allow_html=True)

def money(v): return f"£{v/1e6:.2f}M" if abs(v)>=1e6 else f"£{v/1e3:.1f}K"
def cards():
    q=kpis(x); cols=st.columns(6); vals=[("Revenue",money(q["revenue"])),("Orders",f'{q["orders"]:,}'),("Customers",f'{q["customers"]:,}'),("AOV",f'£{q["aov"]:,.2f}'),("Repeat rate",f'{q["repeat_rate"]:.1%}'),("Items sold",f'{q["items"]:,.0f}')]
    for c,(a,b) in zip(cols,vals): c.metric(a,b)

m=monthly(x); theme=["#247BA0","#E9C46A","#2A9D8F","#E76F51","#6C63FF"]
if page=="Executive Overview":
    cards(); st.plotly_chart(px.line(m,x="month",y=["revenue","rolling_3m"],title="Monthly revenue and 3-month trend",color_discrete_sequence=theme),use_container_width=True)
    a,b=st.columns(2); o=orders(x); o["month"]=o.invoice_date.dt.to_period("M").dt.to_timestamp(); a.plotly_chart(px.area(o.groupby(["month","customer_type"],as_index=False).revenue.sum(),x="month",y="revenue",color="customer_type",title="New vs returning revenue",color_discrete_sequence=theme),use_container_width=True); p=products(x).nlargest(10,"revenue"); b.plotly_chart(px.bar(p.sort_values("revenue"),x="revenue",y="description",orientation="h",title="Top products",color_discrete_sequence=theme),use_container_width=True)
elif page=="Revenue Analysis":
    cards(); st.plotly_chart(px.line(m,x="month",y="revenue",markers=True,title="How is revenue performing over time?",color_discrete_sequence=theme),use_container_width=True); dec=revenue_decomposition(m); st.plotly_chart(px.bar(dec.tail(12).melt(id_vars="month",value_vars=["order_volume","aov_change","interaction"]),x="month",y="value",color="variable",title="What drove each monthly revenue change?",color_discrete_sequence=theme),use_container_width=True)
elif page=="Customer Intelligence":
    o=orders(x); o["month"]=o.invoice_date.dt.to_period("M").dt.to_timestamp(); a,b=st.columns(2); a.plotly_chart(px.bar(o.groupby(["month","customer_type"],as_index=False).customer_id.nunique(),x="month",y="customer_id",color="customer_type",title="Active customers by lifecycle",color_discrete_sequence=theme),use_container_width=True); p=pareto(x); b.plotly_chart(px.line(p,x="customer_pct",y="revenue_pct",title="How concentrated is customer revenue?",color_discrete_sequence=theme),use_container_width=True); st.dataframe(p.head(20),use_container_width=True)
elif page=="RFM Segmentation":
    r=rfm(x); s=r.groupby("segment",as_index=False).agg(customers=("customer_id","nunique"),revenue=("monetary","sum")); a,b=st.columns(2); a.plotly_chart(px.bar(s.sort_values("revenue"),x="revenue",y="segment",orientation="h",color="customers",title="Which segments create the most value?",color_continuous_scale="Blues"),use_container_width=True); b.plotly_chart(px.scatter(r,x="frequency",y="monetary",size="monetary",color="segment",log_x=True,log_y=True,title="Customer value matrix"),use_container_width=True)
elif page=="Cohort & Retention":
    c=cohorts(x); c.index=c.index.astype(str); st.plotly_chart(px.imshow(c*100,aspect="auto",text_auto=".0f",color_continuous_scale="Blues",title="Retention by acquisition cohort (%)"),use_container_width=True)
elif page=="Product Intelligence":
    metric=st.selectbox("Rank products by",["revenue","quantity","orders","customers"]); p=products(x); a,b=st.columns(2); a.plotly_chart(px.bar(p.nlargest(15,metric).sort_values(metric),x=metric,y="description",orientation="h",title=f"Top 15 by {metric}",color_discrete_sequence=theme),use_container_width=True); b.plotly_chart(px.scatter(p,x="quantity",y="revenue",size="orders",color="customers",hover_name="description",log_x=True,log_y=True,title="Product performance matrix",color_continuous_scale="Blues"),use_container_width=True)
elif page=="Geographic Analysis":
    c=countries(x); st.plotly_chart(px.choropleth(c,locations="country",locationmode="country names",color="revenue",hover_data=["customers","orders","aov"],title="Where does revenue come from?",color_continuous_scale="Blues"),use_container_width=True); st.plotly_chart(px.bar(c.nlargest(20,"revenue").sort_values("revenue"),x="revenue",y="country",orientation="h",color="customers",title="Country ranking",color_continuous_scale="Blues"),use_container_width=True)
elif page=="Time & Seasonality":
    t=x.copy(); t["day"]=pd.Categorical(t.invoice_date.dt.day_name(),["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],ordered=True); h=t.groupby(["day",t.invoice_date.dt.hour],observed=True).invoice_id.nunique().unstack(fill_value=0); st.plotly_chart(px.imshow(h,aspect="auto",color_continuous_scale="Blues",title="When are customers most active?"),use_container_width=True)
elif page=="Anomalies":
    a=anomalies(x); fig=px.line(a,x="date",y="revenue",title="Daily revenue with statistically unusual periods",color_discrete_sequence=theme); z=a[a.is_anomaly]; fig.add_scatter(x=z.date,y=z.revenue,mode="markers",name="Anomaly",marker=dict(color="#E76F51",size=9)); st.plotly_chart(fig,use_container_width=True); st.dataframe(z.sort_values("robust_z",key=abs,ascending=False),use_container_width=True)
elif page=="Forecasting":
    f,s=forecast(x); fig=go.Figure(); fig.add_scatter(x=m.month,y=m.revenue,name="Actual"); fig.add_scatter(x=f.month,y=f.forecast,name="Forecast",line=dict(dash="dash")); fig.add_scatter(x=list(f.month)+list(f.month[::-1]),y=list(f.upper)+list(f.lower[::-1]),fill="toself",line=dict(color="rgba(0,0,0,0)"),name="95% interval"); fig.update_layout(title=f"Revenue forecast · backtest winner: {s['winner']}"); st.plotly_chart(fig,use_container_width=True); st.dataframe(pd.DataFrame(s).T,use_container_width=True)
else:
    q=kpis(x); p=pareto(x); top20=float(p.loc[p.customer_pct>=.2,"revenue_pct"].iloc[0]); tests=statistical_tests(x); r=rfm(x).groupby("segment").monetary.sum().sort_values(ascending=False)
    st.markdown(f"""### What management should know

- **Revenue scale:** selected sales total **{money(q['revenue'])}** across **{q['orders']:,} orders**.
- **Retention matters:** **{q['repeat_rate']:.1%}** of identified customers purchased more than once.
- **Concentration is material:** the top 20% of customers generate **{top20:.1%}** of revenue.
- **Priority segment:** **{r.index[0]}** customers contribute the most segment revenue at **{money(r.iloc[0])}**.
- **Basket economics:** AOV is **£{q['aov']:,.2f}**, with **{q['items_per_order']:.1f} items per order**.
- **Behavioral difference:** returning-customer order values differ from new-customer orders (Mann–Whitney p={tests['mann_whitney_p']:.3g}); treat this as association, not causation.

### Recommended actions

1. Protect high-value repeat customers with lifecycle messaging and service prioritization.
2. Use high-lift product pairs for controlled cross-sell tests; measure incremental AOV rather than raw attachment alone.
3. Investigate anomaly dates by country, product, and customer before treating peaks as durable demand.
4. Plan inventory and campaigns around observed day/hour demand patterns, with no unsupported holiday attribution.
""")

st.caption("Source: UCI Online Retail II · fulfilled positive sales with known customer IDs · currency GBP · historical dataset ending December 2011")
