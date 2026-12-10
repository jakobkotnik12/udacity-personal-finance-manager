# Personal Finance Manager — Design Patterns Project

This project is a hands-on exercise in applying Object-Oriented Design Patterns to build a simplified personal finance manager.
You will implement and extend starter code to add functionality such as tracking transactions, adapting external data, observing balance changes, and ensuring proper architectural patterns.

## Getting Started

### Dependencies

Make sure you have python version >= 3.10.x installed on your computer. 


### Installation

1. Clone the repo:

```
bash
git clone https://github.com/udacity/cd14600-project-starter.git
cd cd14600-project-starter/starter
```

2. Run the Program: 
```
python main.py
```

## Testing

This project uses Python’s built-in unittest framework.

To run all tests:

```
python -m unittest discover
```

To run a single test file:
```
python -m unittest balance/test_balance_observer.py
```

### Break Down Tests

- test_balance.py → Verifies correct implementation of the Singleton Balance class.
- test_transaction.py → Confirms transactions update balances correctly.
- test_transaction_adapter.py → Ensures external income data is correctly adapted into Transaction objects.
- test_balance_observer.py → Validates that low-balance alerts are triggered at the correct threshold.

## Project Instructions

1. Implement Singleton Balance Class – Ensure only one balance object exists throughout the app.
2. Complete Transaction Class – Handle income and expense transactions.
3. Implement Adapter Pattern – Adapt external freelance income data into internal Transaction objects.
4. Implement Observer Pattern – Create a low balance observer that triggers an alert when funds drop too low.
5. Add Unit Tests – Write tests for all implemented functionality.
6. Choose and Implement a Fourth Pattern – Pick one additional design pattern (e.g., Strategy, Command, Decorator, etc.) and integrate it into your project.
7. Provide a Reflection – Add a short write-up in your repo (README or separate file) explaining your design choices.

## Built With

* [Python](https://www.python.org/) – Main programming language
* [unittest](https://docs.python.org/3/library/unittest.html) – Testing framework
* [PEP8](https://peps.python.org/pep-0008/) – Style guide for Python code

## License

[License](LICENSE.txt)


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
