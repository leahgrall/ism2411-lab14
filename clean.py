#reflection Questions
#The most ambiguous decision is filling missing values. I would want
#to know why the information is missing before deciding whether to
#fill it or drop it. The average might not always represent the data
#accurately

#I included comments explaining why I dropped rows with missing
#order IDs and dates, filled missing numeric values, removed duplicates,
#and kept negative revenue because it represents customer returns.

#The most surprising thing I noticed was the quantity of 9,999.
#This was much higher than the other quantities and made the average
#look unrealistic. Removing it made the data more accurate.

import pandas as pd 

#exercise 1

df = pd.read_csv("data/messy_sales.csv")

df.info()
print(df.isnull().sum())

# order_id has 31 missing values.
# order_date has 25 missing values.
# customer_id has 362 missing values.


# Exercise 2

df.columns = df.columns.str.lower().str.replace(" ", "_")

print(df.columns.tolist())

# Exercise 3

print(df.shape)

df = df.dropna(subset=["order_id", "order_date"])

print(df.shape)

df["quantity_sold"] = df["quantity_sold"].fillna(
    df["quantity_sold"].mean()
)

# Drop rows missing order_id or order_date because they are
# important identifiers for each transaction.

# Fill missing quantities with the mean to keep useful records
# instead of dropping the entire row.

# Exercise 4

dates_before = pd.to_datetime(df["order_date"], errors="coerce")

print(dates_before.isna().sum())

df["order_date"] = pd.to_datetime(
    df["order_date"], errors="coerce", format="mixed"
)

df["unit_price"] = (
    df["unit_price"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)

df["quantity_sold"] = df["quantity_sold"].astype(int)

df["revenue"] = (
    df["unit_price"] * df["quantity_sold"]
).round(2)

print(df.dtypes)

# Exercise 5

print(df.duplicated().sum())

df = df.drop_duplicates()

print(df.shape)

# Exercise 6

print(df.describe())

df = df[df["quantity_sold"] != 9999].copy()

print(df.shape)

# The maximum quantity of 9,999 is suspicious because it is
# much higher than the other order quantities.
# The mean is higher than the median because of this unusually
# large quantity.
# Negative revenue represents customer returns, so it should
# not be removed.
# Remove 9,999 because it is a placeholder, not a real order.

# Exercise 7

df.to_csv("data/clean_sales.csv", index=False)

reloaded = pd.read_csv("data/clean_sales.csv")

reloaded.info()

reloaded = pd.read_csv(
    "data/clean_sales.csv",
    parse_dates=["order_date"]
)

reloaded.info()

print(reloaded.isnull().sum())