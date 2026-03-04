DROP TABLE IF EXISTS fact_orders;
DROP TABLE IF EXISTS dim_costs;
DROP TABLE IF EXISTS dim_products;
DROP TABLE IF EXISTS dim_customers;

CREATE TABLE dim_customers (
  customer_id   TEXT PRIMARY KEY,
  customer_name TEXT,
  segment       TEXT,
  country       TEXT,
  city          TEXT
);

CREATE TABLE dim_products (
  product_id    TEXT PRIMARY KEY,
  product_name  TEXT,
  category      TEXT,
  subcategory   TEXT
);

CREATE TABLE dim_costs (
  product_id TEXT PRIMARY KEY REFERENCES dim_products(product_id),
  unit_cost  NUMERIC(12,4) NOT NULL
);

CREATE TABLE fact_orders (
  order_id      TEXT NOT NULL,
  order_date    DATE NOT NULL,
  customer_id   TEXT NOT NULL REFERENCES dim_customers(customer_id),
  product_id    TEXT NOT NULL REFERENCES dim_products(product_id),
  region        TEXT,
  quantity      INTEGER NOT NULL,
  unit_price    NUMERIC(12,4) NOT NULL,
  discount_pct  NUMERIC(8,6) DEFAULT 0.0,
  PRIMARY KEY (order_id, product_id)
);

CREATE INDEX IF NOT EXISTS idx_orders_date ON fact_orders(order_date);
CREATE INDEX IF NOT EXISTS idx_orders_customer ON fact_orders(customer_id);
CREATE INDEX IF NOT EXISTS idx_orders_product ON fact_orders(product_id);