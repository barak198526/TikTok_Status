import pandas as pd

df = pd.read_csv("tiktok_claims.csv")

Columns_name_full = df.columns.tolist()

def count(column):
    label_counts = df[column].value_counts(dropna=False)
    return label_counts

for column in df.columns:
    print(column)
    print(count(column))
