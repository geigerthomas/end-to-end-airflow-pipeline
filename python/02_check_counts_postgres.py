import psycopg2

PG_HOST = "localhost"
PG_PORT = 5433
PG_DB = "pipeline_db"
PG_USER = "pipeline_user"
PG_PASS = "pipeline_pass"

def main():
    conn = psycopg2.connect(
        host=PG_HOST, port=PG_PORT, dbname=PG_DB, user=PG_USER, password=PG_PASS
    )
    try:
        with conn.cursor() as cur:
            for t in ["dim_customers", "dim_products", "dim_costs", "fact_orders"]:
                cur.execute(f"SELECT COUNT(*) FROM {t};")
                print(f"{t}: {cur.fetchone()[0]}")
    finally:
        conn.close()

if __name__ == "__main__":
    main()