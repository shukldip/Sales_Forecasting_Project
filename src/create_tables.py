from db_connection import create_connection

conn = create_connection()
cursor = conn.cursor()

cursor.execute(""" 
CREATE TABLE IF NOT EXISTS sales(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sale_date DATE NOT NULL,
    product_name TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    price REAL NOT NULL,
    total_amount REAL NOT NULL
    );
""")

conn.commit()
conn.close()

print("Table Created Successfully!")
