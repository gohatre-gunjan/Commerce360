"""Deterministic business analytics used by reports, tests, and dashboard."""
from __future__ import annotations
import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.tsa.holtwinters import ExponentialSmoothing


def add_order_features(lines: pd.DataFrame) -> pd.DataFrame:
    x = lines.copy(); x["invoice_date"] = pd.to_datetime(x.invoice_date)
    first = x.groupby("customer_id").invoice_date.transform("min")
    x["customer_type"] = np.where(x.invoice_date.dt.to_period("M") == first.dt.to_period("M"), "New", "Returning")
    return x


def orders(lines: pd.DataFrame) -> pd.DataFrame:
    x = add_order_features(lines)
    return x.groupby("invoice_id", as_index=False).agg(invoice_date=("invoice_date","min"), customer_id=("customer_id","first"), country=("country","first"), customer_type=("customer_type","first"), revenue=("gross_revenue","sum"), items=("quantity","sum"))


def kpis(lines: pd.DataFrame) -> dict:
    o = orders(lines); customers = lines.customer_id.nunique(); returning = (o.groupby("customer_id").invoice_id.nunique() > 1).sum()
    return {"revenue": lines.gross_revenue.sum(), "orders": o.invoice_id.nunique(), "customers": customers, "aov": o.revenue.mean(), "items": lines.quantity.sum(), "items_per_order": o["items"].mean(), "repeat_rate": returning/customers, "purchase_frequency": len(o)/customers, "customer_value": lines.gross_revenue.sum()/customers}


def monthly(lines: pd.DataFrame) -> pd.DataFrame:
    o = orders(lines); o["month"] = o.invoice_date.dt.to_period("M").dt.to_timestamp()
    m = o.groupby("month", as_index=False).agg(revenue=("revenue","sum"), orders=("invoice_id","nunique"), customers=("customer_id","nunique"), items=("items","sum"))
    m["aov"] = m.revenue/m.orders; m["mom_growth"] = m.revenue.pct_change(); m["rolling_3m"] = m.revenue.rolling(3).mean(); m["rolling_12m"] = m.revenue.rolling(12).mean()
    return m


def revenue_decomposition(m: pd.DataFrame) -> pd.DataFrame:
    rows=[]
    for i in range(1,len(m)):
        p,c=m.iloc[i-1],m.iloc[i]; volume=(c.orders-p.orders)*p.aov; price=(c.aov-p.aov)*p.orders; interaction=(c.orders-p.orders)*(c.aov-p.aov)
        rows.append({"month":c.month,"revenue_change":c.revenue-p.revenue,"order_volume":volume,"aov_change":price,"interaction":interaction})
    return pd.DataFrame(rows)


def rfm(lines: pd.DataFrame) -> pd.DataFrame:
    x=lines.copy(); x["invoice_date"]=pd.to_datetime(x.invoice_date); anchor=x.invoice_date.max().normalize()+pd.Timedelta(days=1)
    r=x.groupby("customer_id").agg(last_purchase=("invoice_date","max"),frequency=("invoice_id","nunique"),monetary=("gross_revenue","sum")).reset_index()
    r["recency"]=(anchor-r.last_purchase.dt.normalize()).dt.days
    r["r_score"]=pd.qcut(r.recency.rank(method="first"),5,labels=[5,4,3,2,1]).astype(int); r["f_score"]=pd.qcut(r.frequency.rank(method="first"),5,labels=[1,2,3,4,5]).astype(int); r["m_score"]=pd.qcut(r.monetary.rank(method="first"),5,labels=[1,2,3,4,5]).astype(int)
    def segment(z):
        rs,fs=z.r_score,z.f_score
        if rs>=4 and fs>=4:return "Champions"
        if fs>=4:return "Loyal"
        if rs>=4 and fs>=2:return "Potential Loyalists"
        if rs==5:return "New"
        if rs>=3 and fs<=2:return "Promising"
        if rs==2 and fs>=3:return "Need Attention"
        if rs<=2 and fs>=4:return "At Risk"
        if rs==1 and fs<=2:return "Lost"
        return "Hibernating"
    r["segment"]=r.apply(segment,axis=1); return r


def cohorts(lines: pd.DataFrame) -> pd.DataFrame:
    x=lines[["customer_id","invoice_date"]].drop_duplicates().copy(); x.invoice_date=pd.to_datetime(x.invoice_date); x["activity_month"]=x.invoice_date.dt.to_period("M"); x["cohort_month"]=x.groupby("customer_id").activity_month.transform("min"); x["cohort_index"]=(x.activity_month.astype(int)-x.cohort_month.astype(int))
    counts=x.groupby(["cohort_month","cohort_index"]).customer_id.nunique().unstack(fill_value=0); return counts.div(counts[0],axis=0)


def pareto(lines: pd.DataFrame) -> pd.DataFrame:
    p=lines.groupby("customer_id",as_index=False).gross_revenue.sum().sort_values("gross_revenue",ascending=False); p["customer_pct"]=np.arange(1,len(p)+1)/len(p); p["revenue_pct"]=p.gross_revenue.cumsum()/p.gross_revenue.sum(); return p


def products(lines: pd.DataFrame) -> pd.DataFrame:
    return lines.groupby(["stock_code","description"],as_index=False).agg(revenue=("gross_revenue","sum"),quantity=("quantity","sum"),orders=("invoice_id","nunique"),customers=("customer_id","nunique"))


def countries(lines: pd.DataFrame) -> pd.DataFrame:
    o=orders(lines); out=o.groupby("country",as_index=False).agg(revenue=("revenue","sum"),orders=("invoice_id","nunique"),customers=("customer_id","nunique")); out["aov"]=out.revenue/out.orders; return out


def basket(lines: pd.DataFrame, min_pair_count=25) -> pd.DataFrame:
    top=set(lines.groupby("stock_code").gross_revenue.sum().nlargest(200).index); baskets=lines[lines.stock_code.isin(top)].groupby("invoice_id").stock_code.apply(lambda s: sorted(set(s)))
    from collections import Counter
    pair_counts=Counter(); item_counts=Counter()
    for b in baskets:
        item_counts.update(b)
        for i,a in enumerate(b):
            for c in b[i+1:]: pair_counts[(a,c)]+=1
    n=len(baskets); rows=[]
    for (a,b),count in pair_counts.items():
        if count>=min_pair_count:
            support=count/n; conf=count/item_counts[a]; lift=conf/(item_counts[b]/n)
            if lift>1.05: rows.append({"product_a":a,"product_b":b,"frequency":count,"support":support,"confidence":conf,"lift":lift})
    return pd.DataFrame(rows).sort_values(["lift","frequency"],ascending=False).head(100) if rows else pd.DataFrame()


def anomalies(lines: pd.DataFrame) -> pd.DataFrame:
    x=lines.copy(); x.invoice_date=pd.to_datetime(x.invoice_date); d=x.groupby(x.invoice_date.dt.date).agg(revenue=("gross_revenue","sum"),orders=("invoice_id","nunique"),customers=("customer_id","nunique")).reset_index(names="date"); med=d.revenue.rolling(28,center=True,min_periods=14).median(); mad=(d.revenue-med).abs().rolling(28,center=True,min_periods=14).median(); d["robust_z"]=0.6745*(d.revenue-med)/mad.replace(0,np.nan); d["is_anomaly"]=d.robust_z.abs()>3.5; return d


def statistical_tests(lines: pd.DataFrame) -> dict:
    o=orders(lines); new=o.loc[o.customer_type.eq("New"),"revenue"]; ret=o.loc[o.customer_type.eq("Returning"),"revenue"]; stat,p=stats.mannwhitneyu(new,ret,alternative="two-sided"); rho,rp=stats.spearmanr(rfm(lines).frequency,rfm(lines).monetary)
    return {"new_order_median":float(new.median()),"returning_order_median":float(ret.median()),"mann_whitney_u":float(stat),"mann_whitney_p":float(p),"frequency_value_spearman_rho":float(rho),"frequency_value_p":float(rp)}


def forecast(lines: pd.DataFrame, horizon=3) -> tuple[pd.DataFrame,dict]:
    m=monthly(lines); y=m.set_index("month").revenue.asfreq("MS")
    max_date=pd.to_datetime(lines.invoice_date).max()
    if max_date < (max_date.to_period("M").end_time - pd.Timedelta(days=1)):
        y=y.iloc[:-1]  # never train or score a forecast on an incomplete month
    test_size=min(6,max(3,len(y)//5)); train,test=y.iloc[:-test_size],y.iloc[-test_size:]
    naive=np.resize(train.iloc[-12:].values,test_size)
    # With only 25 monthly points, a seasonal model cannot be estimated honestly inside
    # the holdout split; compare the seasonal-naive baseline with damped-trend ETS.
    model=ExponentialSmoothing(train,trend="add",damped_trend=True,initialization_method="estimated").fit(optimized=True); pred=model.forecast(test_size)
    def metrics(a,p):
        return {"mae":float(np.mean(np.abs(a-p))),"rmse":float(np.sqrt(np.mean((a-p)**2))),"mape":float(np.mean(np.abs((a-p)/a))*100)}
    scores={"seasonal_naive":metrics(test.values,naive),"exponential_smoothing":metrics(test.values,pred.values)}; winner=min(scores,key=lambda k:scores[k]["mae"])
    full=ExponentialSmoothing(y,trend="add",seasonal="add",seasonal_periods=12,initialization_method="estimated").fit(optimized=True); future=full.forecast(horizon); resid=full.resid.dropna(); width=1.96*resid.std()
    out=pd.DataFrame({"month":future.index,"forecast":future.values,"lower":np.maximum(0,future.values-width),"upper":future.values+width}); scores["winner"]=winner; return out,scores
