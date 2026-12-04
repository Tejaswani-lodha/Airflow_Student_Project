
import os
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, URL

BASE_DIR = Path(__file__).resolve().parent.parent

def load_data():

    input_file = BASE_DIR / "data" / "processed" / "transformed_students.csv"

    password = os.environ.get("POSTGRES_PASSWORD")

    if not password:
        raise ValueError("POSTGRES_PASSWORD environment variable is missing")

    df = pd.read_csv(input_file)

    connection_url = URL.create(
        drivername="postgresql+psycopg2",
        username="student_user",
        password=password,
        host="localhost",
        port=5432,
        database="student_db"
    )

    engine = create_engine(connection_url)

    try:
        df.to_sql(
            "students",
            engine,
            if_exists="replace",
            index=False
        )
        print("Data loaded successfully!")
    finally:
        engine.dispose()

if __name__ == "__main__":
    load_data()
