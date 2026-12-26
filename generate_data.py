import sqlite3
import random
from pathlib import Path
from datetime import datetime, timedelta

# ==========================================
# 1. PROJECT SETTINGS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "ecommerce.db"

random.seed(42)

print("Generating E-commerce Sales Dataset...")
print("=" * 50)

# ==========================================
# 2. SAMPLE DATA
# ==========================================

countries = [
    "United States", "United Kingdom", "Germany",
    "France", "Canada", "Australia",
    "India", "Bahrain", "UAE", "Pakistan"
]

categories = {
    "Electronics": [
        ("Wireless Headphones", 65),
        ("Smartphone", 450),
        ("Laptop", 850),
        ("Smart Watch", 120),
        ("Bluetooth Speaker", 45)
    ],
    "Clothing": [
        ("T-Shirt", 20),
        ("Jeans", 40),
        ("Jacket", 75),
        ("Sneakers", 90),
        ("Hoodie", 35)
    ],
    "Home & Kitchen": [
        ("Coffee Maker", 80),
        ("Air Fryer", 110),
        ("Blender", 55),
        ("Desk Lamp", 30),
        ("Vacuum Cleaner", 150)
    ],
    "Books": [
        ("Python Programming", 35),
        ("Business Analytics", 40),
        ("Data Science Guide", 45),
        ("Marketing Basics", 25),
        ("Financial Analysis", 38)
    ]
}

# ==========================================
# 3. CONNECT TO DATABASE
# ==========================================

if DB_PATH.exists():
    DB_PATH.unlink()

connection = sqlite3.connect(DB_PATH)
cursor = connection.cursor()

# ==========================================
# 4. CREATE TABLES
# ==========================================

cursor.executescript("""
CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    customer_name TEXT NOT NULL,
    country TEXT NOT NULL
);

CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT NOT NULL,
    category TEXT NOT NULL,
    price REAL NOT NULL
);

CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    order_date TEXT NOT NULL,
    FOREIGN KEY (customer_id)
        REFERENCES customers(customer_id)
);

CREATE TABLE order_items (
    item_id INTEGER PRIMARY KEY,
    order_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL,
    unit_price REAL NOT NULL,
    FOREIGN KEY (order_id)
        REFERENCES orders(order_id),
    FOREIGN KEY (product_id)
        REFERENCES products(product_id)
);
""")

# ==========================================
# 5. GENERATE CUSTOMERS
# ==========================================

first_names = [
    "James", "John", "Robert", "Michael", "David",
    "Emma", "Olivia", "Sophia", "Ava", "Isabella",
    "Liam", "Noah", "Lucas", "Ethan", "Mason"
]

last_names = [
    "Smith", "Johnson", "Brown", "Taylor",
    "Wilson", "Anderson", "Thomas", "Martin",
    "Lee", "White"
]

customers = []

for customer_id in range(1, 201):
    name = (
        f"{random.choice(first_names)} "
        f"{random.choice(last_names)}"
    )

    country = random.choice(countries)

    customers.append(
        (customer_id, name, country)
    )

cursor.executemany(
    """
    INSERT INTO customers
    (customer_id, customer_name, country)
    VALUES (?, ?, ?)
    """,
    customers
)

# ==========================================
# 6. GENERATE PRODUCTS
# ==========================================

products = []
product_id = 1

for category, items in categories.items():
    for product_name, price in items:
        products.append(
            (product_id, product_name, category, price)
        )
        product_id += 1

cursor.executemany(
    """
    INSERT INTO products
    (product_id, product_name, category, price)
    VALUES (?, ?, ?, ?)
    """,
    products
)

# ==========================================
# 7. GENERATE ORDERS AND ORDER ITEMS
# ==========================================

orders = []
order_items = []

start_date = datetime(2024, 1, 1)

for order_id in range(1, 1001):

    customer_id = random.randint(1, 200)

    order_date = start_date + timedelta(
        days=random.randint(0, 730)
    )

    orders.append(
        (
            order_id,
            customer_id,
            order_date.strftime("%Y-%m-%d")
        )
    )

    number_of_items = random.randint(1, 4)

    selected_products = random.sample(
        products,
        number_of_items
    )

    for product in selected_products:

        item_id = len(order_items) + 1
        selected_product_id = product[0]
        unit_price = product[3]
        quantity = random.randint(1, 5)

        order_items.append(
            (
                item_id,
                order_id,
                selected_product_id,
                quantity,
                unit_price
            )
        )

cursor.executemany(
    """
    INSERT INTO orders
    (order_id, customer_id, order_date)
    VALUES (?, ?, ?)
    """,
    orders
)

cursor.executemany(
    """
    INSERT INTO order_items
    (item_id, order_id, product_id, quantity, unit_price)
    VALUES (?, ?, ?, ?, ?)
    """,
    order_items
)

# ==========================================
# 8. SAVE DATABASE
# ==========================================

connection.commit()

print("\nDATASET GENERATED SUCCESSFULLY!")
print("-" * 40)

for table in ["customers", "products", "orders", "order_items"]:
    cursor.execute(f"SELECT COUNT(*) FROM {table}")
    count = cursor.fetchone()[0]
    print(f"{table}: {count:,} records")

connection.close()

print(f"\nDatabase saved at: {DB_PATH}")