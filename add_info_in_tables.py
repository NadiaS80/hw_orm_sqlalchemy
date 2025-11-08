import json
from create_tables import session, Publisher, Book, Shop, Stock, Sale


def insert_in_tables():
    """
    Load initial test data from a JSON file and insert it into the database.

    The JSON file must contain objects with keys:
        - 'model': model name ('publisher', 'book', 'shop', 'stock', or 'sale')
        - 'pk': primary key value (int)
        - 'fields': dictionary of model fields and their values

    Commits all inserted records to the database after processing.
    """
    with open('tests_data.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    

    for o in data:
        if o['model'] == 'publisher':
            obj = Publisher(id = o['pk'], name = o['fields']['name'])
        elif o['model'] == 'book':
            obj = Book(id = o['pk'], title = o['fields']['title'], id_publisher = o['fields']['id_publisher'])
        elif o['model'] == 'shop':
            obj = Shop(id = o['pk'], name = o['fields']['name'])
        elif o['model'] == 'stock':
            obj = Stock(id = o['pk'], count = o['fields']['count'], id_book = o['fields']['id_book'], id_shop = o['fields']['id_shop'])
        elif o['model'] == 'sale':
            obj = Sale(
                id = o['pk'], 
                price = float(o['fields']['price']), 
                date_sale = o['fields']['date_sale'].split('T')[0], 
                count = o['fields']['count'], 
                id_stock = o['fields']['id_stock']
            )
        session.add(obj)

    session.commit()
    session.close()