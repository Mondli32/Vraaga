import pandas as pd

from data_source_readers.base_reader import BaseReader


class ExcelReader(BaseReader):
    def __init__(self, file_name: str, sheet_name: str):
        self.__file_name = file_name
        self.__sheet_name = sheet_name

    def read_data(self) -> pd.DataFrame:
        dataframe_sheet = pd.read_excel(self.__file_name, sheet_name=self.__sheet_name)

        # admin_rows = dataframe_sheet[dataframe_sheet['User Type'] == 'Admin']

        # return admin_rows

        # 2. Convert all rows to a raw list of dictionaries
        raw_list = dataframe_sheet.to_dict(orient='records')

        # 3. Format keys to snake_case for every row
        formatted_list = [
            {
                'user_type': row.get('User Type'),
                'email': row.get('Email Address'),
                'password': row.get('Password')
            }
            for row in raw_list
        ]

        return formatted_list

        # return dataframe_sheet.head()
        # return dataframe_sheet.iloc[[1]]



