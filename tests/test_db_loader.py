import unittest
from unittest.mock import MagicMock, patch

from db_loader import load_transactions
from decimal import Decimal


class TestDatabaseLoader(unittest.TestCase):

    @patch("db_loader.get_connection")
    def test_new_transaction_inserted(self, mock_get_connection):

        mock_connection = MagicMock()
        mock_cursor = MagicMock()

        mock_get_connection.return_value.__enter__.return_value = mock_connection
        mock_connection.cursor.return_value.__enter__.return_value = mock_cursor

        mock_cursor.rowcount = 1

        transactions = [
            {
                "transaction_id": "test001",
                "company": "Amazon",
                "amount": "150.00"
            }
        ]

        inserted_count = load_transactions(transactions)

        self.assertEqual(inserted_count, 1)
        mock_cursor.execute.assert_called_once()

    @patch("db_loader.get_connection")
    def test_unchanged_transaction_skipped(self, mock_get_connection):

        mock_connection = MagicMock()
        mock_cursor = MagicMock()

        mock_get_connection.return_value.__enter__.return_value = mock_connection
        mock_connection.cursor.return_value.__enter__.return_value = mock_cursor

        mock_cursor.rowcount = 0
        mock_cursor.fetchone.return_value = ("Amazon", Decimal("150.00"))

        transactions = [
            {
                "transaction_id": "test001",
                "company": "Amazon",
                "amount": "150.00"
            }
        ]

        with self.assertNoLogs("root", level="WARNING"):
            inserted_count = load_transactions(transactions)

        self.assertEqual(inserted_count, 0)

    @patch("db_loader.get_connection")
    def test_changed_transaction_logs_warning(self, mock_get_connection):

        mock_connection = MagicMock()
        mock_cursor = MagicMock()

        mock_get_connection.return_value.__enter__.return_value = mock_connection
        mock_connection.cursor.return_value.__enter__.return_value = mock_cursor

        mock_cursor.rowcount = 0
        mock_cursor.fetchone.return_value = ("Amazon", Decimal("50.00"))

        transactions = [
            {
                "transaction_id": "test001",
                "company": "Amazon",
                "amount": "75.00"
            }
        ]

        with self.assertLogs("root", level="WARNING") as log:
            inserted_count = load_transactions(transactions)

        self.assertEqual(inserted_count, 0)
        self.assertIn("Transaction conflict detected", log.output[0])
        self.assertEqual(mock_cursor.execute.call_count, 2)


if __name__ == "__main__":
    unittest.main()