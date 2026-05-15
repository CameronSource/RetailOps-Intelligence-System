import pandas as pd
import sqlite3
import os

# -----------------------------
# DATABASE CONNECTION
# -----------------------------

db_path = os.path.join("database", "retailops.db")

os.makedirs("database", exist_ok=True)

conn = sqlite3.connect(db_path)

# -----------------------------
# LOAD CSV FILES
# -----------------------------

data_path = os.path.join("data", "raw")

regions = pd.read_csv(os.path.join(data_path, "regions.csv"))
categories = pd.read_csv(os.path.join(data_path, "categories.csv"))
products = pd.read_csv(os.path.join(data_path, "products.csv"))
sales_reps = pd.read_csv(os.path.join(data_path, "sales_reps.csv"))
customers = pd.read_csv(os.path.join(data_path, "customers.csv"))
calendar = pd.read_csv(os.path.join(data_path, "calendar.csv"))
orders = pd.read_csv(os.path.join(data_path, "orders.csv"))
order_details = pd.read_csv(os.path.join(data_path, "order_details.csv"))

# -----------------------------
# WRITE TABLES TO SQLITE
# -----------------------------

regions.to_sql("regions", conn, if_exists="replace", index=False)
categories.to_sql("categories", conn, if_exists="replace", index=False)
products.to_sql("products", conn, if_exists="replace", index=False)
sales_reps.to_sql("sales_reps", conn, if_exists="replace", index=False)
customers.to_sql("customers", conn, if_exists="replace", index=False)
calendar.to_sql("calendar", conn, if_exists="replace", index=False)
orders.to_sql("orders", conn, if_exists="replace", index=False)
order_details.to_sql("order_details", conn, if_exists="replace", index=False)

print("SQLite database created successfully.")

conn.close()