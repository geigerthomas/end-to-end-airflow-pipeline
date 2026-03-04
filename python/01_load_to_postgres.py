import os
from pathlib import Path
import pandas as pd
import psycopg2
from psycopg2.extras import execute_values

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
SQL_PATH = ROOT / "sql" / "01_create_tables_postgres.sql"

PG_HOST = os.getenv("PG_HOST", "postgres")
PG_PORT = int(os.getenv("PG_PORT", "5432"))
PG_DB   = os.getenv("PG_DB", "pipeline_db")
PG_USER = os.getenv("PG_USER", "pipeline_user")
PG_PASS = os.getenv("PG_PASS", "pipeline_pass")


def run_sql(conn, sql_text: str):
    with conn.cursor() as cur:
        cur.execute(sql_text)

def load_df(conn, df: pd.DataFrame, table: str):
    cols = list(df.columns)
    values = [tuple(x) for x in df.to_numpy()]
    template = "(" + ",".join(["%s"] * len(cols)) + ")"

    sql = f"INSERT INTO {table} ({', '.join(cols)}) VALUES %s"
    with conn.cursor() as cur:
        execute_values(cur, sql, values, template=template, page_size=2000)

def main():
    conn = psycopg2.connect(
        host=PG_HOST, port=PG_PORT, dbname=PG_DB, user=PG_USER, password=PG_PASS
    )
    conn.autocommit = False

    try:
        run_sql(conn, SQL_PATH.read_text(encoding="utf-8"))
        conn.commit()
        print("✅ Tables created")

        with conn.cursor() as cur:
            cur.execute("""
                TRUNCATE TABLE
                    fact_orders,
                    dim_customers,
                    dim_products,
                    dim_costs;
            """)
        conn.commit()
        print("✅ Tables truncated")

        
        customers = pd.read_csv(RAW / "customers.csv")
        products  = pd.read_csv(RAW / "products.csv")
        costs     = pd.read_csv(RAW / "costs.csv")
        orders    = pd.read_csv(RAW / "orders.csv")


        orders["order_date"] = pd.to_datetime(orders["order_date"]).dt.date

        load_df(conn, customers, "dim_customers")
        print(f"✅ Loaded dim_customers: {len(customers)}")

        load_df(conn, products, "dim_products")
        print(f"✅ Loaded dim_products: {len(products)}")

        load_df(conn, costs, "dim_costs")
        print(f"✅ Loaded dim_costs: {len(costs)}")

        load_df(conn, orders, "fact_orders")
        print(f"✅ Loaded fact_orders: {len(orders)}")

        conn.commit()
        print("✅ Load committed")

    except Exception as e:
        conn.rollback()
        raise
    finally:
        conn.close()

if __name__ == "__main__":
    main()