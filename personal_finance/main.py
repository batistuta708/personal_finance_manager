from personal_finance.managers.account_manager import AccountManager
from personal_finance.managers.transaction_manager import TransactionManager
from personal_finance.managers.budget_manager import BudgetManager
from personal_finance.storage.csv_storage import CSVStorage
from personal_finance.exceptions import StorageError

acc_manager = AccountManager()
tr_manager = TransactionManager()
bud_manager = BudgetManager()

def main_menu():
    while True:
        print("\n--- PERSONAL FINANCE MANAGER ---")
        print("1. Manage Accounts")
        print("2. Manage Transactions")
        print("3. Manage Budgets")
        print("4. Save to CSV")
        print("5. Load from CSV")
        print("6. Exit")
        choice = input("Choose option: ")

        if choice == "1":
            account_menu()
        elif choice == "2":
            transaction_menu()
        elif choice == "3":
            budget_menu()
        elif choice == "4":
            save_all()
        elif choice == "5":
            load_all()
        elif choice == "6":
            break
        else:
            print("Invalid choice")

# ------------------ Account Menu ------------------
def account_menu():
    while True:
        print("\n--- ACCOUNTS ---")
        print("1. Create Account")
        print("2. List Accounts")
        print("3. Delete Account")
        print("4. Back to Main Menu")
        choice = input("Choose option: ")

        if choice == "1":
            acc_manager.create(
                input("ID: "), 
                input("Name: "), 
                input("Type: "), 
                input("Currency: ")
            )
            print("Account created.")
        elif choice == "2":
            for acc in acc_manager.list_all():
                print(acc)
        elif choice == "3":
            acc_id = input("ID to delete: ")
            try:
                acc_manager.delete(acc_id)
                print("Account deleted.")
            except Exception as e:
                print(e)
        elif choice == "4":
            break
        else:
            print("Invalid choice")

# ------------------ Transaction Menu ------------------
def transaction_menu():
    while True:
        print("\n--- TRANSACTIONS ---")
        print("1. Create Transaction")
        print("2. List Transactions")
        print("3. Delete Transaction")
        print("4. Back to Main Menu")
        choice = input("Choose option: ")

        if choice == "1":
            tr_manager.create(
                input("ID: "), 
                input("Account ID: "), 
                input("Date (YYYY-MM-DD): "), 
                input("Amount: "), 
                input("Description: "), 
                input("Category: ")
            )
            print("Transaction created.")
        elif choice == "2":
            for tr in tr_manager.list_all():
                print(tr)
        elif choice == "3":
            tr_id = input("ID to delete: ")
            try:
                tr_manager.delete(tr_id)
                print("Transaction deleted.")
            except Exception as e:
                print(e)
        elif choice == "4":
            break
        else:
            print("Invalid choice")

# ------------------ Budget Menu ------------------
def budget_menu():
    while True:
        print("\n--- BUDGETS ---")
        print("1. Create Budget")
        print("2. List Budgets")
        print("3. Delete Budget")
        print("4. Back to Main Menu")
        choice = input("Choose option: ")

        if choice == "1":
            bud_manager.create(
                input("ID: "), 
                input("Month (YYYY-MM): "), 
                input("Category: "), 
                input("Limit Amount: ")
            )
            print("Budget created.")
        elif choice == "2":
            for b in bud_manager.list_all():
                print(b)
        elif choice == "3":
            b_id = input("ID to delete: ")
            try:
                bud_manager.delete(b_id)
                print("Budget deleted.")
            except Exception as e:
                print(e)
        elif choice == "4":
            break
        else:
            print("Invalid choice")

# ------------------ Save / Load CSV ------------------
def save_all():
    try:
        CSVStorage.save("accounts.csv",
                        [vars(a) for a in acc_manager.list_all()],
                        ["id","name","acc_type","currency"])
        CSVStorage.save("transactions.csv",
                        [vars(t) for t in tr_manager.list_all()],
                        ["id","account_id","date","amount","description","category"])
        CSVStorage.save("budgets.csv",
                        [vars(b) for b in bud_manager.list_all()],
                        ["id","month","category","limit_amount"])
        print("All data saved to CSV successfully.")
    except StorageError as e:
        print(e)

def load_all():
    try:
        for a in CSVStorage.load("accounts.csv"):
            acc_manager.create(a["id"], a["name"], a["acc_type"], a["currency"])
        for t in CSVStorage.load("transactions.csv"):
            tr_manager.create(t["id"], t["account_id"], t["date"], t["amount"], t["description"], t["category"])
        for b in CSVStorage.load("budgets.csv"):
            bud_manager.create(b["id"], b["month"], b["category"], b["limit_amount"])
        print("All data loaded from CSV successfully.")
    except StorageError as e:
        print(e)

# ------------------ Run CLI ------------------
if __name__ == "__main__":
    main_menu()
