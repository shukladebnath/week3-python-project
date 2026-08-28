# Customer class
class Customer:

    def __init__(self, customer_id, first_name, last_name,
                 phone, email, address):

        self.customer_id = customer_id
        self.first_name = first_name
        self.last_name = last_name
        self.phone = phone
        self.email = email
        self.address = address


# Currency class
class Currency:

    def __init__(self, currency_id, currency_code,
                 currency_name, symbol, is_active=True):

        self.currency_id = currency_id
        self.currency_code = currency_code
        self.currency_name = currency_name
        self.symbol = symbol
        self.is_active = is_active


# Exchange Rate class
class ExchangeRate:

    def __init__(self, rate_id, from_currency_id,
                 to_currency_id, rate, rate_date):

        self.rate_id = rate_id
        self.from_currency_id = from_currency_id
        self.to_currency_id = to_currency_id
        self.rate = rate
        self.rate_date = rate_date


# Payment Method class
class PaymentMethod:

    def __init__(self, payment_method):

        self.payment_method = payment_method


# Transaction class
class Transaction:

    def __init__(self, transaction_id, customer_id,
                 rate_id, amount_from, amount_to,
                 payment_method, transaction_date):

        self.transaction_id = transaction_id
        self.customer_id = customer_id
        self.rate_id = rate_id
        self.amount_from = amount_from
        self.amount_to = amount_to
        self.payment_method = payment_method
        self.transaction_date = transaction_date