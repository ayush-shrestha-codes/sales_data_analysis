import pandas as pd
import numpy as np
# Load only the 'sales_data' sheet
file_path=r"C:\Users\piyus\Downloads\project.xlsx"
sales = pd.read_excel(file_path, sheet_name="sales data")
product = pd.read_excel(file_path, sheet_name="productinfo")
customer = pd.read_excel(file_path, sheet_name="customer data")

#checking if the data loaded properly 
print(sales.head())
print(product.head())
print(customer.head())

print(sales.info())
print(product.info())
print(customer.info())

for df in [sales, product, customer]:
    df.drop_duplicates(inplace=True)

sales['Date'] = pd.to_datetime(sales['Date'])
product['Cost'] = product['Cost'].astype(float)
sales['Price per unit'] = sales['Price per unit'].astype(float)
sales['Quantity'] = sales['Quantity'].astype(int)
customer['Age'] = customer['Age'].astype(int)

# Fill missing numerical values with 0
sales['Quantity'] = sales['Quantity'].fillna(0)
sales['Price per unit'] = sales['Price per unit'].fillna(0)
product['Cost'] = product['Cost'].fillna(0)

# For categorical, fill with 'Unknown'
customer['Gender'] = customer['Gender'].fillna('Unknown')
customer['Region'] = customer['Region'].fillna('Unknown')

sales['Revenue'] = sales['Quantity'] * sales['Price per unit']
sales = sales.merge(product[['Product_ID', 'Cost']], on='Product_ID', how='left')
sales['Profit'] = (sales['Price per unit'] - sales['Cost']) * sales['Quantity']
sales['Month'] = sales['Date'].dt.to_period('M')

df = sales.merge(product, on='Product_ID', how='left') \
          .merge(customer, on='Customer_ID', how='left')

print(df.head())

store_revenue = df.groupby('Store_ID')['Revenue'].sum()
store_profit = df.groupby('Store_ID')['Profit'].sum()


product_revenue = df.groupby('Product_Name')['Revenue'].sum()
category_profit = df.groupby('Category')['Profit'].sum()

age_group = pd.cut(df['Age'], bins=[0,18,30,45,60,100], labels=['Teen','Young','Adult','Mid-Age','Senior'])
revenue_by_age = df.groupby(age_group)['Revenue'].sum()

gender_revenue = df.groupby('Gender')['Revenue'].sum()
