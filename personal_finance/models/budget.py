class Budget:
    def __init__(self, b_id, month, category, limit_amount):
        self.id = b_id
        self.month = month
        self.category = category
        self.limit_amount = limit_amount

    def __str__(self):
        return f"{self.id} - {self.month} ({self.category}: {self.limit_amount})"
