# Customer Care Emails ETL Pipeline

## Project Overview

This project implements an ETL pipeline that extracts customer care email records from a local CSV file, transforms the data using Apache Airflow, and loads the processed records into PostgreSQL.

The pipeline is built using Docker Compose and Apache Airflow.

## Architecture

**Data flow:**

Hugging Face Dataset → Local CSV → Airflow Extract → Transform → PostgreSQL Load

## Technologies Used

- Python 3.11
- Apache Airflow 2.10.5
- PostgreSQL 16
- Docker and Docker Compose
- Python CSV module
- psycopg2
- Hugging Face Datasets

## Dataset

Source: [Customer Care Emails Dataset](https://huggingface.co/datasets/rtweera/customer_care_emails)

- Total records: 2,259
- Number of columns: 13
- CSV file: `data/customer_care_emails.csv`

## ETL Workflow

The Airflow DAG is named `customer_care_etl`.

It contains three tasks:

1. **Extract:** Reads customer email records from the local CSV file.
2. **Transform:** Cleans whitespace, handles empty values, and converts customer satisfaction values to numeric format.
3. **Load:** Creates the PostgreSQL table and inserts the processed records.

## PostgreSQL Table

Target database: `customer_support`

Target table: `customer_emails`

The table contains 13 dataset columns and an additional auto-generated primary key named `id`.

## Project Structure

```text
DHAP-34/
├── dags/
│   └── customer_care_etl.py
├── data/
│   └── customer_care_emails.csv
├── scripts/
│   └── download_dataset.py
├── Dockerfile
├── docker-compose.yaml
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup Instructions

1. Install Docker Desktop and start Docker Engine.
2. Clone this repository.
3. Create a `.env` file in the project root with the required environment variables.
4. Start the services:

```bash
docker compose up -d
```

5. Open Airflow at:

```text
http://localhost:8080
```

6. Trigger the `customer_care_etl` DAG.
7. Verify the loaded records in PostgreSQL.

## Validation

The pipeline was executed successfully.

- Airflow DAG status: Success
- Extract task: Success
- Transform task: Success
- Load task: Success
- PostgreSQL records verified: 2,259

## Security

Database credentials are stored in a local `.env` file and excluded from Git using `.gitignore`. Do not commit real credentials.

## Demo

Demo video link: 

## Author

Aneesha Pulikkathodavil