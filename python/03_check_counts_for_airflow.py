import psycopg2

PG_HOST = "postgres"   
PG_PORT = 5432
PG_DB = "pipeline_db"
PG_USER = "pipeline_user"
PG_PASS = "pipeline_pass"

EXPECTED = {
    "dim_customers": 793,
    "dim_products": 1862,
    "dim_costs": 1862,
    "fact_orders": 9986
}

def main():
    conn = psycopg2.connect(
        host=PG_HOST, port=PG_PORT, dbname=PG_DB, user=PG_USER, password=PG_PASS
    )
    try:
        with conn.cursor() as cur:
            for table, exp in EXPECTED.items():
                cur.execute(f"SELECT COUNT(*) FROM {table};")
                got = cur.fetchone()[0]
                if got != exp:
                    raise RuntimeError(f"Count mismatch for {table}: expected {exp}, got {got}")
                print(f"✅ {table}: {got}")
    finally:
        conn.close()

if __name__ == "__main__":
    main()