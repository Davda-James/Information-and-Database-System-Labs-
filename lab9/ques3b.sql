with order_counts as (
	select cust_id, count(*) as num_orders
  from orders
  where order_date > '2024-1-16'
  group by cust_id
)
SELECT avg(num_orders) as avg_order_post_date
from order_counts;