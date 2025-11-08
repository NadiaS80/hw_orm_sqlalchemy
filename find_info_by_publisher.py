from create_tables import session, Publisher, Book, Shop, Stock, Sale


def find_info(publisher_name=None, publisher_id=None):
    result = []
    query = session.query(Sale).join(Stock).join(Book).join(Publisher).join(Shop)
    if publisher_name is not None:
        query = query.filter(Publisher.name == publisher_name)
    elif publisher_id is not None:
        query = query.filter(Publisher.id == publisher_id)
    for i in query.all():
        result.append(f'{i.stock.book.title} | {i.stock.shop.name} | {i.price} | {i.date_sale}\n')
    return ''.join(result) if result else 'По данному автору информация не найдена'