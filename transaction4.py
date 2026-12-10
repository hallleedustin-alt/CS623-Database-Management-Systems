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

# Transaction 4
try:
    print("\nDepot BEFORE Transaction 4:")
    cur.execute("SELECT * FROM Depot")
    print(tabulate(cur.fetchall(),
                   headers=["depid", "addr", "volume"]))

    print("\nStock BEFORE Transaction 4:")
    cur.execute("SELECT * FROM Stock")
    print(tabulate(cur.fetchall(),
                   headers=["prodid", "depid", "quantity"]))

    cur.execute("UPDATE Depot SET depid = 'dd1' WHERE depid = 'd1'")

    con.commit()
    print("\nTransaction 4 committed successfully.")

    print("\nDepot AFTER Transaction 4:")
    cur.execute("SELECT * FROM Depot")
    print(tabulate(cur.fetchall(),
                   headers=["depid", "addr", "volume"]))

    print("\nStock AFTER Transaction 4:")
    cur.execute("SELECT * FROM Stock")
    print(tabulate(cur.fetchall(),
                   headers=["prodid", "depid", "quantity"]))

except Exception as e:
    con.rollback()
    print("Uncommitted changes rolled back:", e)

finally:
    cur.close()
    con.close()