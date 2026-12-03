
import pandas as pd
from pathlib import Path


def extract_data():

    # Get project directory
    BASE_DIR = Path(__file__).resolve().parent.parent

    # CSV source file
    input_file = BASE_DIR / "data" / "raw" / "students.csv"

    # Extract data
    df = pd.read_csv(input_file)

    print("Data extracted successfully!")

    print("\nStudent Data:")
    print(df.head())

    print("\nTotal Records:", len(df))

    return df


if __name__ == "__main__":
    extract_data()
