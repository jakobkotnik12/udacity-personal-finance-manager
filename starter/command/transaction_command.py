
from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory


class TransactionCommand:
    """Encapsulates a transaction as an executable and reversible command."""

    def __init__(self, balance, transaction):
        # Inject the Balance dependency instead of creating it internally
        self.balance = balance
        self.transaction = transaction

        # Track whether the command has already been executed
        self.executed = False

    def execute(self):
        """Apply the transaction to the injected balance."""

        # Prevent executing the same command twice without undoing it
        if self.executed:
            raise RuntimeError("Command has already been executed.")

        # Apply the original transaction
        self.balance.apply_transaction(self.transaction)

        # Mark the command as executed
        self.executed = True

    def undo(self):
        """Reverse the transaction and restore the previous balance."""

        # Ensure the command has been executed before undoing it
        if not self.executed:
            raise RuntimeError("Cannot undo a command that was not executed.")

        # Determine the inverse transaction category
        if self.transaction.category == TransactionCategory.INCOME:
            inverse_category = TransactionCategory.EXPENSE

        elif self.transaction.category == TransactionCategory.EXPENSE:
            inverse_category = TransactionCategory.INCOME

        else:
            raise ValueError("Invalid transaction category.")

        # Create a transaction with the opposite category
        inverse_transaction = Transaction(
            self.transaction.amount,
            inverse_category
        )

        # Apply the inverse transaction to restore the previous balance
        self.balance.apply_transaction(inverse_transaction)

        # Mark the command as no longer executed
        self.executed = False
