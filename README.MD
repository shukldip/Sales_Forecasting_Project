Sales Forecasting System (Python + SQL + Machine Learning)



Project Overview


This project is an end-to-end Sales Forecasting System built using:

Python

SQLite (SQL Database)

Pandas

Matplotlib

Scikit-learn (Linear Regression)

The system stores structured sales data in a relational database, performs monthly aggregation, and predicts future sales trends using a machine learning model.





Problem Statement

Businesses need insights into future revenue trends to make strategic decisions.
This project demonstrates how historical sales data can be:

Stored in SQL

Processed using Python

Aggregated monthly

Used to train a regression model

Forecast future revenue

Project Architecture

Python Scripts
     ↓
SQLite Database (sales.db)
     ↓
Pandas Data Processing
     ↓
Linear Regression Model
     ↓
Forecast Visualization



Project Structure

Sales_Forecasting_Project/
│
├── database/
│   └── sales.db
│
├── src/
│   ├── db_connection.py
│   ├── create_tables.py
│   ├── insert_sample_data.py
│   ├── analysis.py
│   └── forecast.py
│
└── README.md



Database Schema

CREATE TABLE sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sale_date DATE NOT NULL,
    product_name TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    price REAL NOT NULL,
    total_amount REAL NOT NULL
);



Key Features

✔ SQL database integration using sqlite3
✔ Monthly sales aggregation using Pandas
✔ Data resampling using time-series indexing
✔ Linear Regression forecasting
✔ Visualization of actual vs predicted sales




Technologies Used

Technology	Purpose
Python	Core programming
SQLite	Relational database
Pandas	Data manipulation
Matplotlib Visualization
Scikit-learn Machine learning model




Sample Output

Monthly Sales Trend

3-Month Revenue Forecast

Visual comparison of actual vs predicted values

How to Run the Project
1️⃣ Clone Repository
git clone <your-repo-link>
cd Sales_Forecasting_Project
2️⃣ Install Dependencies
pip install pandas matplotlib scikit-learn numpy
3️⃣ Create Database & Insert Data
python src/create_tables.py
python src/insert_sample_data.py
4️⃣ Run Forecast
python src/forecast.py



Learning Outcomes

This project demonstrates:

Database schema design

SQL integration with Python

Time-series resampling

Feature engineering for ML

Model training & prediction

Debugging real-world errors

File path handling in Windows

