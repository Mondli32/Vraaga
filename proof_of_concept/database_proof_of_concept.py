import os
import urllib.parse

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine

# Load the variables from the .env file into the system environment
load_dotenv()

# 1. Create a database engine
# Format: mysql+pymysql://user:password@host:port/database

# 3. Retrieve the variables securely
username = os.getenv("DB_USER")
password = os.getenv("DB_PASSWORD")
host = os.getenv("DB_HOST")
port = os.getenv("DB_PORT")
database = os.getenv("DB_NAME")

escaped_password = urllib.parse.quote_plus(password)

database_url = f"mysql+pymysql://{username}:{escaped_password}@{host}:{port}/{database}"
print(database_url)
engine = create_engine(database_url)

# 2. Define your query
table_name = 'users'
query = f"SELECT * FROM {table_name}"

# 3. Read the table directly into a DataFrame
df = pd.read_sql(query, con=engine)

# 4. View the data
print(df.head())
