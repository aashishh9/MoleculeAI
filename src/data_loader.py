
from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = BASE_DIR / "data" / "raw" / "esol.csv"

DATA_URL = (
    "https://raw.githubusercontent.com/"
    "deepchem/deepchem/master/datasets/"
    "delaney-processed.csv"
)


def download_dataset():

    if DATA_PATH.exists():
        print("Loading existing dataset...")
        return pd.read_csv(DATA_PATH)

    print("Downloading ESOL dataset...")

    df = pd.read_csv(DATA_URL)

    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(DATA_PATH, index=False)

    print("Dataset downloaded successfully!")

    return df


if __name__ == "__main__":

    df = download_dataset()

    print("\nDataset shape:")
    print(df.shape)

    print("\nDataset columns:")
    print(df.columns.tolist())

    print("\nFirst five records:")
    print(df.head())

    print("\nMissing values:")
    print(df.isnull().sum())
