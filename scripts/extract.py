
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

def extract_data():
    input_file = BASE_DIR / "data" / "raw" / "students.csv"
    output_file = BASE_DIR / "data" / "processed" / "extracted_students.csv"

    output_file.parent.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(input_file)
    df.to_csv(output_file, index=False)

    print("Data extracted successfully!")
    print("Total Records:", len(df))

    return df

if __name__ == "__main__":
    extract_data()
