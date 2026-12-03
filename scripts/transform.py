
import pandas as pd


def transform_data(df):

    # Remove duplicate records
    df = df.drop_duplicates()

    # Handle missing values
    df = df.dropna(subset=["student_id", "student_name"])

    df["age"] = df["age"].fillna(df["age"].median())
    df["marks"] = df["marks"].fillna(df["marks"].mean())

    # Create performance category
    def get_performance(marks):
        if marks >= 90:
            return "Excellent"
        elif marks >= 75:
            return "Good"
        elif marks >= 60:
            return "Average"
        else:
            return "Needs Improvement"

    df["performance"] = df["marks"].apply(get_performance)

    print("Data transformed successfully!")

    print(df)

    return df
