import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import numpy as np
from db_connection import create_connection

conn = create_connection()

df = pd.read_sql_query("SELECT sale_date, total_amount FROM sales", conn)
df['sale_date'] = pd.to_datetime(df['sale_date'])
df.set_index('sale_date', inplace=True)

monthly_sales = df.resample('ME').sum()

# Create numeric month index
monthly_sales['Month'] = np.arange(len(monthly_sales))
X = monthly_sales[['Month']]
y = monthly_sales['total_amount']

model = LinearRegression()
model.fit(X, y)

# Create future months properly as DataFrame
future_months = pd.DataFrame({
    'Month': np.arange(len(monthly_sales), len(monthly_sales)+3)
})

forecast = model.predict(future_months)

# Create future date range correctly
future_dates = pd.date_range(
    start=monthly_sales.index[-1],
    periods=4,
    freq='ME'
)[1:]

# Plot
plt.plot(monthly_sales.index, y, label="Actual Sales")
plt.plot(future_dates, forecast, label="Forecast", linestyle='--')

plt.title("Sales Forecast")
plt.legend()
plt.show()