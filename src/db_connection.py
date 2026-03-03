import sqlite3
import os

def create_connection():
    os.makedirs("Database", exist_ok = True)
    conn = sqlite3.connect("Database/sales.db")
    return conn