# Student ETL Pipeline using Python, Apache Airflow & PostgreSQL

## About the Project

I created this project to understand how an ETL pipeline works in a real-world data workflow.

In this project, I worked with student data stored in a CSV file. I used Python and Pandas to read and clean the data, Apache Airflow to manage the workflow, and PostgreSQL to store the final processed data.

The main goal was to build a simple ETL pipeline where all three steps — Extract, Transform, and Load — run in the correct order.

## Tools & Technologies

- Python
- Pandas
- Apache Airflow 3.4.0
- PostgreSQL 16
- SQLAlchemy
- Psycopg2
- Git & GitHub
- Ubuntu (WSL)

## How My Project Works

I divided the project into three main steps:

**1. Extract Data**

I created a Python script to read student records from the raw CSV file.

**2. Transform Data**

I used Pandas to clean and process the data before loading it into the database.

**3. Load Data**

After transformation, I loaded the processed data into a PostgreSQL table named `students`.

I connected all three scripts using an Apache Airflow DAG so that the tasks execute one after another.

## Project Structure

```text
Airflow_Student_Project/
│
├── dags/
│   └── student_etl_dag.py
│
├── data/
│   └── raw/
│       └── students.csv
│
├── scripts/
│   ├── extract.py
│   ├── transform.py
│   └── load.py
│
├── .gitignore
└── README.md
```

## Airflow Workflow

**DAG ID:** `student_etl_pipeline`

The DAG contains three tasks:

- `extract_data`
- `transform_data`
- `load_data`

Execution flow:

`Extract → Transform → Load`

I used Apache Airflow to trigger and monitor these tasks. All three tasks executed successfully.

## Database Details

- Database Name: `student_db`
- Table Name: `students`
- Database: PostgreSQL

After running the pipeline, I verified the database and confirmed that **10 student records** were successfully loaded.

## What I Learned

While building this project, I got practical experience with:

- Working with CSV files using Pandas.
- Cleaning and transforming data using Python.
- Creating and managing DAGs in Apache Airflow.
- Connecting Python scripts with PostgreSQL.
- Using SQLAlchemy and Psycopg2 for database operations.
- Running Airflow on Ubuntu using WSL.
- Managing project files and pushing code to GitHub using Git.

## Final Outcome

This was a hands-on project that helped me understand how different tools work together in an ETL process.

I also learned how to troubleshoot errors during installation, database connectivity, and task execution.

## GitHub Repository

[View My Project](https://github.com/Tejaswani-lodha/Airflow_Student_Project)

**Created by: Tejaswani**
