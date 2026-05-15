# RetailOps Intelligence System

## Overview

The RetailOps Intelligence System is a full-scale business intelligence and operational analytics project designed to simulate a real-world enterprise reporting environment.

This project integrates Python, SQL, SQLite, and Power BI to create a centralized analytics platform for monitoring sales performance, operational KPIs, regional performance, profitability, product mix, and sales operations across a fictional global electronics distribution company.

The objective of this project is to demonstrate practical business intelligence workflows commonly used in:

- Data Analysis
- Operations Analysis
- Business Intelligence
- Reporting Analysis
- Systems Engineering
- Operational Reporting
- Executive KPI Monitoring

---

# Dashboard Overview

![Dashboard Overview](screenshots/dashboard_overview.png)

---

# Key Features

- Multi-year simulated enterprise sales dataset
- Realistic seasonal sales fluctuations and business trends
- Relational database architecture using SQLite
- SQL-based KPI and operational analysis
- Interactive Power BI executive dashboard
- DAX measures for dynamic KPI calculations
- Regional sales performance analysis
- Product mix and operational reporting visuals
- Sales pipeline funnel simulation
- Interactive dashboard filtering

---

# Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data generation and ETL workflows |
| Pandas | Dataset creation and manipulation |
| SQLite | Relational database storage |
| SQL | KPI and business analysis queries |
| Power BI | Dashboard development and visualization |
| DAX | Dynamic KPI calculations |
| Excel | Initial data validation |
| Git & GitHub | Version control and portfolio hosting |

---

# Business Objectives

The RetailOps Intelligence System was designed to support realistic executive and operational reporting workflows, including:

- Monitoring company-wide revenue performance
- Tracking profitability and gross margin trends
- Evaluating regional business performance
- Analyzing seasonal sales fluctuations
- Monitoring sales representative performance
- Visualizing product category mix
- Supporting data-driven operational decisions

---

# Project Structure

```text
RetailOps-Intelligence-System/
│
├── data/
│   └── raw/
│
├── database/
│   └── retailops.db
│
├── documentation/
│   ├── Database_Schema.md
│   └── Project_Overview.md
│
├── powerbi/
│   └── RetailOps-Intelligence-System.pbix
│
├── screenshots/
│   ├── dashboard_overview.png
│   ├── powerbi_data_model.png
│   ├── sql_monthly_revenue_query.png
│   └── sql_regional_revenue_query.png
│
├── scripts/
│   ├── analysis_queries.sql
│   ├── create_database.py
│   └── generate_data.py
│
└── README.md
```

---

# Data Modeling

The project utilizes a relational star-schema style data model consisting of:

### Fact Tables
- orders
- order_details

### Dimension Tables
- customers
- products
- categories
- regions
- sales_reps
- calendar

---

# Example SQL Analysis

## Regional Revenue Performance

![Regional Revenue Query](screenshots/sql_regional_revenue_query.png)

## Monthly Revenue Trends

![Monthly Revenue Query](screenshots/sql_monthly_revenue_query.png)

---

# Power BI Data Model

![Power BI Data Model](screenshots/powerbi_data_model.png)

---

# Key Dashboard Insights

The dashboard highlights several realistic operational and business intelligence insights, including:

- Strong Q4 seasonal sales growth
- Regional revenue performance variation
- Underperforming legacy product categories
- Sales representative performance differences
- Product mix distribution by unit sales
- Operational pipeline conversion stages

---

# Future Improvements

Potential future enhancements include:

- Forecasting and predictive analytics
- Inventory management reporting
- Direct database connectivity to Power BI
- Additional drillthrough dashboard pages
- Advanced DAX calculations
- Power BI Service deployment
- Mobile dashboard optimization

---

# Author

**Cameron Garner**

Business Intelligence / Operational Analytics Portfolio Project