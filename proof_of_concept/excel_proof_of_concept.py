import pandas as pd

# 1. Read the first sheet of an Excel file
# df = pd.read_excel('your_file.xlsx')

# 2. View the first few rows of data
# print(df.head())

# 3. Read a specific sheet by name or index
df_sheet2 = pd.read_excel('../data_sources/my_excel.xlsx', sheet_name='User Data')  # or sheet_name=1

print(df_sheet2.head())
