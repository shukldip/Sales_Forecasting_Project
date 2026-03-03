from db_connection import create_connection
import random
from datetime import datetime, timedelta

conn = create_connection()
cursor = conn.cursor()

products = ["Laptop", "Phone", "Tablet"]
start_date = datetime(2024, 1, 1)

for i in range(180):
    date = start_date + timedelta(days=i)
    product = random.choice(products)
    quantity = random.randint(1, 100)
    price = random.randint(500, 100000)
    total = quantity * price

    cursor.execute("""
            INSERT INTO sales (sale_date, product_name, quantity, price, total_amount)
            VALUES (?, ?, ?, ?, ?)
        """, (date.strftime("%Y-%m-%d"), product, quantity, price, total))
conn.commit()
conn.close()

print("Sample data inserted!")
