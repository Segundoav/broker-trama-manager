import sqlite3

DB_NAME = "broker.db"


def connect():
    """Open a connection to the SQLite database file."""
    return sqlite3.connect(DB_NAME)


def create_tables():
    """Create the customers and policies tables if they do not exist yet."""
    connection = connect()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            dni TEXT PRIMARY KEY,
            first_names TEXT NOT NULL,
            paternal_surname TEXT NOT NULL,
            maternal_surname TEXT,
            birth_date TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS policies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_dni TEXT NOT NULL,
            policy_number TEXT NOT NULL,
            start_date TEXT,
            FOREIGN KEY (customer_dni) REFERENCES customers(dni)
        )
    """)

    connection.commit()
    connection.close()


def insert_customer(dni, first_names, paternal_surname, maternal_surname, birth_date=None):
    """Insert a new customer. Return True if saved, False if the DNI already exists."""
    connection = connect()
    cursor = connection.cursor()
    try:
        cursor.execute(
            "INSERT INTO customers (dni, first_names, paternal_surname, maternal_surname, birth_date) VALUES (?, ?, ?, ?, ?)",
            (dni, first_names, paternal_surname, maternal_surname, birth_date),
        )
        connection.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        connection.close()


def find_customer(dni):
    """Return the customer row with the given DNI, or None if not found."""
    connection = connect()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM customers WHERE dni = ?", (dni,))
    row = cursor.fetchone()
    connection.close()
    return row


def update_birth_date(dni, birth_date):
    """Set the birth date of a customer. Return True if a row was updated."""
    connection = connect()
    cursor = connection.cursor()
    cursor.execute("UPDATE customers SET birth_date = ? WHERE dni = ?", (birth_date, dni))
    connection.commit()
    changed = cursor.rowcount
    connection.close()
    return changed > 0


def delete_customer(dni):
    """Delete a customer by DNI. Return True if a row was deleted."""
    connection = connect()
    cursor = connection.cursor()
    cursor.execute("DELETE FROM customers WHERE dni = ?", (dni,))
    connection.commit()
    deleted = cursor.rowcount
    connection.close()
    return deleted > 0


def insert_policy(customer_dni, policy_number, start_date):
    """Insert a new policy linked to a customer by DNI."""
    connection = connect()
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO policies (customer_dni, policy_number, start_date) VALUES (?, ?, ?)",
        (customer_dni, policy_number, start_date),
    )
    connection.commit()
    connection.close()


def list_policies_with_customer():
    """Return every policy joined with the name of its customer (SQL JOIN)."""
    connection = connect()
    cursor = connection.cursor()
    cursor.execute("""
        SELECT policies.policy_number, policies.start_date,
               customers.first_names, customers.paternal_surname
        FROM policies
        JOIN customers ON policies.customer_dni = customers.dni
    """)
    rows = cursor.fetchall()
    connection.close()
    return rows


if __name__ == "__main__":
    # Quick test with made-up data
    create_tables()
    insert_customer("12345678", "JUAN", "PEREZ", "GOMEZ")
    insert_policy("12345678", "POL-001", "01/01/2026")
    print(list_policies_with_customer())