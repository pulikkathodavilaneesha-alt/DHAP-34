# DHAP-34: Customer Care Emails ETL Pipeline

## 1. Project Overview

This project implements an automated ETL (Extract, Transform, Load) pipeline for customer care email data using Apache Airflow, Docker, and PostgreSQL.

The pipeline extracts customer care email records from a local CSV file, performs data transformation, and loads the processed records into a PostgreSQL database.

The project is designed to provide a reproducible, containerized data pipeline with configurable dataset metadata, schema definitions, and database table definitions.

## 2. Project Architecture

### Data Flow

Hugging Face Dataset → Local CSV → Apache Airflow → Extract → Transform → Load → PostgreSQL

### Main Components

- **Source:** Customer Care Emails dataset from Hugging Face.
- **Storage:** Local CSV file.
- **Orchestration:** Apache Airflow.
- **Containerization:** Docker Compose.
- **Destination:** PostgreSQL database.

## 3. Technologies Used

- Python 3.11
- Apache Airflow 2.10.5
- PostgreSQL 16
- Docker and Docker Compose
- pandas
- psycopg2
- Hugging Face Datasets
- YAML configuration

## 4. Dataset Information

**Dataset:** [Customer Care Emails Dataset](https://huggingface.co/datasets/rtweera/customer_care_emails)

- Total records: 2,259
- Source columns: 13
- Source file: `data/customer_care_emails.csv`
- Dataset format: CSV

The dataset contains customer support email information, including subject, sender, receiver, timestamp, message body, email classification, status, criticality, and customer satisfaction.

## 5. ETL Workflow

The Airflow DAG is named `customer_care_etl`.

It consists of three main tasks:

### 5.1 Extract

- Reads the customer care email CSV file from the local data directory.
- Loads the source records for further processing.

### 5.2 Transform

- Cleans unnecessary whitespace.
- Handles empty values.
- Converts customer satisfaction values into numeric format.
- Prepares the records for PostgreSQL insertion.

### 5.3 Load

- Connects to the destination PostgreSQL database.
- Creates the destination table when required.
- Inserts the transformed records into PostgreSQL.

## 6. Database Configuration

**Target database:** `customer_support`

**Target table:** `customer_care_emails`

The destination table contains 13 dataset columns and an additional auto-generated primary key named `id`.

The table definition is maintained in:

`config/ddl.sql`

The PostgreSQL destination service is configured through Docker Compose.

## 7. Configuration Files

The project uses YAML files to maintain dataset and schema configuration.

### `config/manifest.yaml`

Contains dataset metadata and source information.

### `config/schema.yaml`

Defines the dataset name, primary key configuration, column names, data types, and nullability.

### `config/ddl.sql`

Contains the SQL statement used to create the destination PostgreSQL table.

## 8. Project Structure

```text
DHAP-34/
├── config/
│   ├── ddl.sql
│   ├── manifest.yaml
│   └── schema.yaml
├── dags/
│   └── customer_care_etl.py
├── data/
│   └── customer_care_emails.csv
├── scripts/
│   └── download_dataset.py
├── docs/
├── logs/
├── plugins/
├── Dockerfile
├── docker-compose.yaml
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## 9. Setup Instructions

### Prerequisites

- Python 3.11
- Docker Desktop
- Docker Compose
- Git

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd DHAP-34
```

### Step 2: Configure Environment Variables

Create a `.env` file in the project root and configure the required Airflow and PostgreSQL environment variables.

Do not commit the `.env` file or expose database credentials.

### Step 3: Start Docker Services

```bash
docker compose up -d
```

### Step 4: Verify Services

```bash
docker compose ps
```

### Step 5: Open Apache Airflow

Access the Airflow web interface:

```text
http://localhost:8080
```

Locate the `customer_care_etl` DAG and trigger a run.

### Step 6: Verify PostgreSQL Records

Connect to the destination PostgreSQL container:

```bash
docker compose exec target_postgres sh
```

Then execute:

```bash
psql -U <POSTGRES_USER> -d <POSTGRES_DB>
```

Verify the records:

```sql
SELECT COUNT(*) FROM customer_care_emails;
```

View sample records:

```sql
SELECT * FROM customer_care_emails LIMIT 10;
```

Replace the placeholders with the values configured in your `.env` file.

## 10. Validation and Testing

The pipeline has been executed and its database output verified.

Verified results:

- Airflow services running through Docker Compose.
- DAG discovered by Airflow.
- DAG tasks executed successfully.
- Extract, transform, and load workflow completed successfully.
- PostgreSQL destination table populated.
- Total records verified: 2,259.
- Duplicate ID check returned no duplicate records.
- Repeated successful DAG executions did not increase the destination record count.

## 11. Security

- Database credentials are maintained in a local `.env` file.
- The `.env` file is excluded from Git.
- Credentials should never be committed to the repository.
- Local backup and temporary files should not be included in the final repository.

## 12. Troubleshooting

### Check Docker Containers

```bash
docker compose ps
```

### Check Airflow DAG Import Errors

```bash
docker compose exec airflow-scheduler airflow dags list-import-errors
```

### View Airflow Logs

```bash
docker compose logs airflow-scheduler
```

### Restart Services

```bash
docker compose restart
```

## 13. Demo

Demo video: [Add demo video link]

## 14. Author

Aneesha Pulikkathodavil