
import pandas as pd
import getpass
from sqlalchemy import create_engine, URL

def load_data(df):

    password = getpass.getpass("Enter PostgreSQL password: ")

    connection_url = URL.create(
        drivername="postgresql+psycopg2",
        username="postgres",
        password=password,
        host="localhost",
        port=5432,
        database="student_db"
    )

    engine = create_engine(connection_url)

    df.to_sql(
        "students",
        engine,
        if_exists="replace",
        index=False
    )

    print("Data loaded successfully!")

    engine.dispose()


if __name__ == "__main__":

    from scripts.extract import extract_data
    from scripts.transform import transform_data

    df = extract_data()
    df = transform_data(df)

    load_data(df)

