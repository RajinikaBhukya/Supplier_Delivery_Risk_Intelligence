
-- ==========================================
-- PROJECT: SUPPLIER DELIVERY RISK INTELLIGENCE
-- SQL: DATA EXPLORATION
-- ==========================================

-- 1. Select the project database
USE supplier_delivery_risk;

-- 2. Check the total number of records
SELECT COUNT(*)
FROM delivery_orders;

-- 3. Display the first 10 records
SELECT *
FROM delivery_orders
LIMIT 10;

-- 4. Find orders with lead time greater than 60 days
SELECT *
FROM delivery_orders
WHERE lead_time_days > 60;

-- 5. Count orders taking more than 60 day
SELECT COUNT(*) AS orders_over_60_days
From delivery_orders
WHERE lead_time_days > 60;

-- 6. Calculate lead-time statistics
SELECT
	AVG(lead_time_days) AS average_lead_time,
    MIN(lead_time_days) AS minimum_lead_time,
    MAX(lead_time_days) AS maximum_lead_time
FROM delivery_orders;

--7.Average lead time by transport mode

SELECT
transport_mode,
COUNT(*) AS total_orders,
AVG(lead_time_days) AS average_lead_time
FROM delivery_orders
GROUP BY transport_mode
ORDER BY average_lead_time DESC;

--8.supplier-wise  delivery performance

SELECT
supplier_id,
COUNT(*) AS total_orders,
AVG(lead_time_days) AS average_lead_time
FROM delivery_orders
GROUP BY supplier_id
ORDER by average_lead_time DESC;

-- 9.SEASON-WISE DELIVERY ANALYSIS
SELECT
season,
COUNT(*) AS total_orders,
AVG(lead_time_days) AS average_lead_time
FROM delivery_orders
GROUP BY season
ORDER BY average_lead_time DESC;

--10.warehouse load analysis(Numeric values)
SELECT 
warehouse_load,
COUNT(*) AS total_orders,
AVG(lead_time_days) AS average_lead_time
FROM delivery_orders
GROUP BY warehouse_load
ORDER BY average_lead_time DESC;


--11.warehouse load analysis(low,medium,high)
SELECT 
CASE
WHEN warehouse_load <=0.33 THEN 'Low'
WHEN warehouse_load <=0.66 THEN 'Medium'
ELSE 'HIGH'
END AS warehouse_category,

COUNT(*) AS total_orders,
AVG(lead_time_days) AS average_lead_time

FROM delivery_orders
GROUP BY warehouse_category
ORDER BY average_lead_time DESC;


--12.Distance-wise delivery analysis
SELECT
CASE
WHEN distance_km <= 500 THEN 'Short'
WHEN distance_km <=1000 THEN 'Medium'
WHEN distance_km <=1500 THEN 'Long'
ELSE 'Very Long'
END AS distance_category,

COUNT(*) AS total_orders,
AVG(lead_time_days) AS average_lead_time

FROM delivery_orders
GROUP BY distance_category
ORDER BY average_lead_time DESC;

--Query 13 – suppliers for further investigation
SELECT
supplier_id,
COUNT(*) AS total_orders,
AVG(lead_time_days) AS average_lead_time,
AVG(delay_history) AS average_delay_history

FROM delivery_orders
GROUP BY supplier_id
HAVING AVG(lead_time_days) >(
SELECT AVG(lead_time_days)
FROM delivery_orders
)
AND AVG(delay_history)>(
SELECT AVG(delay_history)
FROM delivery_orders
)
ORDER BY average_lead_time DESC;
14.--Distance vs transport mode
SELECT
    transport_mode,
    CASE
        WHEN distance_km <= 500 THEN 'Short'
        WHEN distance_km <= 1000 THEN 'Medium'
        WHEN distance_km <= 1500 THEN 'Long'
        ELSE 'Very Long'
    END AS distance_category,
    COUNT(*) AS total_orders,
    AVG(lead_time_days) AS average_lead_time
FROM delivery_orders
GROUP BY transport_mode, distance_category
ORDER BY distance_category, average_lead_time DESC;

--15.order quantity analysis
SELECT
    CASE
        WHEN order_quantity <= 250 THEN 'Small'
        WHEN order_quantity <= 500 THEN 'Medium'
        ELSE 'Large'
    END AS quantity_category,
    COUNT(*) AS total_orders,
    AVG(lead_time_days) AS average_lead_time
FROM delivery_orders
GROUP BY quantity_category
ORDER BY average_lead_time DESC;