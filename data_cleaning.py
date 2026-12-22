import pandas as pd #read clean n analye data
import numpy as np #numerical calculation
import matplotlib.pyplot as plt #create charts
import seaborn as sns #create statistical charts

print("SHOPINSIGHT")
print("Python libraries imported successfully")

#load amezon sales dataset

df = pd.read_csv("Python/Amazon_Sale_Report_Raw.csv")
#display first 5 rows
print(df.head(10))

# Check dataset information

print("Dataset Shape:") #To check the total number of rows and columns.
print(df.shape)

print("Dataset Information:")
df.info()

print("Column Names:")
print(df.columns)

print("Total Rows and Columns:")
print(df.shape)

print("Total Records:")
print(len(df))

#check missing value
print("Missing values in Each Column:")
print(df.isnull().sum())

#check missing value percentage
print("Missing value percentage:")
print((df.isnull().sum() / len(df))*100)

#check duplicates records
print("Total Duplicates Rows:")
print(df.duplicated().sum())

#check data types
print("Data types of each column:")
print(df.dtypes)

#check sample date values
print("Sample Date Values")
print(df['Date'].head(10))

#check different date format
print(df['Date'].tail(20).to_list())#tail shows the last 20 dates
print(df['Date'].str.len().value_counts())
print(df.loc[df['Date'].str.len()==10,'Date'].head(10))

# Convert Date column into datetime
df['Date'] = pd.to_datetime(df['Date'], format='mixed')
print("Date column converted successfully!")
print(df['Date'].dtype)

#check updated data types
print("Updated Data Types:")
print(df.dtypes)

print(df['ship-postal-code'].head(10))
print(df['ship-postal-code'].isnull().sum())

#convert postal code into string
df['ship-postal-code']=df['ship-postal-code'].astype('Int64').astype('string') #astype is a pandas function change data typeof column
print("postal code converted successfully")
print(df['ship-postal-code'].dtype)
print(df['ship-postal-code'].head(10))

#check unnamed column
print(df.columns.tolist())

#inspect unnamed column
print(df['Unnamed: 22'].head(10))
print(df['Unnamed: 22'].isnull().sum())

print(df['Unnamed: 22'].notnull().sum())

print(df.loc[df['Unnamed: 22'].notnull(), 'Unnamed: 22'].head(10))

# Check unique values

print(df['Unnamed: 22'].value_counts(dropna=False))
print(df['Unnamed: 22'].unique())

# Inspect rows containing False
print(df.loc[df['Unnamed: 22'] == False].head(5))
print(df.loc[df['Unnamed: 22'] == False].iloc[:, -5:])

print(df.dtypes)

#statistical summary
print(df.describe())

# Statistical summary of Quantity
print("Quantity Statistical Summary:")
print(df['Qty'].describe())

# Check records where Quantity is 0
print("Records with Quantity 0:")
print(df[df['Qty'] == 0].head(10))

# Count records where Quantity is 0
print("Total Quantity 0 Records:")
print((df['Qty'] == 0).sum())

print(df.loc[df['Qty'] == 0, 'Status'].value_counts())

print(pd.crosstab(df['Status'], df['Qty']))#crosstab for comparison

# Check order status distribution
print("Order Status Count:")
print(df['Status'].value_counts())

# Check product categories
print("Product Category Count:")
print(df['Category'].value_counts())

# Check unique shipping cities
print("Total Unique Cities:")
print(df['ship-city'].nunique())

# Check unique shipping states
print("Total Unique States:")
print(df['ship-state'].nunique())

# Check fulfilment methods
print("Fulfilment Count:")
print(df['Fulfilment'].value_counts())

# Check exact sales-related column names
for col in df.columns:
    if 'sales' in col.lower():
        print(repr(col))#repr display column name

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

print("Column names cleaned successfully!")
print(df.columns.tolist())  

# Check sales channels
print("Sales Channel Count:")
print(df['Sales Channel'].value_counts())


# Recheck missing values
print("Missing Values:")
print(df.isnull().sum())

# Check missing Amount records
print("Missing Amount Records:")
print(df[df['Amount'].isnull()].head(10))

# Check order status of missing Amount records
print("Status of Missing Amount Records:")
print(df.loc[df['Amount'].isnull(), 'Status'].value_counts())


# Check missing Currency records
print("Missing Currency Records:")
print(df[df['currency'].isnull()].head(10))

# Check Currency and Amount missing together
print("Currency and Amount Missing Together:")
print((df['currency'].isnull() & df['Amount'].isnull()).sum())

# Check missing Courier Status records
print("Missing Courier Status Records:")
print(df.loc[df['Courier Status'].isnull(), 'Status'].value_counts())

# Check missing fulfilled-by records
print("Missing Fulfilled-by Records:")
print(df.loc[df['fulfilled-by'].isnull(), 'Fulfilment'].value_counts())

# Check shipping location missing values together
print("All Shipping Location Values Missing Together:")
print((
    df['ship-city'].isnull() &
    df['ship-state'].isnull() &
    df['ship-postal-code'].isnull() &
    df['ship-country'].isnull()
).sum())

# Check missing promotion IDs
print("Missing Promotion IDs:")
print(df.loc[df['promotion-ids'].isnull(), 'Status'].value_counts())

# Check Unnamed column values
print("Unnamed Column Value Counts:")
print(df['Unnamed: 22'].value_counts(dropna=False))

# Check whether Unnamed column is False in all non-missing rows
print("Non-missing values:")
print(df['Unnamed: 22'].notnull().sum())

# Final missing values summary
print("Final Missing Values Summary:")
print(df.isnull().sum())

# Handle missing shipping location values
location_columns = [
    'ship-city',
    'ship-state',
    'ship-postal-code',
    'ship-country'
]

for col in location_columns:
    df[col] = df[col].fillna("Not Provided")

print("Shipping location missing values handled successfully!")

print(df[location_columns].isnull().sum())


# Check missing Amount and Currency
print("Amount missing:", df['Amount'].isnull().sum())
print("Currency missing:", df['currency'].isnull().sum())

# Check missing Courier Status
print("Missing Courier Status:")
print(df['Courier Status'].isnull().sum())

# Check missing fulfilled-by values
print("Missing fulfilled-by values:")
print(df['fulfilled-by'].isnull().sum())

# Check missing Promotion IDs
print("Missing Promotion IDs:")
print(df['promotion-ids'].isnull().sum())

# Check all remaining missing values
print(df.isnull().sum())

# Final missing values report
print("Remaining Missing Values:")
print(df.isnull().sum()[df.isnull().sum() > 0])

# Check duplicate records
print("Total Duplicate Records:")
print(df.duplicated().sum())

# Check repeated Order IDs
print("Duplicate Order IDs:")
print(df['Order ID'].duplicated().sum())

# Check Quantity values
print("Quantity Value Counts:")
print(df['Qty'].value_counts().sort_index())

# Check Amount statistical details
print("Amount Statistical Summary:")
print(df['Amount'].describe())

# Check zero Amount records
print("Zero Amount Records:")
print((df['Amount'] == 0).sum())

# Check negative Amount records
print("Negative Amount Records:")
print((df['Amount'] < 0).sum())

# Check zero Amount records by order status
print("Zero Amount by Order Status:")
print(df.loc[df['Amount'] == 0, 'Status'].value_counts())

# Check negative Amount records by order status
print("Negative Amount by Order Status:")
print(df.loc[df['Amount'] < 0, 'Status'].value_counts())

# Display negative Amount records
print("Negative Amount Records:")
print(df.loc[df['Amount'] < 0].head(10))

# Check Amount data type
print("Amount Data Type:")
print(df['Amount'].dtype)

# Check Currency values
print("Currency Count:")
print(df['currency'].value_counts(dropna=False))

# Check records with Currency but missing Amount
print("Currency available but Amount missing:")
print((df['currency'].notnull() & df['Amount'].isnull()).sum())

# Check records with Amount but missing Currency
print("Amount available but Currency missing:")
print((df['Amount'].notnull() & df['currency'].isnull()).sum())

# Check B2B order distribution
print("B2B Order Count:")
print(df['B2B'].value_counts(dropna=False))

# Check product size distribution
print("Product Size Count:")
print(df['Size'].value_counts(dropna=False))

# Check SKU distribution
print("SKU Count:")
print(df['SKU'].value_counts().head(10))


# 1. Check SKU missing values
print("Missing SKU Values:")
print(df['SKU'].isnull().sum())


# 2. Check Category missing values
print("Missing Category Values:")
print(df['Category'].isnull().sum())


# 3. Check Order ID missing values
print("Missing Order ID Values:")
print(df['Order ID'].isnull().sum())


# 4. Check Date missing values
print("Missing Date Values:")
print(df['Date'].isnull().sum())


# 5. Check invalid Quantity values
print("Negative Quantity Records:")
print((df['Qty'] < 0).sum())


# 6. Check postal code missing values
print("Missing Postal Code Values:")
print(df['ship-postal-code'].isnull().sum())


# 7. Check B2B data types and values
print("B2B Data Type:")
print(df['B2B'].dtype)

print("B2B Values:")
print(df['B2B'].value_counts(dropna=False))


# 8. Check Courier Status values
print("Courier Status Distribution:")
print(df['Courier Status'].value_counts(dropna=False))


# 9. Check Fulfilment values
print("Fulfilment Distribution:")
print(df['Fulfilment'].value_counts(dropna=False))


# 10. Final duplicate check
print("Final Duplicate Rows:")
print(df.duplicated().sum())

# Final data quality check

print("Dataset Shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nData Types:")
print(df.dtypes)

print("\nQuantity Summary:")
print(df['Qty'].describe())

print("\nAmount Summary:")
print(df['Amount'].describe())

# Final missing value report
missing_report = pd.DataFrame({
    'Missing Values': df.isnull().sum(),
    'Missing Percentage': (df.isnull().sum() / len(df)) * 100
})

print("Final Missing Values Report:")
print(missing_report[missing_report['Missing Values'] > 0])


# ==========================================
# SHOPINSIGHT - FINAL DATA CLEANING
# ==========================================

# 1. Clean text columns
text_columns = [
    'Status',
    'Fulfilment',
    'Category',
    'Size',
    'ship-city',
    'ship-state',
    'ship-postal-code',
    'ship-country'
]
for col in text_columns:
    df[col] = df[col].str.strip()

print("Text columns cleaned successfully!")

# 2. Check duplicate records
print("Final Duplicate Records:")
print(df.duplicated().sum())

# 3. Check Quantity
print("Quantity Summary:")
print(df['Qty'].describe())

print("Negative Quantity Records:")
print((df['Qty'] < 0).sum())

# 4. Check Amount
print("Amount Summary:")
print(df['Amount'].describe())

print("Negative Amount Records:")
print((df['Amount'] < 0).sum())

# 5. Check remaining missing values
print("Remaining Missing Values:")
print(df.isnull().sum())

# 6. Final dataset information
print("Final Dataset Shape:")
print(df.shape)

print("Final Data Types:")
print(df.dtypes)

# 7. Export cleaned dataset
df.to_csv(
    "Python/Amazon_Sale_Report_Cleaned.csv",
    index=False
)

print("Cleaned dataset exported successfully!")


# ==========================================
# PYTHON DATA VISUALIZATION
# ==========================================

# 1. Sales by Category
category_sales = df.groupby('Category')['Amount'].sum().sort_values(ascending=False)

category_sales.plot(kind='bar', figsize=(10, 5))

plt.title("Sales by Product Category")
plt.xlabel("Category")
plt.ylabel("Sales Amount")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# 2. Order Status Distribution
status_count = df['Status'].value_counts()

status_count.plot(kind='bar', figsize=(12, 5))

plt.title("Order Status Distribution")
plt.xlabel("Order Status")
plt.ylabel("Number of Records")
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()


# 3. Fulfilment Distribution
fulfilment_count = df['Fulfilment'].value_counts()

fulfilment_count.plot(kind='bar', figsize=(7, 5))

plt.title("Fulfilment Distribution")
plt.xlabel("Fulfilment")
plt.ylabel("Number of Records")
plt.tight_layout()
plt.show()


# 4. Monthly Sales Graph

monthly_sales = df.groupby(
    df['Date'].dt.to_period('M')
)['Amount'].sum()

monthly_sales.plot(kind='line', marker='o', figsize=(10, 5))

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales Amount")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 5. Top 10 Cities by Sales
city_sales = df.groupby('ship-city')['Amount'].sum().sort_values(ascending=False).head(10)

city_sales.plot(kind='bar', figsize=(10, 5))

plt.title("Top 10 Cities by Sales")
plt.xlabel("City")
plt.ylabel("Sales Amount")
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()


