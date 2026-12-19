# Name: Vaibhav Sharma
# Roll Number (ERP): RU-25-11568
# Unit: 5
# Question Number: 5.1

from pathlib import Path
import numpy as np
import pandas as pd

FOLDER = Path(__file__).resolve().parent


def create_sales_data():
    columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
    rows = [
        (101, "2026-11-01", "North", "Electronics", "Mouse", 5, 500),
        (102, "2026-11-02", "South", "Stationery", "Notebook", 12, 80),
        (103, "2026-11-03", "East", "Electronics", "Keyboard", 3, 1200),
        (104, "2026-11-04", "West", "Books", "Python Book", 4, 700),
        (105, "2026-11-05", "North", "Stationery", "Pen", np.nan, 20),
        (106, "2026-11-06", "South", "Electronics", "USB Drive", 6, 450),
        (107, "2026-11-07", np.nan, "Books", "Math Book", 2, 550),
        (108, "2026-11-08", "West", "Stationery", "Notebook", 10, np.nan),
        (109, "2026-11-09", "South", "Electronics", "Mouse", 7, 500),
        (110, "2026-11-10", "East", "Books", "Python Book", 5, 700),
        (111, "2026-11-11", "North", np.nan, "Pen", 25, 20),
        (112, "2026-11-12", "South", "Stationery", "Marker", 8, 45),
        (113, "2026-11-13", "West", "Electronics", "Keyboard", 4, 1200),
        (114, "2026-11-14", "East", "Books", "Math Book", 6, 550),
        (115, "2026-11-15", "North", "Electronics", "USB Drive", 9, 450),
        (116, "2026-11-16", "South", "Books", "Python Book", 3, 700),
    ]
    df = pd.DataFrame(rows, columns=columns)
    return pd.concat([df, df.iloc[[1, 4]]], ignore_index=True)


def main():
    raw = create_sales_data()
    raw.to_csv(FOLDER / "sales_raw.csv", index=False)
    print("Original shape:", raw.shape)
    print("Missing values before cleaning:\n", raw.isna().sum())
    print("Duplicate rows:", raw.duplicated().sum())

    clean = raw.drop_duplicates().copy().reset_index(drop=True)
    for column in ["Units_Sold", "Unit_Price"]:
        clean[column] = clean[column].fillna(clean[column].median())
    for column in ["Region", "Category", "Product"]:
        clean[column] = clean[column].fillna(clean[column].mode().iloc[0])
    clean["Date"] = pd.to_datetime(clean["Date"])

    # Series multiplication aligns each order's quantity with its price by index.
    clean["Total_Sales"] = clean["Units_Sold"] * clean["Unit_Price"]
    print("\nCleaned shape:", clean.shape)
    print("Remaining missing values:", clean.isna().sum().sum())
    print("\nloc: Sales above 2000\n",
          clean.loc[clean["Total_Sales"] > 2000, ["Product", "Region", "Total_Sales"]])
    print("\niloc: First five records\n", clean.iloc[:5, :])

    summary = clean.groupby(["Region", "Category"])["Total_Sales"].agg(
        ["sum", "mean", "count"])
    summary.columns = ["Total_Revenue", "Average_Revenue", "Order_Count"]
    print("\nSales grouped by region and category:\n", summary)
    print("\nDescriptive statistics:\n", clean.describe())
    clean.to_csv(FOLDER / "sales_cleaned.csv", index=False)
    summary.to_csv(FOLDER / "sales_summary.csv")
    (FOLDER / "sales_statistics.txt").write_text(clean.describe().to_string() + "\n",
                                               encoding="utf-8")


if __name__ == "__main__":
    main()
