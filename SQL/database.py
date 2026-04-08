import sqlite3
 
conn = sqlite3.connect("company.db")
cursor = conn.cursor()
 
cursor.execute("""
 
CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY,
    name TEXT,
    city TEXT,
    age INTEGER
 )
 
""")
 
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER, 
    amount REAL,
    FOREIGN KEY(customer_id) REFERENCES customers (customer_id)
)
""")

cursor.execute("INSERT INTO customers (name, city, age) VALUES ('Alice', 'Chennai', 28)") 
cursor.execute("INSERT INTO customers (name, city, age) VALUES ('Bob', 'Bangalore', 35)")
cursor.execute("INSERT INTO orders (customer_id, amount) VALUES (1, 2500)")
cursor.execute("INSERT INTO orders (customer_id, amount) VALUES (2, 4000)") 
conn.commit() 
conn.close()
 
print("Database created successfully!")