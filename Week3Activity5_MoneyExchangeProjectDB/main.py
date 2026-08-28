import sqlite3

from database import create_connection
from models import Customer, Currency, ExchangeRate, Transaction


# Display the main menu
def show_menu():
    print("\n===== MONEY EXCHANGE SYSTEM =====")
    print("1. Add Customer")
    print("2. Add Currency")
    print("3. Add Exchange Rate")
    print("4. Make Currency Exchange")
    print("5. View Transactions")
    print("0. Exit")


# Add a customer
def add_customer():
    customer = Customer(
        int(input("Customer ID: ")),
        input("First name: "),
        input("Last name: "),
        input("Phone: "),
        input("Email: "),
        input("Address: ")
    )

    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO customers
        (customer_id, first_name, last_name, phone, email, address)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        customer.customer_id,
        customer.first_name,
        customer.last_name,
        customer.phone,
        customer.email,
        customer.address
    ))

    conn.commit()
    conn.close()

    print("Customer added successfully!")


# Add a currency
def add_currency():
    currency = Currency(
        int(input("Currency ID: ")),
        input("Currency code (e.g. NZD): ").upper(),
        input("Currency name: "),
        input("Symbol: ")
    )

    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO currencies
        (currency_id, currency_code, currency_name, symbol, is_active)
        VALUES (?, ?, ?, ?, ?)
    """, (
        currency.currency_id,
        currency.currency_code,
        currency.currency_name,
        currency.symbol,
        int(currency.is_active)
    ))

    conn.commit()
    conn.close()

    print("Currency added successfully!")


# Add an exchange rate
def add_exchange_rate():
    rate = ExchangeRate(
        int(input("Rate ID: ")),
        int(input("From currency ID: ")),
        int(input("To currency ID: ")),
        float(input("Exchange rate: ")),
        input("Rate date (YYYY-MM-DD): ")
    )

    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO exchange_rates
        (rate_id, from_currency_id, to_currency_id, rate, rate_date)
        VALUES (?, ?, ?, ?, ?)
    """, (
        rate.rate_id,
        rate.from_currency_id,
        rate.to_currency_id,
        rate.rate,
        rate.rate_date
    ))

    conn.commit()
    conn.close()

    print("Exchange rate added successfully!")


# Make a currency exchange
def make_exchange():
    transaction = Transaction(
        int(input("Transaction ID: ")),
        int(input("Customer ID: ")),
        int(input("Exchange rate ID: ")),
        float(input("Amount to exchange: ")),
        float(input("Amount received: ")),
        input("Payment method (Cash/Card): ").title(),
        input("Transaction date (YYYY-MM-DD): ")
    )

    if transaction.payment_method not in ("Cash", "Card"):
        print("Payment method must be Cash or Card.")
        return

    conn = create_connection()
    cursor = conn.cursor()

    # Make sure the payment method exists
    cursor.execute("""
        INSERT OR IGNORE INTO payment_methods
        (payment_method)
        VALUES (?)
    """, (transaction.payment_method,))

    # Insert transaction
    cursor.execute("""
        INSERT INTO transactions
        (transaction_id, customer_id, rate_id, amount_from,
         amount_to, payment_method, transaction_date)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        transaction.transaction_id,
        transaction.customer_id,
        transaction.rate_id,
        transaction.amount_from,
        transaction.amount_to,
        transaction.payment_method,
        transaction.transaction_date
    ))

    conn.commit()
    conn.close()

    print("Currency exchange completed successfully!")


# View all transactions
def view_transactions():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            t.transaction_id,
            c.first_name || ' ' || c.last_name,
            t.amount_from,
            t.amount_to,
            t.payment_method,
            t.transaction_date
        FROM transactions t
        JOIN customers c
            ON t.customer_id = c.customer_id
    """)

    results = cursor.fetchall()

    print("\n--- Currency Exchange Transactions ---")

    for transaction in results:
        print(
            "Transaction:", transaction[0],
            "| Customer:", transaction[1],
            "| From:", transaction[2],
            "| To:", transaction[3],
            "| Payment:", transaction[4],
            "| Date:", transaction[5]
        )

    conn.close()


# Main program
def main():

    while True:

        show_menu()

        choice = input("Choose an option: ")

        try:
            if choice == "1":
                add_customer()

            elif choice == "2":
                add_currency()

            elif choice == "3":
                add_exchange_rate()

            elif choice == "4":
                make_exchange()

            elif choice == "5":
                view_transactions()

            elif choice == "0":
                print("Thank you for using the Money Exchange System!")
                break

            else:
                print("Invalid choice. Please try again.")

        except sqlite3.IntegrityError as error:
            print("Database error:", error)

        except ValueError:
            print("Please enter a valid number.")


# Start the program
if __name__ == "__main__":
    main()