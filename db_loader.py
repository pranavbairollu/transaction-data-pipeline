import os
import psycopg
from dotenv import load_dotenv
import logging
from decimal import Decimal

load_dotenv()

def get_connection():
    return psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

def load_transactions(transactions):
    inserted_count = 0

    with get_connection() as conn:
        with conn.cursor() as cursor:
            for transaction in transactions:
                transaction_id = transaction["transaction_id"]
                company = transaction["company"]
                amount = transaction["amount"]

                cursor.execute(
                    """
                    INSERT INTO loaded_transactions
                    (transaction_id, company, amount)
                    VALUES (%s, %s, %s)
                    ON CONFLICT (transaction_id) DO NOTHING
                    """,
                    (transaction_id, company, amount)
                )

                if cursor.rowcount == 1:
                    inserted_count += 1

                else:
                    cursor.execute(
                        """
                        SELECT company, amount
                        FROM loaded_transactions
                        WHERE transaction_id = %s
                        """,
                        (transaction_id,)
                    )

                    existing_record = cursor.fetchone()

                    if existing_record:
                        existing_company, existing_amount = existing_record

                        if (
                            existing_company.casefold() != company.casefold()
                            or Decimal(str(existing_amount)) != Decimal(str(amount))
                        ):
                            logging.warning(
                                "Transaction conflict detected for ID %s. "
                                "Existing: %s, %s | Incoming: %s, %s",
                                transaction_id,
                                existing_company,
                                existing_amount,
                                company,
                                amount
                            )

    return inserted_count