import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
IMAGE_DIR = BASE_DIR / "frontend" / "images"
IMAGE_DIR.mkdir(parents=True, exist_ok=True)

def load_data():
    df = pd.read_csv(BASE_DIR / "dataset" / "cleaned_dataset.csv")
    return df

def basic_analysis(df):
    print("Dataset Shape:", df.shape)
    print("\nStatistical Summary:")
    print(df.describe())
    print("\nAverage Selling Price:")
    print(df["Selling_Price"].mean())
    print("\nHighest Selling Price:")
    print(df["Selling_Price"].max())
    print("\nLowest Selling Price:")
    print(df["Selling_Price"].min())

def price_distribution(df):
    plt.figure(figsize=(8, 5))
    sns.histplot(df["Selling_Price"], kde=True)
    plt.title("Car Selling Price Distribution")
    plt.xlabel("Selling Price (Lakhs)")
    plt.ylabel("Number of Cars")
    plt.savefig(IMAGE_DIR / "price_distribution.png")
    plt.close()

def fuel_analysis(df):
    plt.figure(figsize=(8, 5))
    sns.boxplot(data=df, x="Fuel_Type", y="Selling_Price")
    plt.title("Fuel Type vs Selling Price")
    plt.savefig(IMAGE_DIR / "fuel_analysis.png")
    plt.close()

def year_analysis(df):
    plt.figure(figsize=(8, 5))
    sns.scatterplot(data=df, x="Year", y="Selling_Price")
    plt.title("Car Year vs Selling Price")
    plt.savefig(IMAGE_DIR / "year_analysis.png")
    plt.close()

def kms_analysis(df):
    plt.figure(figsize=(8, 5))
    sns.scatterplot(data=df, x="Kms_Driven", y="Selling_Price")
    plt.title("Kilometres Driven vs Selling Price")
    plt.savefig(IMAGE_DIR / "kms_analysis.png")
    plt.close()

def correlation_analysis(df):
    numeric_df = df.select_dtypes(include="number")
    correlation = numeric_df.corr()

    print("\nCorrelation:")
    print(correlation)

    plt.figure(figsize=(9, 6))
    sns.heatmap(correlation, annot=True, cmap="coolwarm")
    plt.title("Feature Correlation")
    plt.savefig(IMAGE_DIR / "correlation_analysis.png")
    plt.close()

if __name__ == "__main__":
    df = load_data()
    basic_analysis(df)
    price_distribution(df)
    fuel_analysis(df)
    year_analysis(df)
    kms_analysis(df)
    correlation_analysis(df)
    print("\nAll graphs saved successfully!")


