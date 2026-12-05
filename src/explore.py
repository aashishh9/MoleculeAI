
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from src.data_loader import download_dataset


BASE_DIR = Path(__file__).resolve().parents[1]
REPORT_DIR = BASE_DIR / "reports" / "figures"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

TARGET = "measured log solubility in mols per litre"


def explore_dataset(df):

    print("\n--- Dataset Information ---")
    df.info()

    print("\n--- Statistical Summary ---")
    print(df.describe())

    print("\n--- Missing Values ---")
    print(df.isnull().sum())

    print("\n--- Duplicate Rows ---")
    print(df.duplicated().sum())

    print("\n--- Target Statistics ---")
    print(df[TARGET].describe())


def plot_distribution(df):

    plt.figure(figsize=(10, 6))

    sns.histplot(df[TARGET], kde=True, bins=30)

    plt.title("Molecular Solubility Distribution")
    plt.xlabel("Measured Log Solubility")
    plt.ylabel("Frequency")

    plt.tight_layout()
    plt.savefig(REPORT_DIR / "solubility_distribution.png")
    plt.show()
    plt.close()


def plot_correlation(df):

    numeric_df = df.select_dtypes(include="number")

    plt.figure(figsize=(12, 8))

    sns.heatmap(
        numeric_df.corr(),
        annot=True,
        cmap="coolwarm",
        fmt=".2f"
    )

    plt.title("Molecular Feature Correlation")
    plt.tight_layout()
    plt.savefig(REPORT_DIR / "correlation_matrix.png")
    plt.show()
    plt.close()


def plot_weight_vs_solubility(df):

    plt.figure(figsize=(10, 6))

    sns.scatterplot(
        data=df,
        x="Molecular Weight",
        y=TARGET
    )

    plt.title("Molecular Weight vs Solubility")
    plt.tight_layout()
    plt.savefig(REPORT_DIR / "weight_vs_solubility.png")
    plt.show()
    plt.close()


if __name__ == "__main__":

    df = download_dataset()

    explore_dataset(df)
    plot_distribution(df)
    plot_correlation(df)
    plot_weight_vs_solubility(df)
