# Database Schema

This document outlines the relational database structure used in the RetailOps Intelligence System project.

---

# Customers Table

Stores customer information for sales analysis and customer segmentation.

| Column | Type | Description |
|---|---|---|
| customer_id | INTEGER | Unique customer identifier |
| customer_name | TEXT | Customer or business name |
| customer_type | TEXT | Customer segment such as Retail, Small Business, Enterprise, or Education |
| region_id | INTEGER | Region where the customer is located |
| signup_date | DATE | Date the customer was first created |
| status | TEXT | Active or Inactive customer status |

---

# Regions Table

Stores geographic sales regions used for regional reporting.

| Column | Type | Description |
|---|---|---|
| region_id | INTEGER | Unique region identifier |
| region_name | TEXT | Region name such as North America, Europe, Asia Pacific, or South America |
| country_group | TEXT | Broader country or market grouping |
| seasonal_pattern | TEXT | General sales pattern for the region |

---

# Categories Table

Stores product category information.

| Column | Type | Description |
|---|---|---|
| category_id | INTEGER | Unique category identifier |
| category_name | TEXT | Product category name |
| category_description | TEXT | Description of the product category |

---

# Products Table

Stores product catalog information.

| Column | Type | Description |
|---|---|---|
| product_id | INTEGER | Unique product identifier |
| product_name | TEXT | Product name |
| category_id | INTEGER | Product category |
| unit_cost | DECIMAL | Cost to purchase or produce one unit |
| unit_price | DECIMAL | Standard selling price per unit |
| launch_date | DATE | Date product became available |
| product_status | TEXT | Active, Discontinued, or Seasonal |

---

# Sales Reps Table

Stores sales representative information for performance tracking.

| Column | Type | Description |
|---|---|---|
| sales_rep_id | INTEGER | Unique sales representative identifier |
| sales_rep_name | TEXT | Sales representative name |
| region_id | INTEGER | Assigned sales region |
| hire_date | DATE | Date the sales rep joined the company |
| quota | DECIMAL | Annual sales quota |
| status | TEXT | Active or Inactive employment status |

---

# Orders Table

Stores main order-level transaction data.

| Column | Type | Description |
|---|---|---|
| order_id | INTEGER | Unique order identifier |
| customer_id | INTEGER | Customer placing the order |
| order_date | DATE | Date the order was placed |
| region_id | INTEGER | Sales region associated with the order |
| sales_rep_id | INTEGER | Sales representative assigned to the order |
| order_status | TEXT | Completed, Returned, Cancelled, or Pending |
| payment_method | TEXT | Payment method used |
| total_amount | DECIMAL | Total order value |

---

# Order Details Table

Stores line-item details for each order.

| Column | Type | Description |
|---|---|---|
| order_detail_id | INTEGER | Unique order detail identifier |
| order_id | INTEGER | Related order |
| product_id | INTEGER | Product sold |
| quantity | INTEGER | Number of units sold |
| unit_price | DECIMAL | Selling price per unit at time of sale |
| unit_cost | DECIMAL | Cost per unit at time of sale |
| line_total | DECIMAL | Revenue for the line item |
| gross_profit | DECIMAL | Profit for the line item |

---

# Inventory Table

Stores product inventory levels over time.

| Column | Type | Description |
|---|---|---|
| inventory_id | INTEGER | Unique inventory record identifier |
| product_id | INTEGER | Product being tracked |
| region_id | INTEGER | Region where inventory is held |
| inventory_date | DATE | Date of inventory snapshot |
| stock_on_hand | INTEGER | Units currently available |
| reorder_level | INTEGER | Minimum desired stock level |
| units_received | INTEGER | Units added to inventory |
| units_sold | INTEGER | Units sold during the period |

---

# Calendar Table

Stores date-related fields for time intelligence and reporting.

| Column | Type | Description |
|---|---|---|
| date | DATE | Calendar date |
| year | INTEGER | Calendar year |
| quarter | TEXT | Quarter such as Q1, Q2, Q3, or Q4 |
| month | INTEGER | Month number |
| month_name | TEXT | Month name |
| week_of_year | INTEGER | Week number |
| day_of_week | TEXT | Day name |
| is_holiday_season | BOOLEAN | Indicates whether the date falls in a high-sales holiday period |
| season | TEXT | Business season such as Winter, Spring, Summer, or Fall |

---

# Table Relationships

| Relationship | Type |
|---|---|
| customers.region_id → regions.region_id | Many-to-One |
| products.category_id → categories.category_id | Many-to-One |
| sales_reps.region_id → regions.region_id | Many-to-One |
| orders.customer_id → customers.customer_id | Many-to-One |
| orders.region_id → regions.region_id | Many-to-One |
| orders.sales_rep_id → sales_reps.sales_rep_id | Many-to-One |
| order_details.order_id → orders.order_id | Many-to-One |
| order_details.product_id → products.product_id | Many-to-One |
| inventory.product_id → products.product_id | Many-to-One |
| inventory.region_id → regions.region_id | Many-to-One |
| orders.order_date → calendar.date | Many-to-One |
| inventory.inventory_date → calendar.date | Many-to-One |