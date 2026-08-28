import sqlite3


# Connect to the SQLite database
def create_connection():
    conn = sqlite3.connect("money_exchange.db")
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


# Create all required tables
def create_tables():

    conn = create_connection()
    cursor = conn.cursor()

    # 1. Customer table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            customer_id INTEGER PRIMARY KEY,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            phone TEXT,
            email TEXT,
            address TEXT
        )
    """)

    # 2. Currency table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS currencies (
            currency_id INTEGER PRIMARY KEY,
            currency_code TEXT NOT NULL UNIQUE,
            currency_name TEXT NOT NULL,
            symbol TEXT,
            is_active INTEGER NOT NULL DEFAULT 1
        )
    """)

    # 3. Exchange Rate table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS exchange_rates (
            rate_id INTEGER PRIMARY KEY,
            from_currency_id INTEGER NOT NULL,
            to_currency_id INTEGER NOT NULL,
            rate REAL NOT NULL,
            rate_date TEXT NOT NULL,

            FOREIGN KEY (from_currency_id)
                REFERENCES currencies(currency_id),

            FOREIGN KEY (to_currency_id)
                REFERENCES currencies(currency_id)
        )
    """)

    # 4. Payment Method table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS payment_methods (
            payment_method TEXT PRIMARY KEY
        )
    """)

    # 5. Transaction table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            transaction_id INTEGER PRIMARY KEY,
            customer_id INTEGER NOT NULL,
            rate_id INTEGER NOT NULL,
            amount_from REAL NOT NULL,
            amount_to REAL NOT NULL,
            payment_method TEXT NOT NULL,
            transaction_date TEXT NOT NULL,

            FOREIGN KEY (customer_id)
                REFERENCES customers(customer_id),

            FOREIGN KEY (rate_id)
                REFERENCES exchange_rates(rate_id),

            FOREIGN KEY (payment_method)
                REFERENCES payment_methods(payment_method)
        )
    """)

    conn.commit()
    conn.close()

    print("Database and tables created successfully!")


# Run the function
create_tables()