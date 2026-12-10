# transaction_adapter.py


from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory


class TransactionAdapter:
    """Adapts external transactions to the internal Transaction format."""

    def __init__(self, external_transaction):
        # Store the external transaction object
        self.external_transaction = external_transaction

    def to_transaction(self):
        """Convert external freelance income into an internal transaction."""

        # Map the external amount to an internal income transaction
        return Transaction(
            self.external_transaction.amount,
            TransactionCategory.INCOME
        )
