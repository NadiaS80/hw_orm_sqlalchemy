# 📚 SQLAlchemy Homework Project  

This project is a **training exercise** designed to demonstrate the practical use of SQLAlchemy ORM — a Python library that lets you work with databases using classes and objects instead of raw SQL queries.  
It was created as part of an educational module to explore the relationship between Python code and relational databases in a clean, object-oriented way.  

---

## 🧩 Overview  

The system simulates a small bookstore database.  
It allows you to:  
- Create database tables using SQLAlchemy models.  
- Automatically populate data from a JSON file.  
- Query and display information about book sales based on the publisher.  

The entire project works through SQLAlchemy’s ORM layer — no manual SQL writing required (though it’s happening behind the scenes like a tiny, obedient database gnome).  

---

## ⚙️ Features  

- Uses **PostgreSQL** as the database backend.  
- Fully modular structure — all models, data loaders, and query functions are split into separate files.  
- Demonstrates `join()` queries, relationships (`ForeignKey`, `relationship`), and filtering.  
- Allows flexible lookups by publisher `name` or `id`.  
- Simple and extendable code structure for further practice or refactoring.  

---

## 📁 Project Structure  

```
hw_sql_alchemy/
│
├── create_tables.py          → defines models, metadata, and DB connection  
├── add_info_in_tables.py     → reads test data from JSON and inserts into DB  
├── find_info_by_publisher.py → queries sales filtered by publisher name or ID  
├── tests_data.json           → sample JSON dataset for database population  
└── run_kod.py                → main executable file that ties everything together  
```

---

## 🧠 How It Works  


1. The script connects to the PostgreSQL database using SQLAlchemy’s `create_engine()`.  
2. Tables are created via `Base.metadata.create_all(engine)`.  
3. Test data from `tests_data.json` is read, parsed, and inserted into the appropriate tables.  
4. A query function retrieves joined data to display book titles, shops, prices, and sale dates.  


The architecture encourages modular and clean code separation — **models, data loading, and queries live independently**, but interact seamlessly through the session layer.  

---

## 💻 Installation & Run  

**1. Clone the repository**

```
git clone https://github.com/NadiaS80/hw_orm_sqlalchemy.git
cd hw_sql_alchemy
```

**2. Install dependencies**

```
pip install -r requirements.txt
```

**3. Configure your database connection**

Inside `create_tables.py`, replace the placeholders:
```
login = 'YOUR-LOGIN'
password = 'YOUR-PASSWORD'
host = 'YOUR-HOST'
port = 'YOUR-PORT'
db_name = 'YOUR-DATABASE-NAME'
```

**4. Run the project**

```
python run_kod.py
```

---

## 📘 Example Output  

```
Programming Python, 4th Edition | Labirint | 50.05 | 2018-10-25  
Learning Python, 4th Edition | OZON | 16.00 | 2018-10-25  
```

---

## 🧰 Tech Stack  

- Python 3.13  
- SQLAlchemy ORM  
- PostgreSQL  
- JSON  

---

## 👩‍💻 Author  Notes
 
> “If your database finally connects after 10 failed attempts — congratulations, you’ve ascended to DBA status.”  

---

## 📄 License  

MIT License  
