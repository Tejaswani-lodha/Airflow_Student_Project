
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

def transform_data():

    input_file = BASE_DIR / "data" / "processed" / "extracted_students.csv"
    output_file = BASE_DIR / "data" / "processed" / "transformed_students.csv"

    df = pd.read_csv(input_file)

    df = df.drop_duplicates()
    df = df.dropna(subset=["student_id", "student_name"])

    df["age"] = df["age"].fillna(df["age"].median())
    df["marks"] = df["marks"].fillna(df["marks"].mean())

    def get_performance(marks):
        if marks >= 90:
            return "Excellent"
        elif marks >= 75:
            return "Good"
        elif marks >= 60:
            return "Average"
        return "Needs Improvement"

    df["performance"] = df["marks"].apply(get_performance)

    output_file.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_file, index=False)

    print("Data transformed successfully!")
    print(df)

    return df

if __name__ == "__main__":
    transform_data()
