from create_tables import create_tables, delete_tables, engine
from add_info_in_tables import session
from find_info_by_publisher import find_info
from add_info_in_tables import insert_in_tables

if __name__ == '__main__':
    """
    Entry point for running the entire SQLAlchemy project.

    - Drops existing tables
    - Creates new tables
    - Loads initial test data from JSON
    - Executes a sample query to display sales information by publisher
    """
    # delete_tables(engine)
    create_tables(engine)
    insert_in_tables()

    user_search = input('Поиск по имени писателя - 1, по id - 2')
    if user_search == 1:
        user_search_name = input('Введи имя писателя: ')
        find_info(publisher_name=user_search_name)
    elif user_search == 2:
        user_search_id = input('Введи id писателя: ')
        find_info(publisher_id=user_search_id)
    else:
        print('Такого номера команды нет')