# DHAP-34: Local CSV to PostgreSQL Using Dockerized Apache Airflow

## 1. Project Overview

This project implements an automated ETL (Extract, Transform, Load) pipeline that loads customer-care email data from a local CSV file into a PostgreSQL database using Apache Airflow and Docker.

The pipeline is orchestrated through an Apache Airflow DAG, which manages the execution of the data-loading workflow.

Docker Compose is used to run and manage the Airflow and PostgreSQL services in a containerized environment.

## 2. Project Objectives

- Load customer-care email data from a local CSV file into PostgreSQL.
- Automate the data-loading process using Apache Airflow.
- Use Docker Compose to manage the required services.
- Define the dataset metadata and schema using YAML configuration files.
- Create the PostgreSQL destination table using SQL DDL.
- Verify the loaded data and database structure.
- Test repeated pipeline execution to check for unintended duplicate records.

## 3. Dataset Information

**Dataset:** Customer Care Emails

**Source:** Hugging Face

**Source dataset:** `rtweera/customer_care_emails`

**Source file:** `data/customer_care_emails.csv`

**Number of records:** 2,259

**Number of source columns:** 13

**Destination database:** `customer_support`

**Destination table:** `customer_care_emails`

The dataset contains customer-care email information, including:

- Subject
- Sender
- Receiver
- Timestamp
- Message body
- Thread ID
- Email types
- Email status
- Email criticality
- Product types
- Agent effectivity
- Agent efficiency
- Customer satisfaction

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Pipeline implementation |
| Apache Airflow 2.10.5 | Workflow orchestration |
| PostgreSQL 16 | Destination database |
| Docker | Containerization |
| Docker Compose | Service management |
| SQL | Database table creation and verification |
| YAML | Dataset metadata and schema configuration |
| Git and GitHub | Version control |

## 5. Project Structure

```text
DHAP-34/
│
├── config/
│   ├── manifest.yaml
│   ├── schema.yaml
│   └── ddl.sql
│
├── dags/
│   └── customer_care_etl.py
│
├── data/
│   └── customer_care_emails.csv
│
├── scripts/
│
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yaml
├── requirements.txt
└── README.md
```

## 6. Configuration Files

### manifest.yaml

Contains dataset metadata, source information, source file location, and destination database details.

### schema.yaml

Defines the dataset columns, data types, and nullability.

### ddl.sql

Contains the SQL statement for creating the destination PostgreSQL table.

The destination table includes an automatically generated `id` column as its primary key, in addition to the 13 source columns.

## 7. Docker Environment

The project uses Docker Compose to manage the following services:

| Service | Purpose |
|---|---|
| airflow-webserver | Provides the Airflow web interface |
| airflow-scheduler | Schedules and executes DAG tasks |
| airflow-triggerer | Manages deferred Airflow tasks |
| postgres | Airflow metadata database |
| target_postgres | Destination PostgreSQL database |

### Access Information

- Airflow UI: http://localhost:8080
- PostgreSQL destination host port: 5433
- Airflow metadata PostgreSQL host port: 5432

## 8. Setup and Execution

### Prerequisites

- Docker Desktop
- Docker Compose
- Git
- Visual Studio Code (recommended)

### Step 1: Clone the repository

```bash
git clone https://github.com/pulikkathodavilaneesha-alt/airflow-dag-configs.git
cd airflow-dag-configs
```

Navigate to the directory containing the DHAP-34 project files if they are stored in a subdirectory.

### Step 2: Configure environment variables

Create the local `.env` file using `.env.example` as a reference.

Provide the required database and Airflow configuration values locally.

Do not commit the `.env` file or expose credentials in the repository.

### Step 3: Start Docker services

```bash
docker compose up -d
```

### Step 4: Check the services

```bash
docker compose ps
```

### Step 5: Verify Airflow

```bash
docker compose exec airflow-scheduler python -c "import airflow; print(airflow.__version__)"
```

Expected version:

```text
2.10.5
```

### Step 6: Check registered DAGs

```bash
docker compose exec airflow-scheduler airflow dags list
```

The following DAG should be available:

```text
customer_care_etl
```

### Step 7: Check DAG import errors

```bash
docker compose exec airflow-scheduler airflow dags list-import-errors
```

Expected result:

```text
No data found.
```

### Step 8: Execute the pipeline

Open the Airflow interface:

http://localhost:8080

Locate `customer_care_etl` and trigger a DAG run.

Monitor the execution through the Graph view and task logs.

## 9. PostgreSQL Data Verification

The destination database is `customer_support`, and the destination table is `customer_care_emails`.

### Check the total number of records

```powershell
"SELECT COUNT(*) FROM customer_care_emails;" | docker compose exec -T target_postgres sh -c 'psql -U $POSTGRES_USER -d $POSTGRES_DB'
```

Expected result:

```text
2259
```

### Retrieve sample records

```powershell
"SELECT * FROM customer_care_emails LIMIT 10;" | docker compose exec -T target_postgres sh -c 'psql -U $POSTGRES_USER -d $POSTGRES_DB'
```

### Verify table structure

```powershell
"\d customer_care_emails" | docker compose exec -T target_postgres sh -c 'psql -U $POSTGRES_USER -d $POSTGRES_DB'
```

## 10. Pipeline Verification

The following checks are included in the project verification process:

- Airflow services and DAG registration.
- DAG import-error verification.
- Successful execution of the ETL workflow.
- PostgreSQL destination record-count verification.
- Sample-record inspection.
- Destination table structure verification.
- Duplicate ID checking.
- Repeated pipeline execution to verify idempotency.

The expected destination record count is 2,259, matching the source dataset.

## 11. Idempotency Testing

Idempotency testing checks whether repeated execution of the pipeline introduces unintended duplicate records.

The pipeline is executed more than once, and the PostgreSQL record count is checked after each execution.

The expected result is that the destination table continues to contain 2,259 records after a successful repeat execution.

## 12. Security and Environment Management

- Database credentials are maintained in the local environment configuration.
- The `.env` file is excluded from Git tracking.
- `.env.example` contains configuration placeholders rather than actual credentials.
- Sensitive information should not be included in the source code or GitHub repository.

## 13. Demo Video

A project demonstration video is prepared to explain and demonstrate:

1. Project overview and objectives.
2. GitHub repository and project structure.
3. Dataset and configuration files.
4. Docker services.
5. Airflow DAG implementation.
6. DAG execution through the Airflow interface.
7. PostgreSQL data verification.
8. Idempotency testing.

**Demo video:** https://www.loom.com/share/a134c207e2604e2588809a98622d506b

## 14. Conclusion

This project demonstrates the implementation of an automated ETL pipeline using a local CSV dataset, Dockerized Apache Airflow, and PostgreSQL.

It provides practical experience with workflow orchestration, containerization, database operations, SQL, configuration management, and data pipeline verification.

The project demonstrates how Apache Airflow can be used to coordinate and monitor a data-loading workflow in a containerized environment.

## 15. Repository

**GitHub:** https://github.com/pulikkathodavilaneesha-alt/airflow-dag-configs