from pathlib import Path
import pandas as pd
import numpy as np
ROOT=Path(__file__).resolve().parents[1]/'data/processed'
def test_order_grain():
    o=pd.read_csv(ROOT/'fact_orders.csv'); assert o.order_id.is_unique
    p=pd.read_csv(ROOT/'payments.csv'); assert np.isclose(o.transaction_value.sum(),p.payment_value.sum())
def test_customer_totals():
    o=pd.read_csv(ROOT/'fact_orders.csv'); c=pd.read_csv(ROOT/'customer_analytics.csv'); d=o[o.order_status.eq('delivered')]; assert c.customer_unique_id.is_unique; assert c.frequency.sum()==len(d); assert np.isclose(c.monetary.sum(),d.transaction_value.sum())
def test_cohort():
    c=pd.read_csv(ROOT/'cohort_matrix.csv'); assert c['0'].eq(1).all(); assert c.iloc[:,1:].stack().between(0,1).all()
