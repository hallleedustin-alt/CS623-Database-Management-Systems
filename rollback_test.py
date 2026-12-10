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

# ACID Rollback Test
try:
    cur.execute("INSERT INTO Product VALUES ('p100', 'cd', 5)")
    print("Product insertion successful.")

    cur.execute("INSERT INTO Stock VALUES ('p100', 'd999', 50)")

    con.commit()
    print("Transaction committed successfully.")

except Exception as e:
    con.rollback()
    print("Transaction rolled back.")
    print(e)

finally:
    cur.execute("SELECT * FROM Product")
    print("\nProduct AFTER rollback:")
    print(tabulate(cur.fetchall(),
                   headers=["prodid", "pname", "price"]))

    cur.execute("SELECT * FROM Stock")
    print("\nStock AFTER rollback:")
    print(tabulate(cur.fetchall(),
                   headers=["prodid", "depid", "quantity"]))

    cur.close()
    con.close()