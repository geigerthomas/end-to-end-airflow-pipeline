DROP VIEW IF EXISTS vw_order_enriched;
DROP VIEW IF EXISTS vw_kpi_monthly;

CREATE VIEW vw_order_enriched AS
SELECT
  o.order_id,
  o.order_date,
  to_char(o.order_date, 'YYYY-MM') AS order_month,

  o.customer_id,
  c.customer_name,
  c.segment,
  c.country,
  c.city,

  o.product_id,
  p.product_name,
  p.category,
  p.subcategory,

  o.region,
  o.quantity,
  o.unit_price,
  COALESCE(o.discount_pct, 0.0) AS discount_pct,
  COALESCE(k.unit_cost, 0.0) AS unit_cost,

  (o.quantity * o.unit_price) AS revenue_gross,
  (o.quantity * o.unit_price * COALESCE(o.discount_pct, 0.0)) AS discount_amount,
  (o.quantity * o.unit_price) - (o.quantity * o.unit_price * COALESCE(o.discount_pct, 0.0)) AS revenue_net,

  (o.quantity * COALESCE(k.unit_cost, 0.0)) AS cogs,
  ((o.quantity * o.unit_price) - (o.quantity * o.unit_price * COALESCE(o.discount_pct, 0.0)))
    - (o.quantity * COALESCE(k.unit_cost, 0.0)) AS gross_profit
FROM fact_orders o
LEFT JOIN dim_customers c ON c.customer_id = o.customer_id
LEFT JOIN dim_products p ON p.product_id = o.product_id
LEFT JOIN dim_costs k ON k.product_id = o.product_id;

CREATE VIEW vw_kpi_monthly AS
SELECT
  order_month,
  COUNT(DISTINCT order_id) AS orders,
  COUNT(DISTINCT customer_id) AS customers,
  SUM(quantity) AS units,
  ROUND(SUM(revenue_gross)::numeric, 2) AS revenue_gross,
  ROUND(SUM(discount_amount)::numeric, 2) AS discount_amount,
  ROUND(SUM(revenue_net)::numeric, 2) AS revenue_net,
  ROUND(SUM(cogs)::numeric, 2) AS cogs,
  ROUND(SUM(gross_profit)::numeric, 2) AS gross_profit,
  ROUND((SUM(gross_profit) / NULLIF(SUM(revenue_net),0))::numeric, 4) AS margin_pct,
  ROUND((SUM(revenue_net) / NULLIF(COUNT(DISTINCT order_id),0))::numeric, 2) AS aov_net
FROM vw_order_enriched
GROUP BY order_month
ORDER BY order_month;