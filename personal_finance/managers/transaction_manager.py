from personal_finance.models.transaction import Transaction
from personal_finance.exceptions import NotFoundError



class TransactionManager:

    def __init__(self):
        self.transactions = {}

    def create(self, tr_id, account_id, date, amount, description, category):
        tr = Transaction(tr_id, account_id, date, amount, description, category)
        self.transactions[tr_id] = tr
        return tr

    def list_all(self):
        return list(self.transactions.values())

    def delete(self, tr_id):
        if tr_id in self.transactions:
            del self.transactions[tr_id]
        else:
            raise NotFoundError("Transaction not found.")
