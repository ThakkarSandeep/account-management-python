class Transaction:
    def __init__(self, category_id, user_id , amount, transaction_type, description, transaction_at):
        self.category_id = category_id
        self.user_id = user_id
        self.amount = amount
        self.transaction_type = transaction_type
        self.description = description
        self.transaction_at = transaction_at

    def __str__(self):
        return f"Category ID: {self.category_id}, User ID: {self.user_id}, Amount: {self.amount}, Type: {self.transaction_type}, Description: {self.description}, Transaction At: {self.transaction_at}"
    

expense1 = Transaction(1, 101, 50.0, "debit", "Grocery shopping", "2023-10-01 10:00:00")    

print(expense1.category_id)
print(expense1.user_id)
print(expense1.amount)
print(expense1.transaction_type)
print(expense1.description)
print(expense1.transaction_at)
# Output: Category ID: 1, User ID: 101, Amount: 50.0, Type: debit, Description: Grocery shopping, Transaction At: 2023-10-01 10:00:00