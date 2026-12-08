
# CS623 - Database Management Systems Project

## Project Description

This project implements six database transactions using Python and PostgreSQL. The database consists of three relations: Product, Depot, and Stock.

The transactions implement ACID properties and use reactive foreign key constraints to maintain referential integrity.

## Technologies Used

- Python
- PostgreSQL
- psycopg2
- tabulate

## Database Relations

- Product (prodid, pname, price)
- Depot (depid, addr, volume)
- Stock (prodid, depid, quantity)

The Stock relation uses a composite primary key and foreign keys referencing Product and Depot.

Reactive constraints:

- ON DELETE CASCADE
- ON UPDATE CASCADE

## Transactions

1. Delete product p1 from Product and Stock.
2. Delete depot d1 from Depot and Stock.
3. Update product p1 to pp1 in Product and Stock.
4. Update depot d1 to dd1 in Depot and Stock.
5. Insert product (p100, cd, 5) and stock (p100, d2, 50).
6. Insert depot (d100, Chicago, 100) and stock (p1, d100, 100).

## ACID Properties

- Atomicity: Explicit commit and rollback with autocommit disabled.
- Consistency: Primary keys, foreign keys, and reactive constraints.
- Isolation: SERIALIZABLE isolation level.
- Durability: Committed transactions are persisted by PostgreSQL.

## Installation

Install the required Python dependencies:

    pip install -r requirements.txt

Create a PostgreSQL database named cs623_project.

Execute database.sql to create and populate the tables.

## Execution

Execute each transaction independently:

    python transaction1.py
    python transaction2.py
    python transaction3.py
    python transaction4.py
    python transaction5.py
    python transaction6.py

Enter the PostgreSQL password when prompted.

Restore the original sample data between transactions.

## Rollback Testing

Execute:

    python rollback_test.py

This test intentionally generates a foreign key violation to demonstrate that all uncommitted changes are rolled back.

## Results

All six required transactions were successfully executed and verified. The rollback test also successfully demonstrated atomicity and foreign key constraint enforcement.
