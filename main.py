from dotenv import load_dotenv

from data_source_readers.excel_reader import ExcelReader
from data_source_readers.mysql_reader import MySqlReader

# Load the variables from the .env file into the system environment
load_dotenv()

sql_reader = MySqlReader(table_name='user_data')
print(sql_reader.read_data())
print()

my_reader = ExcelReader(file_name='data_sources/my_excel.xlsx', sheet_name='User Data')
print(my_reader.read_data())
