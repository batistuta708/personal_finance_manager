from personal_finance.models.account import Account
from personal_finance.exceptions import NotFoundError



class AccountManager:

    def __init__(self):
        self.accounts = {}

    def create(self, acc_id, name, acc_type, currency):
        account = Account(acc_id, name, acc_type, currency)
        self.accounts[acc_id] = account
        return account

    def list_all(self):
        return list(self.accounts.values())

    def get(self, acc_id):
        if acc_id not in self.accounts:
            raise NotFoundError("Account not found.")
        return self.accounts[acc_id]

    def delete(self, acc_id):
        if acc_id in self.accounts:
            del self.accounts[acc_id]
        else:
            raise NotFoundError("Account not found.")
