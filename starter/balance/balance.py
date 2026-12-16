# balance.py


from transaction.transaction_category import TransactionCategory


class Balance:
    """Singleton class responsible for managing the user's balance."""

    # Store the unique instance of the Balance class
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.balance = 0.0
            cls._instance.observers = []

        return cls._instance

    @classmethod
    def get_instance(cls):
        """Return the unique instance of the Balance class."""

        # Create the instance only if it does not exist
        if cls._instance is None:
            cls._instance = cls()

        return cls._instance

    def get_balance(self):
        """Return the current balance."""

        return self.balance

    def add_income(self, amount):
        """Add income to the current balance."""

        self.balance += amount
        self._notify_observers(None)

    def add_expense(self, amount):
        """Subtract an expense from the current balance."""

        self.balance -= amount
        self._notify_observers(None)

    def apply_transaction(self, transaction):
        """Apply a transaction to the current balance."""

        # Validate the transaction category
        if not isinstance(transaction.category, TransactionCategory):
            raise ValueError("Invalid transaction category")

        # Apply the transaction according to its category
        if transaction.category == TransactionCategory.INCOME:
            self.balance += transaction.amount

        elif transaction.category == TransactionCategory.EXPENSE:
            self.balance -= transaction.amount

        # Notify all registered observers after the balance changes
        self._notify_observers(transaction)

    def register_observer(self, observer):
        """Register an observer to receive balance updates."""

        if observer not in self.observers:
            self.observers.append(observer)

    def remove_observer(self, observer):
        """Remove an observer from the notification list."""

        if observer in self.observers:
            self.observers.remove(observer)

    def _notify_observers(self, transaction):
        """Notify all registered observers about balance changes."""

        for observer in self.observers:
            observer.update(self.balance, transaction)

    def reset(self):
        """Reset the balance and clear registered observers."""

        self.balance = 0.0
        self.observers.clear()
