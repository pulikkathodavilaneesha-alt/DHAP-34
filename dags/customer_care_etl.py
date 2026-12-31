import csv
from datetime import datetime

from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.providers.postgres.hooks.postgres import PostgresHook


CSV_FILE = "/opt/airflow/data/customer_care_emails.csv"


def extract_data():
    with open(CSV_FILE, "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    if not rows:
        raise ValueError("CSV file is empty")

    return rows


def transform_data(ti):
    rows = ti.xcom_pull(task_ids="extract_data")

    cleaned_rows = []

    for row in rows:
        cleaned = {
            key: (value.strip() if value else None)
            for key, value in row.items()
        }

        satisfaction = cleaned.get("customer_satisfaction")

        if satisfaction is not None:
            cleaned["customer_satisfaction"] = float(
                satisfaction
            )

        cleaned_rows.append(cleaned)

    ti.xcom_push(
        key="cleaned_rows",
        value=cleaned_rows
    )


def load_data(ti):
    rows = ti.xcom_pull(
        task_ids="transform_data",
        key="cleaned_rows"
    )

    columns = [
        "subject",
        "sender",
        "receiver",
        "timestamp",
        "message_body",
        "thread_id",
        "email_types",
        "email_status",
        "email_criticality",
        "product_types",
        "agent_effectivity",
        "agent_efficiency",
        "customer_satisfaction"
    ]

    hook = PostgresHook(
        postgres_conn_id="target_postgres"
    )

    conn = hook.get_conn()

    try:
        with conn.cursor() as cursor:

            column_sql = ", ".join(
                f'"{column}" {"DOUBLE PRECISION" if column == "customer_satisfaction" else "TEXT"}'
                for column in columns
            )

            cursor.execute(
                f"""
                CREATE TABLE IF NOT EXISTS customer_care_emails (
                    id BIGSERIAL PRIMARY KEY,
                    {column_sql}
                )
                """
            )

            cursor.execute(
                "TRUNCATE TABLE customer_care_emails RESTART IDENTITY"
            )

            placeholders = ", ".join(
                ["%s"] * len(columns)
            )

            insert_sql = f"""
                INSERT INTO customer_care_emails
                ({", ".join(f'"{c}"' for c in columns)})
                VALUES ({placeholders})
            """

            values = [
                tuple(row.get(column) for column in columns)
                for row in rows
            ]

            cursor.executemany(insert_sql, values)

        conn.commit()

        print("Loaded records:", len(rows))

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()


with DAG(
    dag_id="customer_care_etl",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
    tags=["data-engineering", "etl"]
) as dag:

    extract = PythonOperator(
        task_id="extract_data",
        python_callable=extract_data
    )

    transform = PythonOperator(
        task_id="transform_data",
        python_callable=transform_data
    )

    load = PythonOperator(
        task_id="load_data",
        python_callable=load_data
    )

    extract >> transform >> load