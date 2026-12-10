USE supply_chain_db;
show tables;
select * from cleaned_supply_chain;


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



-- Products available across multiple warehouses

SELECT
    sku_id,
    COUNT(DISTINCT warehouse_id) AS total_warehouses,
    SUM(inventory_level) AS total_inventory
FROM cleaned_supply_chain
GROUP BY sku_id
HAVING COUNT(DISTINCT warehouse_id) >= 2
ORDER BY total_warehouses DESC;

-- Create the supplier_summary table

USE supply_chain_db;

CREATE TABLE IF NOT EXISTS supplier_summary AS
SELECT
    supplier_id,
    ROUND(AVG(supplier_lead_time_days), 2) AS avg_lead_time,
    SUM(order_quantity) AS total_order_quantity,
    COUNT(*) AS total_records
FROM cleaned_supply_chain
GROUP BY supplier_id;

SHOW TABLES;

SELECT *
FROM supplier_summary;

-- Try the JOIN again
SELECT
    s.sku_id,
    s.supplier_id,
    s.region,
    s.units_sold,
    ss.avg_lead_time,
    ss.total_order_quantity
FROM cleaned_supply_chain AS s
INNER JOIN supplier_summary AS ss
    ON s.supplier_id = ss.supplier_id
LIMIT 20;

-- LEFT JOIN supplier analysis

SELECT
    s.supplier_id,
    ss.avg_lead_time,
    ss.total_order_quantity,
    ss.total_records
FROM supply_chain AS s
LEFT JOIN supplier_summary AS ss
    ON s.supplier_id = ss.supplier_id
LIMIT 20;


-- Find suppliers with longer delivery times

SELECT
    supplier_id,
    avg_lead_time,
    total_order_quantity
FROM supplier_summary
WHERE avg_lead_time > (
    SELECT AVG(avg_lead_time)
    FROM supplier_summary
)
ORDER BY avg_lead_time DESC;

-- Find products with low inventory
USE supply_chain_db;

WITH Low_Inventory AS (
    SELECT
        sku_id,
        warehouse_id,
        inventory_level,
        reorder_point
    FROM cleaned_supply_chain
    WHERE inventory_level <= reorder_point
)
SELECT
    sku_id,
    warehouse_id,
    inventory_level,
    reorder_point
FROM Low_Inventory
ORDER BY inventory_level ASC;


-- Count low-stack products by warehouse

WITH Low_Inventory AS (
    SELECT
        warehouse_id,
        sku_id
    FROM cleaned_supply_chain
    WHERE inventory_level <= reorder_point
)
SELECT
    warehouse_id,
    COUNT(DISTINCT sku_id) AS low_stock_products
FROM Low_Inventory
GROUP BY warehouse_id
ORDER BY low_stock_products DESC;


-- Rank products by total sales

WITH Product_Sales AS (
    SELECT
        sku_id,
        SUM(units_sold) AS total_units_sold
    FROM cleaned_supply_chain
    GROUP BY sku_id
)
SELECT
    sku_id,
    total_units_sold,
    RANK() OVER (
        ORDER BY total_units_sold DESC
    ) AS sales_rank
FROM Product_Sales;