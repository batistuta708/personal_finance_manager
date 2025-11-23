# Personal Finance Manager

## Overview
Personal Finance Manager is a **command-line Python application** that allows users to manage **Accounts**, **Transactions**, and **Budgets**. The system supports **CRUD operations**, **CSV persistence**, **custom exceptions**, and is built using **object-oriented programming (OOP)** principles.  

This project was created as an assignment to demonstrate OOP, modular design, CSV data handling, exception management, and menu-driven CLI development.

---

## Features

- Manage **Accounts** (wallets, bank accounts, personal accounts)
- Manage **Transactions** (expenses and income)
- Manage **Budgets** (monthly spending plans)
- **CRUD operations** for all entities
- **Save and load data** using CSV files
- **Error handling** using custom exceptions
- Menu-driven **CLI** for interactive usage

---

## Project Structure

```
personal_finance_manager/
├── personal_finance/
│   ├── __init__.py
│   ├── main.py
│   ├── models/
│   │   ├── account.py
│   │   ├── transaction.py
│   │   └── budget.py
│   ├── managers/
│   │   ├── account_manager.py
│   │   ├── transaction_manager.py
│   │   └── budget_manager.py
│   ├── storage/
│   │   └── csv_storage.py
│   └── exceptions.py
├── tests/
│   └── test_finance.py
├── venv/
└── requirements.txt
```

---

## Installation

1. **Clone or download the project** to your local machine
2. **Navigate to the project folder**:

```bash
cd personal_finance_manager
```

3. **Create a virtual environment**:

```bash
python -m venv venv
```

4. **Activate the virtual environment**:

- macOS/Linux:

```bash
source venv/bin/activate
```

- Windows:

```bash
venv\Scripts\activate
```

5. **Install dependencies**:

```bash
pip install -r requirements.txt
```

---

## Running the Program

Run the main CLI using:

```bash
python -m personal_finance.main
```

You will see the **main menu**:

```
--- PERSONAL FINANCE MANAGER ---
1. Manage Accounts
2. Manage Transactions
3. Manage Budgets
4. Save to CSV
5. Load from CSV
6. Exit
```

Navigate through the menus to **create, list, and delete** Accounts, Transactions, and Budgets.  

---

## Example Usage

1. **Create an Account**:

```
Choose option: 1
ID: A1
Name: Wallet
Type: cash
Currency: HUF
Account created.
```

2. **List Accounts**:

```
Choose option: 2
ID: A1, Name: Wallet, Type: cash, Currency: HUF
```

3. **Save to CSV**:

```
Choose option: 4
All data saved to CSV successfully.
```

---

## Testing

Tests are implemented using **pytest**:

```bash
pytest -v
```

Covers:

- Unit tests (individual methods)
- Integration tests (interaction between classes)
- System tests (full workflow)

---

## CSV Files

Data is stored in CSV files:

- `accounts.csv`  
- `transactions.csv`  
- `budgets.csv`  

Example `accounts.csv`:

```
id,name,acc_type,currency
A1,Wallet,cash,HUF
```

---

## Notes

- Make sure the **virtual environment is activated** before running the program or tests.  
- All code follows **modular OOP design** for maintainability.  
- Custom exceptions handle invalid input and file errors gracefully.  

---

## Author

**Batistuta Indiazi**  
Assignment: Personal Finance Manager
