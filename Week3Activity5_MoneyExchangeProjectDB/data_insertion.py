from models import Customer, Currency, ExchangeRate, Transaction
from database import create_connection


def insert_sample_data():

    conn = create_connection()
    cursor = conn.cursor()

    # Create customer object
    customer = Customer(
        1,
        "John",
        "Smith",
        "0211234567",
        "john@example.com",
        "Auckland"
    )

    # Create currency objects
    nzd = Currency(
        1,
        "NZD",
        "New Zealand Dollar",
        "$"
    )

    usd = Currency(
        2,
        "USD",
        "US Dollar",
        "$"
    )

    aud = Currency(
        3,
        "AUD",
        "Australian Dollar",
        "$"
    )

    # Create exchange rate object
    exchange_rate = ExchangeRate(
        1,
        1,
        2,
        0.60,
        "2026-08-28"
    )

    # Create transaction object
    transaction = Transaction(
        1,
        1,
        1,
        100,
        60,
        "Cash",
        "2026-08-28"
    )

    # Insert customer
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

    # Insert NZD
    cursor.execute("""
        INSERT INTO currencies
        (currency_id, currency_code, currency_name, symbol, is_active)
        VALUES (?, ?, ?, ?, ?)
    """, (
        nzd.currency_id,
        nzd.currency_code,
        nzd.currency_name,
        nzd.symbol,
        int(nzd.is_active)
    ))

    # Insert USD
    cursor.execute("""
        INSERT INTO currencies
        (currency_id, currency_code, currency_name, symbol, is_active)
        VALUES (?, ?, ?, ?, ?)
    """, (
        usd.currency_id,
        usd.currency_code,
        usd.currency_name,
        usd.symbol,
        int(usd.is_active)
    ))

    # Insert AUD
    cursor.execute("""
        INSERT INTO currencies
        (currency_id, currency_code, currency_name, symbol, is_active)
        VALUES (?, ?, ?, ?, ?)
    """, (
        aud.currency_id,
        aud.currency_code,
        aud.currency_name,
        aud.symbol,
        int(aud.is_active)
    ))

    # Insert exchange rate
    cursor.execute("""
        INSERT INTO exchange_rates
        (rate_id, from_currency_id, to_currency_id, rate, rate_date)
        VALUES (?, ?, ?, ?, ?)
    """, (
        exchange_rate.rate_id,
        exchange_rate.from_currency_id,
        exchange_rate.to_currency_id,
        exchange_rate.rate,
        exchange_rate.rate_date
    ))

    # Insert Cash and Card
    cursor.execute(
        "INSERT INTO payment_methods VALUES (?)",
        ("Cash",)
    )

    cursor.execute(
        "INSERT INTO payment_methods VALUES (?)",
        ("Card",)
    )

    # Insert transaction
    cursor.execute("""
        INSERT INTO transactions
        (transaction_id, customer_id, rate_id,
         amount_from, amount_to, payment_method, transaction_date)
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

    print("Sample data inserted successfully!")


insert_sample_data()