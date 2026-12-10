import os
import psycopg2
from tabulate import tabulate
from getpass import getpass

con = psycopg2.connect(
    database="cs623_project",
    user="postgres",
    password=os.getenv("PGPASSWORD") or getpass("Enter PostgreSQL password: "),
    host="localhost",
    port="5432"
)

# Isolation
con.set_isolation_level(3)

# Atomicity
con.autocommit = False

cur = con.cursor()

# Transaction 3
try:
    print("\nProduct BEFORE Transaction 3:")
    cur.execute("SELECT * FROM Product")
    print(tabulate(cur.fetchall(),
                   headers=["prodid", "pname", "price"]))

    print("\nStock BEFORE Transaction 3:")
    cur.execute("SELECT * FROM Stock")
    print(tabulate(cur.fetchall(),
                   headers=["prodid", "depid", "quantity"]))

    cur.execute("UPDATE Product SET prodid = 'pp1' WHERE prodid = 'p1'")

    con.commit()
    print("\nTransaction 3 committed successfully.")

    print("\nProduct AFTER Transaction 3:")
    cur.execute("SELECT * FROM Product")
    print(tabulate(cur.fetchall(),
                   headers=["prodid", "pname", "price"]))

    print("\nStock AFTER Transaction 3:")
    cur.execute("SELECT * FROM Stock")
    print(tabulate(cur.fetchall(),
                   headers=["prodid", "depid", "quantity"]))

except Exception as e:
    con.rollback()
    print("Uncommitted changes rolled back:", e)

finally:
    cur.close()
    con.close()