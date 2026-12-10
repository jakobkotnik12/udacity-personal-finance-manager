# Personal Finance Manager — Design Patterns Project

## Project Overview

A Python application that manages income and expense transactions using Object-Oriented Programming and four design patterns.

The project implements:
- Singleton
- Adapter
- Observer
- Command (additional pattern)

Dependency Injection is also used to improve modularity and testability.

## Project Structure

```text
cd14600-project-starter/
├── starter/
│   ├── balance/
│   │   ├── __init__.py
│   │   ├── balance.py
│   │   ├── balance_observer.py
│   │   ├── test_balance.py
│   │   └── test_balance_observer.py
│   │
│   ├── command/
│   │   ├── __init__.py
│   │   ├── transaction_command.py
│   │   └── test_transaction_command.py
│   │
│   ├── transaction/
│   │   ├── __init__.py
│   │   ├── transaction.py
│   │   ├── transaction_category.py
│   │   ├── external_income_transaction.py
│   │   ├── transaction_adapter.py
│   │   ├── test_transaction.py
│   │   └── test_transaction_adapter.py
│   │
│   └── main.py
│
└── README.md
```

## Application Architecture

```mermaid
flowchart TD
    A["main.py"] --> B["Transaction"]
    A --> C["TransactionAdapter"]
    C --> D["ExternalFreelanceIncome"]
    A --> E["TransactionCommand"]
    E --> F["Balance (Singleton)"]
    F --> G["PrintObserver"]
    F --> H["LowBalanceAlertObserver"]
    E --> I["Undo Operation"]
    I --> F
```

## Design Patterns

### 1. Singleton — Balance

Ensures that only one Balance instance exists throughout the application. All transactions operate on the same centralized balance.

### 2. Adapter — TransactionAdapter

Converts external freelance income (`ExternalFreelanceIncome`) into the internal `Transaction` format without modifying the original transaction class.

### 3. Observer — Balance Observers

Notifies registered observers whenever the balance changes:
- `PrintObserver`: Displays the current balance.
- `LowBalanceAlertObserver`: Triggers an alert when the balance falls below a defined threshold.

### 4. Command — TransactionCommand

Encapsulates transactions as executable objects. Implements `execute()` to apply transactions and `undo()` to reverse them.

**Why Command?**

It provides transaction reversal functionality and separates transaction execution from the main application logic.

**Trade-off:** Each transaction requires an additional command object, increasing implementation complexity.

## Dependency Injection

`TransactionCommand` receives the Balance instance through its constructor instead of creating it internally.

This reduces coupling and allows alternative dependencies, such as `FakeBalance`, to be used in unit tests.

## Installation and Execution

Requirements: Python 3.10 or higher.

Run from the `starter` directory:

```bash
python main.py
```

## Unit Testing

The project uses Python's built-in `unittest` framework.

Run all tests:

```bash
python -m unittest -v
```

The project currently contains **20 passing unit tests**, covering Balance, Transaction, Adapter, Observer, Command and Dependency Injection.

## Design Reflection

The four design patterns improve the application's structure and extensibility.

Singleton centralizes balance management, Adapter simplifies external integrations, Observer separates balance updates from notification logic, and Command encapsulates transaction execution and reversal.

Dependency Injection further improves testability by allowing components to receive alternative dependencies.

The main trade-off is additional architectural complexity, as each pattern introduces extra classes or interactions. However, this complexity is justified by the improved separation of responsibilities and maintainability.
