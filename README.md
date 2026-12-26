E-commerce SQL Sales Analysis

Overview

A business analytics project that uses SQL, SQLite and Python to analyze e-commerce sales data and generate meaningful business insights.

The project uses a synthetic dataset containing customers, products, orders and order items.

Features

- Total revenue analysis
- Order and customer statistics
- Revenue by product category
- Top 10 best-selling products
- Country-wise revenue analysis
- Monthly sales trends
- Top 10 highest-spending customers
- SQL joins, aggregations and grouping
- Automated business insights
- Data visualizations and CSV reports

Technologies Used

- Python
- SQL
- SQLite
- Pandas
- Matplotlib

Project Structure

ecommerce-sql-sales-analysis/
│
├── generate_data.py
├── run_analysis.py
├── sales_analysis.sql
├── requirements.txt
├── README.md
└── .gitignore

Installation

1. Clone the repository:

git clone https://github.com/SameerQaisar17/ecommerce-sql-sales-analysis.git

2. Navigate into the project:

cd ecommerce-sql-sales-analysis

3. Install the required libraries:

pip install -r requirements.txt

4. Generate the database:

python generate_data.py

5. Run the analysis:

python run_analysis.py

Database Tables

- Customers: Customer information and country.
- Products: Product names, categories and prices.
- Orders: Customer orders and dates.
- Order Items: Products, quantities and prices for each order.

SQL Analysis

The project demonstrates:

- SELECT statements
- JOIN operations
- GROUP BY
- ORDER BY
- Aggregate functions
- COUNT and SUM
- Monthly revenue analysis

Project Goal

The goal is to demonstrate practical SQL and Python skills by analyzing sales data, identifying business trends and converting raw data into useful insights.

Note: The dataset is synthetically generated for educational purposes.
