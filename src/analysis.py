import pandas as pd
from db_connection import create_connection

conn = create_connection()

query = "SELECT sale_date, total_amount from sales"
df = pd.read_sql_query(query, conn)

df['sale_date'] = pd.to_datetime(df['sale_date'])
df.set_index('sale_date', inplace=True)

monthly_sales = df.resample('ME').sum()
print(monthly_sales)