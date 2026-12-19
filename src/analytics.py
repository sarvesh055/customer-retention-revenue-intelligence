from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import json
ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/'data/processed'
def run():
    f=pd.read_csv(OUT/'fact_orders.csv',parse_dates=['order_purchase_timestamp']); i=pd.read_csv(OUT/'fact_items.csv')
    d=f[f.order_status.eq('delivered')].copy(); d['month']=d.order_purchase_timestamp.dt.to_period('M'); cutoff=d.order_purchase_timestamp.max().normalize()+pd.Timedelta(days=1)
    r=d.groupby('customer_unique_id').agg(last_purchase=('order_purchase_timestamp','max'),first_purchase=('order_purchase_timestamp','min'),frequency=('order_id','nunique'),monetary=('transaction_value',lambda x:x.sum(min_count=1))).reset_index(); r['recency']=(cutoff-r.last_purchase.dt.normalize()).dt.days
    intervals=d.sort_values('order_purchase_timestamp').groupby('customer_unique_id').order_purchase_timestamp.diff().dt.total_seconds().div(86400).dropna(); positive=intervals[intervals>0]; threshold=max(30,int(np.ceil(positive.quantile(.90))))
    r['risk']=np.select([r.recency>=2*threshold,r.recency>=threshold],['Long inactive','Elevated inactivity'],default='Recent')
    high=r.monetary.quantile(.75); recent=threshold/2
    r['segment']=np.select([(r.frequency>1)&(r.recency<=recent)&(r.monetary>=high),(r.frequency>1)&(r.recency<threshold),(r.recency>=2*threshold),(r.recency>=threshold)&((r.frequency>1)|(r.monetary>=high)),r.recency>=threshold,(r.frequency==1)&(r.recency<=recent)&(r.monetary>=high),(r.frequency==1)&(r.recency<=recent)],['Champions','Loyal Customers','Lost Customers','At-Risk Customers','Hibernating Customers','Potential Loyalists','New Customers'],default='Potential Loyalists')
    r.to_csv(OUT/'customer_analytics.csv',index=False)
    d['cohort']=d.groupby('customer_unique_id').month.transform('min'); d['age']=(d.month.dt.year-d.cohort.dt.year)*12+d.month.dt.month-d.cohort.dt.month
    # Exclude boundary months from cohort reporting because full observation is not established.
    last=d.month.max()-1; first=d.month.min()+1; eligible=d[(d.month<=last)&(d.cohort>=first)]
    counts=eligible.groupby(['cohort','age']).customer_unique_id.nunique().unstack(fill_value=0); rates=counts.div(counts[0],axis=0)
    for c in rates.index:
        for age in rates.columns:
            if c+int(age)>last: rates.loc[c,age]=np.nan
    rates.to_csv(OUT/'cohort_matrix.csv'); rates.stack().rename('retention_rate').reset_index().to_csv(OUT/'cohort_retention.csv',index=False)
    monthly=d.groupby('month').agg(transaction_value=('transaction_value','sum'),orders=('order_id','nunique'),customers=('customer_unique_id','nunique')); monthly['mom_growth']=monthly.transaction_value.pct_change(); monthly.to_csv(OUT/'monthly.csv')
    seg=r.groupby('segment').agg(customers=('customer_unique_id','size'),transaction_value=('monetary','sum')); seg.to_csv(OUT/'segments.csv')
    cat=i[i.order_status.eq('delivered')].groupby('category').price.sum().sort_values(ascending=False); cat.to_csv(OUT/'categories.csv')
    known=d[d.on_time.notna()]; top=r.monetary.nlargest(max(1,int(np.ceil(len(r)*.2)))).sum()/r.monetary.sum()
    k={'all_orders':len(f),'unique_customers_all':f.customer_unique_id.nunique(),'delivered_orders':len(d),'delivered_customers':len(r),'transaction_value_brl':d.transaction_value.sum(),'aov_brl':d.transaction_value.mean(),'repeat_purchase_rate':(r.frequency>1).mean(),'purchase_frequency':r.frequency.mean(),'value_per_customer':r.monetary.mean(),'cancellation_rate':f.order_status.eq('canceled').mean(),'on_time_rate':known.on_time.mean(),'delivery_days':d.delivery_days.mean(),'review_score':d.review_score.mean(),'top_20pct_value_share':top,'inactivity_threshold_days':threshold,'snapshot':str(cutoff.date()),'positive_repeat_intervals':len(positive),'cohort_month1_weighted':float(counts[1][rates[1].notna()].sum()/counts[0][rates[1].notna()].sum()),'late_review_score':known.loc[known.on_time.eq(0),'review_score'].mean(),'on_time_review_score':known.loc[known.on_time.eq(1),'review_score'].mean(),'top_category':cat.index[0],'top_category_item_value':cat.iloc[0]}
    (ROOT/'reports/kpis.json').write_text(json.dumps(k,indent=2,default=float)); print(json.dumps(k,indent=2,default=float))
    for name,series in [('monthly_value',monthly.transaction_value),('segments',seg.customers),('categories',cat.head(10))]:
        fig,ax=plt.subplots(figsize=(10,5)); series.plot(ax=ax,kind='line' if name=='monthly_value' else 'barh'); ax.set_title(name.replace('_',' ').title()); fig.tight_layout(); fig.savefig(ROOT/f'visualizations/{name}.png',dpi=150); plt.close(fig)
    fig,ax=plt.subplots(figsize=(12,7)); im=ax.imshow(rates.to_numpy(),aspect='auto',vmin=0,vmax=.1,cmap='Blues'); ax.set_yticks(range(len(rates)),rates.index.astype(str)); ax.set_xticks(range(len(rates.columns)),rates.columns); ax.set_xlabel('Months since first purchase (month 0 = 100%, color clipped at 10%)'); fig.colorbar(im); fig.tight_layout(); fig.savefig(ROOT/'visualizations/cohort.png',dpi=150); plt.close(fig)
    assert len(d)==r.frequency.sum(); assert np.isclose(d.transaction_value.sum(),r.monetary.sum()); assert rates[0].eq(1).all()
if __name__=='__main__': run()
