WITH ordered_dates AS (
    SELECT DISTINCT cust_id, Order_date 
    FROM Orders
    ORDER BY cust_id, Order_date
),
consecutive_groups AS (
    SELECT 
        Cust_id,
        Order_date,
		Order_date - (ROW_NUMBER() OVER (PARTITION BY cust_id ORDER BY Order_date)) * INTERVAL '1 day' AS grp
    FROM ordered_dates
)
SELECT 
    c.id, c.first_name, c.last_name,
    MIN(cg.Order_date) AS start_date,
    MAX(cg.Order_date) AS end_date,
    COUNT(*) AS consecutive_days
FROM consecutive_groups cg
JOIN Customer c ON cg.Cust_id = c.id
GROUP BY c.id, c.first_name, c.last_name, cg.grp
HAVING COUNT(*) > 1
ORDER BY c.id, start_date;