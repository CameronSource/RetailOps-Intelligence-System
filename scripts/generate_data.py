import pandas as pd
import numpy as np
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()

random.seed(42)
np.random.seed(42)

# -----------------------------
# REGIONS TABLE
# -----------------------------

regions = pd.DataFrame({
    "region_id": [1, 2, 3, 4],
    "region_name": [
        "North America",
        "Europe",
        "Asia Pacific",
        "South America"
    ],
    "country_group": [
        "USA & Canada",
        "EU Region",
        "APAC Region",
        "LATAM Region"
    ],
    "seasonal_pattern": [
        "Strong Holiday Sales",
        "Stable Enterprise Demand",
        "High Technology Demand",
        "Volatile Seasonal Demand"
    ]
})

# -----------------------------
# PRODUCT CATEGORIES TABLE
# -----------------------------

categories = pd.DataFrame({
    "category_id": [1, 2, 3, 4, 5, 6],
    "category_name": [
        "Laptops",
        "Monitors",
        "Networking",
        "Accessories",
        "Office Equipment",
        "Legacy Products"
    ],
    "category_description": [
        "Portable computing devices",
        "Display and monitor products",
        "Routers, switches, and networking devices",
        "Peripherals and accessories",
        "Office productivity hardware",
        "Older declining technology products"
    ]
})

# print(regions)
# print(categories)

# -----------------------------
# SALES REPS TABLE
# -----------------------------

sales_reps_list = []

for sales_rep_id in range(1, 33):
    region_id = random.choice(regions["region_id"].tolist())
    hire_date = fake.date_between(start_date="-7y", end_date="-6m")

    sales_reps_list.append({
        "sales_rep_id": sales_rep_id,
        "sales_rep_name": f"{fake.first_name()} {fake.last_name()} #{sales_rep_id}",
        "region_id": region_id,
        "hire_date": hire_date,
        "quota": random.choice([450000, 500000, 550000, 600000, 650000, 700000]),
        "status": random.choices(["Active", "Inactive"], weights=[0.9, 0.1])[0]
    })

sales_reps = pd.DataFrame(sales_reps_list)

# -----------------------------
# PRODUCTS TABLE
# -----------------------------

product_names_by_category = {
    1: ["NovaBook Air", "NovaBook Pro", "NovaBook Studio", "NovaBook Enterprise"],
    2: ["VisionView 24", "VisionView 27", "VisionView UltraWide", "VisionView 4K"],
    3: ["NetLink Router", "NetLink Switch", "NetLink Mesh", "NetLink Firewall"],
    4: ["KeyPro Keyboard", "ClickPro Mouse", "DockPro Station", "ChargePro Hub"],
    5: ["PrintStation Pro", "ScanStation Plus", "OfficeHub Mini", "ConferenceCam HD"],
    6: ["Legacy Printer 200", "Legacy Dock 100", "Legacy Monitor 17", "Legacy Router Basic"]
}

products_list = []
product_id = 1

for category_id, product_names in product_names_by_category.items():
    for name in product_names:
        base_cost = random.uniform(40, 900)
        margin_multiplier = random.uniform(1.25, 1.85)

        products_list.append({
            "product_id": product_id,
            "product_name": name,
            "category_id": category_id,
            "unit_cost": round(base_cost, 2),
            "unit_price": round(base_cost * margin_multiplier, 2),
            "launch_date": fake.date_between(start_date="-8y", end_date="-1y"),
            "product_status": "Discontinued" if category_id == 6 else "Active"
        })

        product_id += 1

products = pd.DataFrame(products_list)

# print(sales_reps.head())
# print(products.head())

# -----------------------------
# CUSTOMERS TABLE
# -----------------------------

customers_list = []

customer_types = ["Retail", "Small Business", "Enterprise", "Education"]
customer_type_weights = [0.45, 0.30, 0.18, 0.07]

for customer_id in range(1, 5001):
    region_id = random.choice(regions["region_id"].tolist())
    customer_type = random.choices(customer_types, weights=customer_type_weights)[0]

    customers_list.append({
        "customer_id": customer_id,
        "customer_name": fake.company(),
        "customer_type": customer_type,
        "region_id": region_id,
        "signup_date": fake.date_between(start_date="-6y", end_date="-30d"),
        "status": random.choices(["Active", "Inactive"], weights=[0.88, 0.12])[0]
    })

customers = pd.DataFrame(customers_list)

# -----------------------------
# CALENDAR TABLE
# -----------------------------

calendar_dates = pd.date_range(start="2023-01-01", end="2025-12-31", freq="D")

calendar = pd.DataFrame({
    "date": calendar_dates,
    "year": calendar_dates.year,
    "quarter": "Q" + calendar_dates.quarter.astype(str),
    "month": calendar_dates.month,
    "month_name": calendar_dates.month_name(),
    "week_of_year": calendar_dates.isocalendar().week.astype(int),
    "day_of_week": calendar_dates.day_name(),
    "is_holiday_season": calendar_dates.month.isin([11, 12]),
    "season": calendar_dates.month.map({
        12: "Winter", 1: "Winter", 2: "Winter",
        3: "Spring", 4: "Spring", 5: "Spring",
        6: "Summer", 7: "Summer", 8: "Summer",
        9: "Fall", 10: "Fall", 11: "Fall"
    })
})

# print(customers.head())
# print(calendar.head())

# -----------------------------
# SEASONALITY + TRANSACTION LOGIC
# -----------------------------

month_multipliers = {
    1: 0.78,   # post-holiday slowdown
    2: 0.82,
    3: 0.95,
    4: 1.00,
    5: 1.03,
    6: 0.92,
    7: 0.88,
    8: 1.15,   # back-to-school/business refresh
    9: 1.08,
    10: 1.05,
    11: 1.35,  # holiday ramp
    12: 1.55   # holiday peak
}

year_multipliers = {
    2023: 1.00,
    2024: 1.08,
    2025: 1.03   # slight pullback vs 2024 for negative YoY cases
}

region_multipliers = {
    1: 1.18,  # North America
    2: 1.00,  # Europe
    3: 1.12,  # Asia Pacific
    4: 0.86   # South America
}

category_multipliers = {
    1: 1.20,  # Laptops
    2: 1.05,  # Monitors
    3: 1.15,  # Networking
    4: 0.95,  # Accessories
    5: 0.90,  # Office Equipment
    6: 0.55   # Legacy Products
}

# -----------------------------
# ORDERS + ORDER DETAILS TABLES
# -----------------------------

orders_list = []
order_details_list = []

order_id = 1
order_detail_id = 1

all_dates = calendar["date"].tolist()
active_customers = customers[customers["status"] == "Active"]
active_sales_reps = sales_reps[sales_reps["status"] == "Active"]

target_orders = 60000

while order_id <= target_orders:
    order_date = random.choice(all_dates)
    order_year = order_date.year
    order_month = order_date.month

    customer = active_customers.sample(1).iloc[0]
    region_id = customer["region_id"]

    region_reps = active_sales_reps[active_sales_reps["region_id"] == region_id]
    if len(region_reps) == 0:
        sales_rep = active_sales_reps.sample(1).iloc[0]
    else:
        sales_rep = region_reps.sample(1).iloc[0]

    order_probability = (
        month_multipliers[order_month]
        * year_multipliers[order_year]
        * region_multipliers[region_id]
    )

    if random.random() > min(order_probability / 1.8, 0.95):
        continue

    order_status = random.choices(
        ["Completed", "Returned", "Cancelled", "Pending"],
        weights=[0.88, 0.05, 0.04, 0.03]
    )[0]

    payment_method = random.choice(["Credit Card", "ACH", "Wire Transfer", "Invoice"])

    num_items = random.choices([1, 2, 3, 4, 5], weights=[0.40, 0.30, 0.17, 0.09, 0.04])[0]

    selected_products = products.sample(num_items)

    total_amount = 0

    for _, product in selected_products.iterrows():
        category_id = product["category_id"]

        base_quantity = random.choices(
            [1, 2, 3, 4, 5, 10, 15, 20],
            weights=[0.28, 0.24, 0.18, 0.10, 0.08, 0.06, 0.04, 0.02]
        )[0]

        customer_type = customer["customer_type"]

        if customer_type == "Enterprise":
            quantity = int(base_quantity * random.choice([2, 3, 4]))
        elif customer_type == "Small Business":
            quantity = int(base_quantity * random.choice([1, 2]))
        else:
            quantity = base_quantity

        seasonal_boost = month_multipliers[order_month]
        category_boost = category_multipliers[category_id]

        unit_price = product["unit_price"] * random.uniform(0.92, 1.08)
        unit_cost = product["unit_cost"] * random.uniform(0.96, 1.06)

        # Legacy products decline harder over time
        if category_id == 6 and order_year == 2025:
            unit_price *= 0.88

        # Holiday pricing lift
        if order_month in [11, 12]:
            unit_price *= random.uniform(1.03, 1.10)

        quantity = max(1, int(quantity * seasonal_boost * category_boost))

        line_total = round(quantity * unit_price, 2)
        gross_profit = round((unit_price - unit_cost) * quantity, 2)

        if order_status in ["Returned", "Cancelled"]:
            line_total = round(line_total * -1, 2)
            gross_profit = round(gross_profit * -1, 2)

        order_details_list.append({
            "order_detail_id": order_detail_id,
            "order_id": order_id,
            "product_id": product["product_id"],
            "quantity": quantity,
            "unit_price": round(unit_price, 2),
            "unit_cost": round(unit_cost, 2),
            "line_total": line_total,
            "gross_profit": gross_profit
        })

        total_amount += line_total
        order_detail_id += 1

    orders_list.append({
        "order_id": order_id,
        "customer_id": customer["customer_id"],
        "order_date": order_date,
        "region_id": region_id,
        "sales_rep_id": sales_rep["sales_rep_id"],
        "order_status": order_status,
        "payment_method": payment_method,
        "total_amount": round(total_amount, 2)
    })

    order_id += 1

orders = pd.DataFrame(orders_list)
order_details = pd.DataFrame(order_details_list)

# -----------------------------
# EXPORT DIMENSION TABLES
# -----------------------------

import os

output_path = os.path.join("data", "raw")
os.makedirs(output_path, exist_ok=True)

regions.to_csv(os.path.join(output_path, "regions.csv"), index=False)
categories.to_csv(os.path.join(output_path, "categories.csv"), index=False)
products.to_csv(os.path.join(output_path, "products.csv"), index=False)
sales_reps.to_csv(os.path.join(output_path, "sales_reps.csv"), index=False)
customers.to_csv(os.path.join(output_path, "customers.csv"), index=False)
calendar.to_csv(os.path.join(output_path, "calendar.csv"), index=False)

orders.to_csv(os.path.join(output_path, "orders.csv"), index=False)
order_details.to_csv(os.path.join(output_path, "order_details.csv"), index=False)

print("Dimension tables exported successfully.")