import pandas as pd

# 1. Loading Data
# 'sep=\t' use kiya hai kyunke data Tabs ke sath save hai
df = pd.read_csv("electronics_sales.csv", sep='\t')


print("--- Full Dataset ---")
print(df)
print("\n--- Top 8 Rows ---")
print(df.head(8))
print("\n--- Last 2 Rows ---")
print(df.tail(2))
print(f"\nDataset Shape (Rows, Cols): {df.shape}")
print("\n--- Technical Info ---")
df.info()  

print("\n--- Statistical Summary ---")
print(df.describe())
print(f"\nObject Type: {type(df)}")


print("\n--- Specific Column Selection (Product & Price) ---")
print(df[["Product", "Price"]])

print("\n--- Slicing with iloc (Index 5 to 9) ---")
print(df.iloc[5:10, :])

print("\n--- Selection with loc (First 6 Customers) ---")
print(df.loc[:5, "Customer"])

print("\n--- Last Column Value of First Row ---")
print(df.iloc[0:1, -1])

print("\n--- First 3 Columns ---")
print(df.iloc[:, :3])

print("\n--- City at Row Index 5 ---")
print(df.loc[5, "City"])

print("\n--- Last 3 Columns ---")
print(df.iloc[:, -3:])

print("\n--- iloc vs loc Slicing Comparison ---")
print("iloc[0:3]:\n", df.iloc[0:3])
print("loc[0:3]:\n", df.loc[0:3])


print("\n--- Products Price > 120,000 ---")
print(df[df["Price"] > 120000])

print("\n--- Category: Laptop ---")
print(df[df["Category"] == "Laptop"])

print("\n--- Quantity > 2 ---")
print(df[df["Qty"] > 2])


df["Total_Bill"] = df["Price"] * df["Qty"]
df["Status"] = "Paid"
print("\n--- Data with New Columns (Total_Bill & Status) ---")
print(df)

print("\n--- Sorted by Total_Bill (Descending) ---")
print(df.sort_values("Total_Bill", ascending=False))


print("\n--- Karachi Customers with Cash Payment ---")
filter_data = df[(df["City"] == "Karachi") & (df["Payment_Mode"] == "Cash")]
print(filter_data)

print(f"\nUnique Categories Count: {df['Category'].nunique()}")
print(f"Unique Categories Names: {df['Category'].unique()}")


print("\n--- Total Bill by City ---")

sum1 = df.groupby("City")["Total_Bill"].sum()
print(sum1)

print("\n--- Average Price by Category ---")
print(df.groupby("Category")["Price"].mean())

print(f"\nMaximum Price in Store: {df['Price'].max()}")
print(f"Minimum Price in Store: {df['Price'].min()}")

print("\n--- City & Category Wise Total Sales ---")
print(df.groupby(["City", "Category"])["Total_Bill"].sum())

print(f"\nGrand Total Revenue: {df['Total_Bill'].sum()}")

print("\n--- Missing Values Check ---")
print(df.isnull().sum())

print("\n--- Payment Mode Distribution ---")
print(df["Payment_Mode"].value_counts())






