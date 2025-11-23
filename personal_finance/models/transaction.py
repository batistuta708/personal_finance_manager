class Transaction:
    def __init__(self, tr_id, account_id, date, amount, description, category):
        self.id = tr_id
        self.account_id = account_id
        self.date = date
        self.amount = amount
        self.description = description
        self.category = category

    def __str__(self):
        return f"{self.id} - {self.amount} ({self.category})"


class IncomeTransaction(Transaction):
    pass


class ExpenseTransaction(Transaction):
    pass
