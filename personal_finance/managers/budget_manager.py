from personal_finance.models.budget import Budget
from personal_finance.exceptions import NotFoundError



class BudgetManager:

    def __init__(self):
        self.budgets = {}

    def create(self, b_id, month, category, limit_amount):
        b = Budget(b_id, month, category, limit_amount)
        self.budgets[b_id] = b
        return b

    def list_all(self):
        return list(self.budgets.values())

    def delete(self, b_id):
        if b_id in self.budgets:
            del self.budgets[b_id]
        else:
            raise NotFoundError("Budget not found.")
