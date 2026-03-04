End-to-End Data Pipeline with Airflow

    Project Overview:
        This project implements an end-to-end data pipeline using Python, PostgreSQL, Docker, and Apache Airflow.
        The focus is on building a reproducible, orchestrated ETL workflow that ingests raw data, persists it in a relational database, applies SQL-based transformations, and performs basic data validation.

    Goal:
        The primary goals of this project are:
            - Build a complete ETL pipeline from raw data to analytics-ready tables
            - Orchestrate the pipeline using Apache Airflow
            - Use PostgreSQL as a production-like persistence layer
            - Create a reproducible local setup using Docker Compose

    Tech Stack:
        - Python
        - PostgreSQL
        - Apache Airflow 
        - Docker & Docker Compose
        - QL

    Data Model:
        The pipeline uses a star-schema-inspired data model:
            Dimension Tables:
                - dim_customers 
                - dim_products 
                - dim_costs 

            Fact Table:
                - fact_orders 


    Pipeline:
        The Airflow DAG consists of the following steps:
        1. Create Tables
        2. Load CSV Data
        3. Transform Views
        4. Data Validation:

    Key Business Insights:

        Based on the transformed views, the data can be used to analyze:
            - Sales volume and revenue distribution across products
            - Customer order behavior
            - Cost structures associated with products or categories
            - Relationships between sales performance and cost drivers

    Recommendations:
        If this pipeline were extended for a production or business use case:
            - Introduce incremental loading instead of full reloads
            - Add more robust data quality rules (null checks, range checks)
            - Materialize selected views for performance-critical reporting
            - Integrate monitoring and alerting for pipeline failures

    How to Run:
        - Prerequisites
        - Start the Environment
        - Access Airflow
        - Run the Pipeline

    Project Structure:
        project-06-end-to-end-pipeline/
        ├─ dags/
        │  └─ p6_etl_dag.py
        ├─ python/
        │  ├─ 01_load_to_postgres.py
        │  └─ 03_check_counts_for_airflow.py
        ├─ sql/
        │  ├─ 00_init_databases.sql
        │  ├─ 01_create_tables_postgres.sql
        │  └─ 02_transform_views_postgres.sql
        ├─ data/
        │  └─ raw/
        │     ├─ customers.csv
        │     ├─ products.csv
        │     ├─ costs.csv
        │     └─ orders.csv
        └─ docker-compose.yml

What This Project Demonstrates:
    - End-to-end thinking from raw data to analytics-ready outputs
    - Practical use of Airflow for orchestration
    - Containerized development workflows with Docker
    - Relational data modeling for analytics use cases
    - Basic data validation as part of an ETL pipeline

Next Steps:
    - Improve idempotency and incremental loading strategies
    - Refactor tasks to use PythonOperator instead of BashOperator
    - Extend data quality checks and monitoring

