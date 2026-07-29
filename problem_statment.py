def get_user_data_from_excel(file_name: str, sheet_name: str) -> dict:
    print(f'Read data from {file_name} and sheet {sheet_name}')

    return {
        "email": "admin@gmail.com",
        "password": "@admin"
    }


def get_registration_details_from_database(database_details: str, table_name: str) -> dict:
    print(f'Read data from table: {table_name}')

    return {
        'first_name': 'Mary',
        'last_name': 'Cooper',
        'email': 'mary@gmail.com',
        'password': '@123',
        'confirm_password': '#4',
        'group': 'Automation Group'
    }


def get_group_data_from_excel(file_name: str, sheet_name: str) -> dict:
    print(f'Read data from {file_name} and sheet {sheet_name}')

    return {
        'name': 'Group Name',
        'description': 'Description',
        'year': 2026,
        'capacity': 1,
        'start_date': '2026/09/01',
        'end_date': '2026/10/01'
    }


def get_user_data(data_source):
    if data_source == 'Excel':
        return get_user_data_from_excel()
    elif data_source == 'Database':
        return {
            'soem_data': 'some data...'
        }

    return {

    }


def test_one():
    print('This is testing logging in')
    # This data comes from Excel

    login_data: dict = get_user_data_from_excel(file_name='', sheet_name='')

    # We will login


def test_two():
    print('This is testing registration')
    # This data comes from a database

    register_data: dict = get_registration_details_from_database(database_details='', table_name='users')

    # We will do the register


def test_three():
    print('This will test creating new groups')
    # This data will come from Excel

    group_data = get_group_data_from_excel(file_name='', sheet_name='')

    # This will do our tests


test_one()
print()

test_two()
print()

test_three()
print()
