class Account:
    def __init__(self, acc_id, name, acc_type, currency):
        self.id = acc_id
        self.name = name
        self.acc_type = acc_type
        self.currency = currency

    def __str__(self):
        return f"{self.id} - {self.name} ({self.acc_type}, {self.currency})"


# Example subclass
class BankAccount(Account):
    def __init__(self, acc_id, name, currency):
        super().__init__(acc_id, name, "bank", currency)
