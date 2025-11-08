import sqlalchemy as sq
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

login = 'YOUR-LOGIN'
password = 'YOUR-PASSWORD'
host = 'YOUR-HOST'
port = 'YOUR-PORT'
db_name = 'YOUR_DATA_BASE_NAME'

DSN = f'postgresql://{login}:{password}@{host}:{port}/{db_name}'
engine = sq.create_engine(DSN)
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()


class Publisher(Base):
    """Database model representing a book publisher."""

    __tablename__ = 'publisher'

    id = sq.Column(sq.Integer, primary_key=True)
    name = sq.Column(sq.String(length=80), nullable=False)

 
class Book(Base):
    """Database model representing a book with a title and a publisher relationship."""

    __tablename__ = 'book'

    id = sq.Column(sq.Integer, primary_key=True)
    title = sq.Column(sq.String(length=200), nullable=False, unique=True)
    id_publisher = sq.Column(sq.Integer, sq.ForeignKey('publisher.id'), nullable=False)

    publisher = relationship('Publisher', backref='books')


class Shop(Base):
    """Database model representing a shop that sells books."""

    __tablename__ = 'shop'

    id = sq.Column(sq.Integer, primary_key=True)
    name = sq.Column(sq.String(length=80), nullable=False)



class Stock(Base):
    """Database model representing the stock of books available in each shop."""

    __tablename__ = 'stock'

    id = sq.Column(sq.Integer, primary_key=True)
    count = sq.Column(sq.Integer, nullable=False)
    id_book = sq.Column(sq.Integer, sq.ForeignKey('book.id'), nullable=False)
    id_shop = sq.Column(sq.Integer, sq.ForeignKey('shop.id'), nullable=False)

    book = relationship('Book', backref='stocks')
    shop = relationship('Shop', backref='stocks')



class Sale(Base):
    """Database model representing a book sale, including price, date, and quantity."""

    __tablename__ = 'sale'

    id = sq.Column(sq.Integer, primary_key=True)
    price = sq.Column(sq.Float, nullable=False)
    date_sale = sq.Column(sq.String(length=10), nullable=False)
    count = sq.Column(sq.Integer, nullable=False)
    id_stock = sq.Column(sq.Integer, sq.ForeignKey('stock.id'), nullable=False)

    stock = relationship('Stock', backref='sales')



def create_tables(engine):
    """Create all database tables defined in SQLAlchemy models using the given engine."""
    Base.metadata.create_all(engine) 

def delete_tables(engine):
    """Drop all database tables defined in SQLAlchemy models using the given engine."""
    Base.metadata.drop_all(engine)
