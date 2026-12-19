from pathlib import Path
import pandas as pd
import numpy as np
import json
import argparse
import logging
ROOT=Path(__file__).resolve().parents[1]
def run():
    raw=ROOT/'data/raw'; out=ROOT/'data/processed'; out.mkdir(parents=True,exist_ok=True)
    names=['customers','orders','order_items','order_payments','order_reviews','products','sellers','geolocation']
    d={n:pd.read_csv(raw/f'olist_{n}_dataset.csv') for n in names}
    d['translation']=pd.read_csv(raw/'product_category_name_translation.csv')
    quality={n:{'original_rows':len(t),'duplicates':int(t.duplicated().sum()),'missing':t.isna().sum().to_dict()} for n,t in d.items()}
    for n,t in d.items():
        d[n]=t.drop_duplicates().copy(); quality[n]['processed_rows']=len(d[n])
    o=d['orders']; c=d['customers']; i=d['order_items']; p=d['order_payments']; r=d['order_reviews']
    for col in o.columns:
        if col.endswith(('_date','_timestamp','_at')): o[col]=pd.to_datetime(o[col],errors='coerce')
    for child,key,parent in [(o,'customer_id',c),(i,'order_id',o),(p,'order_id',o),(r,'order_id',o),(i,'product_id',d['products']),(i,'seller_id',d['sellers'])]:
        assert parent[key].is_unique, key
        assert child[key].isin(parent[key]).all(), f'orphan {key}'
    assert not i.duplicated(['order_id','order_item_id']).any()
    assert not p.duplicated(['order_id','payment_sequential']).any()
    assert (i[['price','freight_value']]>=0).all().all() and (p.payment_value>=0).all()
    f=o.merge(c,on='customer_id',validate='many_to_one').merge(p.groupby('order_id').payment_value.sum().rename('transaction_value'),on='order_id',how='left',validate='one_to_one').merge(r.groupby('order_id').review_score.mean().rename('review_score'),on='order_id',how='left',validate='one_to_one')
    f['delivery_days']=(f.order_delivered_customer_date-f.order_purchase_timestamp).dt.total_seconds()/86400
    f.loc[f.delivery_days<0,'delivery_days']=np.nan
    f['on_time']=np.where(f.order_delivered_customer_date.notna() & f.order_estimated_delivery_date.notna(),(f.order_delivered_customer_date.dt.normalize()<=f.order_estimated_delivery_date.dt.normalize()).astype(float),np.nan)
    f['purchase_month']=f.order_purchase_timestamp.dt.to_period('M').astype(str)
    prod=d['products'].merge(d['translation'],on='product_category_name',how='left',validate='many_to_one'); prod['category']=prod.product_category_name_english.fillna('unknown')
    items=i.merge(prod[['product_id','category']],on='product_id',validate='many_to_one').merge(f[['order_id','order_status','purchase_month','customer_unique_id','customer_state','on_time','review_score']],on='order_id',validate='many_to_one')
    for n,t in {'fact_orders':f,'fact_items':items,'dim_products':prod,'dim_sellers':d['sellers'],'dim_customers':c,'geo_zip':d['geolocation'].groupby('geolocation_zip_code_prefix',as_index=False)[['geolocation_lat','geolocation_lng']].median(),'payments':p}.items(): t.to_csv(out/f'{n}.csv',index=False)
    quality['checks']={'foreign_keys':'passed','item_payment_composite_keys':'passed','nonnegative_values':'passed','missing_payment_orders':int(f.transaction_value.isna().sum()),'negative_delivery_durations':int(((f.order_delivered_customer_date-f.order_purchase_timestamp).dt.total_seconds()<0).sum())}
    (ROOT/'reports/data_quality.json').write_text(json.dumps(quality,indent=2))
    logging.info('ETL complete: %s orders',len(f))
    return f,items
if __name__=='__main__':
    logging.basicConfig(level=logging.INFO); run()
