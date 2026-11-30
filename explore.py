# Self-assessment
# 1. A boolean filter tests each row and keeps the rows where the condition
#    is true. For example, testing region == "South" keeps every South sale.
# 2. df["revenue"] returns a Series. Its mean is one number.
#    df[["revenue"]] returns a one-column DataFrame. Its mean is a Series
#    labeled by column name. Double brackets help when code expects a table.
# 3. I would choose pandas because I can rerun the same analysis on next
#    month's sales without repeating each filter and calculation by hand.

from pathlib import Path

import pandas as pd

data = Path(__file__).resolve().parent / "data"

# Exercise 1
df = pd.read_csv(data / "retail_sales.csv")
print(df.head(), df.shape, df.columns.tolist(), df.dtypes, sep="\n")

# Exercise 2
south = df[df["region"] == "South"]
print(len(south), south.head(), sep="\n")

# Exercise 3
print(df.sort_values("revenue", ascending=False).head(5))

# Exercise 4
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]
print(len(big_south), big_south.head(), sep="\n")

# Exercise 5
df["per_unit"] = df["revenue"] / df["quantity"]
print(df.head(), df["per_unit"].mean(), sep="\n")

# Exercise 6
print(df["region"].unique(), df["region"].value_counts(), sep="\n")

# Exercise 7
selected = df[["region", "product", "revenue"]]
print(selected.shape)

# Exercise 8
output = data / "explored.csv"
df.to_csv(output, index=False)
with output.open(encoding="utf-8") as csv_file:
    print(csv_file.readline().strip())
