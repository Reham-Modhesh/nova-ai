import pandas as pd

DATASET_PATH = "ml/mission_launches.csv"

df = pd.read_csv(DATASET_PATH)

print("=" * 70)
print("NOVA AI - LAUNCH DATASET AUDIT")
print("=" * 70)

print("\nDataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns.tolist())

# حذف أعمدة الفهرسة إن وجدت
index_columns = [
    column
    for column in df.columns
    if column.lower().startswith("unnamed")
]

if index_columns:
    df = df.drop(columns=index_columns)

print("\nShape After Removing Index Columns:")
print(df.shape)

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nMissing Values Percentage:")
print((df.isnull().mean() * 100).round(2))

print("\nExact Duplicate Rows:")
print(df.duplicated().sum())

print("\nMission Status Distribution:")
print(df["Mission_Status"].value_counts(dropna=False))

print("\nMission Status Percentage:")
print(
    (
        df["Mission_Status"]
        .value_counts(normalize=True, dropna=False)
        * 100
    ).round(2)
)

print("\nRocket Status Distribution:")
print(df["Rocket_Status"].value_counts(dropna=False))

print("\nNumber of Organisations:")
print(df["Organisation"].nunique())

print("\nTop 20 Organisations:")
print(df["Organisation"].value_counts().head(20))

print("\nNumber of Unique Locations:")
print(df["Location"].nunique())

print("\nTop 20 Locations:")
print(df["Location"].value_counts().head(20))

print("\nNumber of Unique Details:")
print(df["Detail"].nunique())

print("\nTop 20 Details:")
print(df["Detail"].value_counts().head(20))

print("\nPrice Sample:")
print(df["Price"].head(30))

print("\nPrice Data Type:")
print(df["Price"].dtype)

print("\nDate Sample:")
print(df["Date"].head(20))

print("\nDate Data Type:")
print(df["Date"].dtype)

print("\nCross Table: Rocket Status vs Mission Status")
print(
    pd.crosstab(
        df["Rocket_Status"],
        df["Mission_Status"],
        margins=True,
    )
)

print("\nDataset Sample:")
print(df.head(10).to_string())

print("\n" + "=" * 70)
print("AUDIT COMPLETED")
print("=" * 70)