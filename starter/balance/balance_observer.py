# balance_observer.py


class IBalanceObserver:
    """Interface for balance observers."""

    def update(self, balance, transaction):
        """Handle balance updates."""

        # Require subclasses to implement this method
        raise NotImplementedError(
            "Subclasses must implement update method."
        )


class PrintObserver(IBalanceObserver):
    """Observer that displays the current balance after each update."""

    def update(self, balance, transaction):
        """Print the updated balance."""

        # Display the current balance
        print(f"Current balance: ${balance:.2f}")


class LowBalanceAlertObserver(IBalanceObserver):
    """Observer that alerts when the balance falls below a threshold."""

    def __init__(self, threshold):
        # Store the minimum balance threshold
        self.threshold = threshold

        # Track whether the low balance alert is currently active
        self.alert_triggered = False

    def update(self, balance, transaction):
        """Check the balance and update the alert status."""

        # Determine whether the balance is below the threshold
        self.alert_triggered = balance < self.threshold

        # Display an alert when the threshold is crossed
        if self.alert_triggered:
            print(
                f"WARNING: Low balance! "
                f"Current balance: ${balance:.2f}"
            )
