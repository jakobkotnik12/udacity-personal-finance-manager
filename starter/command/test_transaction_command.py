
import unittest

from balance.balance import Balance
from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory
from command.transaction_command import TransactionCommand


class TestTransactionCommand(unittest.TestCase):

    def setUp(self):
        # Reset the Singleton before each test
        self.balance = Balance.get_instance()
        self.balance.reset()

    def test_execute_income(self):
        transaction = Transaction(100, TransactionCategory.INCOME)
        command = TransactionCommand(self.balance, transaction)

        command.execute()

        self.assertEqual(self.balance.get_balance(), 100)

    def test_execute_expense(self):
        self.balance.add_income(200)

        transaction = Transaction(50, TransactionCategory.EXPENSE)
        command = TransactionCommand(self.balance, transaction)

        command.execute()

        self.assertEqual(self.balance.get_balance(), 150)

    def test_undo_income(self):
        transaction = Transaction(100, TransactionCategory.INCOME)
        command = TransactionCommand(self.balance, transaction)

        command.execute()
        command.undo()

        self.assertEqual(self.balance.get_balance(), 0)

    def test_undo_expense(self):
        self.balance.add_income(200)

        transaction = Transaction(50, TransactionCategory.EXPENSE)
        command = TransactionCommand(self.balance, transaction)

        command.execute()
        command.undo()

        self.assertEqual(self.balance.get_balance(), 200)

    def test_cannot_execute_twice(self):
        transaction = Transaction(100, TransactionCategory.INCOME)
        command = TransactionCommand(self.balance, transaction)

        command.execute()

        with self.assertRaises(RuntimeError):
            command.execute()

    def test_cannot_undo_before_execution(self):
        transaction = Transaction(100, TransactionCategory.INCOME)
        command = TransactionCommand(self.balance, transaction)

        with self.assertRaises(RuntimeError):
            command.undo()

    def test_dependency_injection(self):
        # Create a fake balance to test dependency injection
        class FakeBalance:
            def __init__(self):
                self.applied_transactions = []

            def apply_transaction(self, transaction):
                self.applied_transactions.append(transaction)

        fake_balance = FakeBalance()

        transaction = Transaction(100, TransactionCategory.INCOME)
        command = TransactionCommand(fake_balance, transaction)

        command.execute()

        self.assertEqual(len(fake_balance.applied_transactions), 1)
        self.assertIs(fake_balance.applied_transactions[0], transaction)


if __name__ == "__main__":
    unittest.main()
