"""Select only the four numeric columns required for the regression."""
from pathlib import Path
import argparse
import pandas as pd

ROOT = Path(__file__).resolve().parent
FEATURES = ["Hours_Studied", "Attendance", "Previous_Scores"]
TARGET = "Exam_Score"


def read_clean(source):
    columns = FEATURES + [TARGET]
    df = pd.read_csv(source, usecols=columns)[columns].apply(pd.to_numeric, errors="raise")
    if df.isna().any().any():
        raise ValueError("The four input columns must be complete.")
    cleaned = df.loc[df[TARGET].between(0, 100)].reset_index(drop=True)
    print(f"Read {len(df):,} rows. Kept {len(cleaned):,} with exam scores between 0 and 100.")
    return cleaned


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path, nargs="?", default=ROOT/"StudentPerformanceFactors.csv")
    data = read_clean(parser.parse_args().csv)
    print(data.describe())
    data.to_csv(ROOT/"cleaned_data.csv", index=False)
