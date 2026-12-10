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

# Transaction 5
try:
    print("\nProduct BEFORE Transaction 5:")
    cur.execute("SELECT * FROM Product")
    print(tabulate(cur.fetchall(),
                   headers=["prodid", "pname", "price"]))

    print("\nStock BEFORE Transaction 5:")
    cur.execute("SELECT * FROM Stock")
    print(tabulate(cur.fetchall(),
                   headers=["prodid", "depid", "quantity"]))

    cur.execute("INSERT INTO Product VALUES ('p100', 'cd', 5)")
    cur.execute("INSERT INTO Stock VALUES ('p100', 'd2', 50)")

    con.commit()
    print("\nTransaction 5 committed successfully.")

    print("\nProduct AFTER Transaction 5:")
    cur.execute("SELECT * FROM Product")
    print(tabulate(cur.fetchall(),
                   headers=["prodid", "pname", "price"]))

    print("\nStock AFTER Transaction 5:")
    cur.execute("SELECT * FROM Stock")
    print(tabulate(cur.fetchall(),
                   headers=["prodid", "depid", "quantity"]))

except Exception as e:
    con.rollback()
    print("Uncommitted changes rolled back:", e)

finally:
    cur.close()
    con.close()