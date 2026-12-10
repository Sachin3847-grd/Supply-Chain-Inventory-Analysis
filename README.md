# Supply Chain & Inventory Analysis

## Project Overview
This project focuses on analyzing supply chain and inventory management data to identify business trends, improve inventory efficiency, monitor supplier performance, and optimize warehouse operations.

The project uses Python for data cleaning and exploratory data analysis (EDA), SQL (MySQL) for data analysis and business queries, and Streamlit for interactive dashboard development.

## Project Objectives
- Analyze total sales and units sold.
- Identify top-performing products (SKUs).
- Evaluate warehouse performance.
- Analyze supplier delivery lead times.
- Identify inventory shortages and stockout risks.
- Compare actual sales with demand forecasts.
- Support better inventory planning and business decision-making.

## Technologies Used

### 1. Python
Python was used for data cleaning, preprocessing, data manipulation, and exploratory data analysis.

**Python Libraries:**

| Library | Purpose |
|---|---|
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations and calculations |
| Matplotlib | Data visualization |
| Seaborn | Statistical data visualization |
| Streamlit | Interactive dashboard development |

### 2. SQL (MySQL)
MySQL was used to perform database management, data exploration, business analysis, and KPI calculations.

**SQL Concepts Used:**

- **Database Creation:** Created a MySQL database to store and manage supply chain data.
- **Table Creation:** Designed tables with appropriate column names and data types.
- **Data Importing:** Imported cleaned CSV data into MySQL tables.
- **SELECT Statement:** Retrieved required records from the database.
- **WHERE Clause:** Filtered records based on specific business conditions.
- **ORDER BY:** Sorted sales, inventory, and supplier records.
- **GROUP BY:** Grouped data by SKU, warehouse, supplier, and region.
- **HAVING Clause:** Filtered aggregated business results.
- **Aggregate Functions:** Used SUM(), AVG(), COUNT(), MIN(), and MAX() to calculate business metrics.
- **Joins:** Combined related information from multiple tables where applicable.
- **Subqueries:** Used nested queries to perform advanced analysis.
- **Common Table Expressions (CTEs):** Organized complex SQL queries into readable sections.
- **Window Functions:** Used RANK(), DENSE_RANK(), ROW_NUMBER(), and analytical functions for ranking and comparisons.
- **CASE Statements:** Categorized inventory and stockout conditions.
- **Date Functions:** Analyzed sales and inventory trends over time.
- **KPI Analysis:** Calculated total sales, total units sold, average unit price, and other business performance indicators.

### 3. Tools
- Visual Studio Code
- MySQL Workbench
- Python
- Streamlit
- Git and GitHub

## Dataset Description

The dataset contains supply chain and inventory-related information.

**Important Columns:**
- Date
- SKU ID
- Warehouse ID
- Supplier ID
- Region
- Units Sold
- Inventory Level
- Supplier Lead Time Days
- Reorder Point
- Order Quantity
- Unit Cost
- Unit Price
- Promotion Flag
- Stockout Flag
- Demand Forecast

## Project Workflow

1. Data Collection – Loaded the original supply chain dataset.
2. Data Cleaning – Handled missing values, duplicates, invalid records, and data inconsistencies using Python.
3. Exploratory Data Analysis – Explored sales, inventory, suppliers, and warehouse performance.
4. SQL Analysis – Imported cleaned data into MySQL and performed business analysis using SQL queries.
5. Dashboard Development – Developed an interactive dashboard using Streamlit.
6. Business Insights – Identified trends and opportunities for improving inventory management.

## Key Performance Indicators (KPIs)

- Total Sales Revenue
- Total Units Sold
- Average Unit Price
- Total Inventory
- Average Supplier Lead Time
- Total Orders
- Stockout Analysis
- Demand Forecast Analysis

## Business Insights

The analysis helps businesses:
- Identify high-demand and low-demand products.
- Monitor inventory availability.
- Understand supplier delivery performance.
- Identify warehouse-level performance differences.
- Reduce stockout risks.
- Improve reorder planning.
- Make data-driven supply chain decisions.

## Project Structure

```text
Supply_Chain_Inventory_Analysis/
│
├── supply_chain.csv
├── cleaned_supply_chain.csv
├── data_cleaning.py
├── supply_chain_dashboard.py
├── requirements.txt
├── README.md
│
└── SQL/
    ├── 01_create_database.sql
    ├── 02_data_analysis.sql
```

## Conclusion

This project demonstrates practical data analytics skills using Python, SQL, and Streamlit. It transforms raw supply chain data into meaningful business insights that can help improve inventory control, supplier management, warehouse efficiency, and overall supply chain performance.

## Author
Data Analytics Project – Supply Chain & Inventory Analysis