from pathlib import Path
import os
import pandas as pd
import numpy as np
from sqlalchemy import create_engine, text, URL
from dotenv import load_dotenv
ROOT=Path(__file__).resolve().parents[1]
def load():
    load_dotenv(ROOT/'.env')
    engine=create_engine(URL.create('mysql+pymysql',username=os.environ['MYSQL_USER'],password=os.environ['MYSQL_PASSWORD'],host=os.getenv('MYSQL_HOST','localhost'),database='olist_analytics'))
    with engine.begin() as conn:
        for table in ["fact_items","payments","fact_orders","dim_products","dim_sellers","dim_customers"]:
            conn.execute(text(f"DROP TABLE IF EXISTS {table}"))
    # Load into a dedicated analytics database; replacement is explicit and destructive.
    for name in ['fact_orders','fact_items','dim_products','dim_sellers','dim_customers','geo_zip','payments','customer_analytics','cohort_retention','monthly','segments','categories']:
        df = pd.read_csv(ROOT/f'data/processed/{name}.csv')
        df = df.replace([np.inf, -np.inf], np.nan)
        df.to_sql(name, engine, if_exists='replace', index=False, chunksize=1000)
    with engine.begin() as conn:
        for stmt in (ROOT/'sql/02_schema.sql').read_text().split(';'):
            if stmt.strip(): conn.execute(text(stmt))
if __name__=='__main__': load()
