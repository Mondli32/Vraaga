import os
import urllib.parse

import pandas as pd
from sqlalchemy import create_engine

from data_source_readers.base_reader import BaseReader


class MySqlReader(BaseReader):
    def __init__(self, table_name: str):
        self.__table_name = table_name

    def read_data(self) -> pd.DataFrame:
        engine = self.__get_engine()

        # Define your query
        query = f"SELECT * FROM {self.__table_name}"

        # Read the table directly into a DataFrame
        df = pd.read_sql(query, con=engine)

        # Return the data
        return df.head()

    def __get_engine(self):
        # Create a database engine
        # Format: mysql+pymysql://user:password@host:port/database
        username = os.getenv("DB_USER")
        password = os.getenv("DB_PASSWORD")
        host = os.getenv("DB_HOST")
        port = os.getenv("DB_PORT")
        database = os.getenv("DB_NAME")

        escaped_password = urllib.parse.quote_plus(password)

        database_url = f"mysql+pymysql://{username}:{escaped_password}@{host}:{port}/{database}"
        engine = create_engine(database_url)

        return engine


