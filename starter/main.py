
from balance.balance import Balance
from balance.balance_observer import (
    PrintObserver,
    LowBalanceAlertObserver
)

from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory
from transaction.external_income_transaction import ExternalFreelanceIncome
from transaction.transaction_adapter import TransactionAdapter

from command.transaction_command import TransactionCommand


def main():
    print("Starting Personal Finance Manager...")
    print("-----------------------------------")

    # Get the Singleton balance instance
    balance = Balance.get_instance()
    balance.reset()

    # Register balance observers
    balance.register_observer(PrintObserver())
    balance.register_observer(LowBalanceAlertObserver(threshold=50))

    # Create standard transactions
    transactions = [
        Transaction(100, TransactionCategory.INCOME),
        Transaction(50, TransactionCategory.EXPENSE),
        Transaction(200, TransactionCategory.INCOME),
        Transaction(75, TransactionCategory.EXPENSE)
    ]

    # Create an external freelance income
    external_income = ExternalFreelanceIncome(
        amount=1200,
        invoice_id="INV-001",
        description="Freelance project payment"
    )

    # Adapt the external transaction to the internal format
    adapter = TransactionAdapter(external_income)
    adapted_transaction = adapter.to_transaction()

    transactions.append(adapted_transaction)

    # Execute transactions using the Command pattern
    print("\nProcessing transactions...")

    command_history = []

    for transaction in transactions:
        command = TransactionCommand(balance, transaction)
        command.execute()
        command_history.append(command)

    print("-----------------------------------")
    print(f"Balance before undo: ${balance.get_balance():.2f}")

    # Undo the last transaction
    print("\nUndoing the last transaction...")

    command_history[-1].undo()

    print("-----------------------------------")
    print(f"Final balance: ${balance.get_balance():.2f}")


if __name__ == "__main__":
    main()
