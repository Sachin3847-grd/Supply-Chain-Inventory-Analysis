
CREATE DATABASE supply_chain_db;

USE supply_chain_db;
SHOW DATABASES;

CREATE TABLE supply_chain (
    date DATE,
    sku_id VARCHAR(50),
    warehouse_id VARCHAR(50),
    supplier_id VARCHAR(50),
    region VARCHAR(50),
    units_sold INT,
    inventory_level INT,
    supplier_lead_time_days INT,
    reorder_point INT,
    order_quantity INT,
    unit_cost DECIMAL(10,2),
    unit_price DECIMAL(10,2),
    promotion_flag TINYINT,
    stockout_flag TINYINT,
    demand_forecast DECIMAL(12,2)
);

show tables;
DESCRIBE supply_chain;


USE supply_chain_db;
show tables;
select * from cleaned_supply_chain;


USE supply_chain_db;

-- 1. Total records
SELECT COUNT(*) AS total_records
FROM cleaned_supply_chain;

-- 2. View first 10 records
SELECT *
FROM cleaned_supply_chain
LIMIT 10;

-- 3. Check table structure
DESCRIBE cleaned_supply_chain;

-- Total units Sold
SELECT SUM(units_sold) AS total_units_sold
FROM cleaned_supply_chain;

-- total Revenue
SELECT
    ROUND(SUM(units_sold * unit_price), 2) AS total_revenue
FROM cleaned_supply_chain;

-- Average Inventory
SELECT
    ROUND(AVG(inventory_level), 2) AS average_inventory
FROM cleaned_supply_chain;

-- Total Outstock Records
SELECT COUNT(*) AS stockout_records
FROM cleaned_supply_chain
WHERE stockout_flag = 1;

-- Sales by region
SELECT
    region,
    SUM(units_sold) AS total_units_sold
FROM cleaned_supply_chain
GROUP BY region
ORDER BY total_units_sold DESC;

-- Top 10 selling products
SELECT
    sku_id,
    SUM(units_sold) AS total_units_sold
FROM cleaned_supply_chain
GROUP BY sku_id
ORDER BY total_units_sold DESC
LIMIT 10;

-- Revenue by product
SELECT
    sku_id,
    ROUND(SUM(units_sold * unit_price), 2) AS total_revenue
FROM cleaned_supply_chain
GROUP BY sku_id
ORDER BY total_revenue DESC
LIMIT 10;

-- Product-wise average demand forecast
SELECT
    sku_id,
    ROUND(AVG(demand_forecast), 2) AS avg_demand
FROM cleaned_supply_chain
GROUP BY sku_id
ORDER BY avg_demand DESC;

-- Products with low inventory
SELECT
    sku_id,
    warehouse_id,
    inventory_level,
    reorder_point
FROM cleaned_supply_chain
WHERE inventory_level <= reorder_point
ORDER BY inventory_level ASC;

-- Products with stockouts
SELECT
    sku_id,
    COUNT(*) AS stockout_count
FROM cleaned_supply_chain
WHERE stockout_flag = 1
GROUP BY sku_id
ORDER BY stockout_count DESC;