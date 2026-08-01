class Transaction:
    
    def __init__(self, tenant_id, account_id, user_id, category_id, type, amount, description, transaction_at, added_by_id):
        self.tenant_id = tenant_id
        self.account_id = account_id
        self.user_id = user_id
        self.category_id = category_id
        self.type = type    
        self.amount = amount
        self.description = description
        self.transaction_at = transaction_at
        self.added_by_id = added_by_id

    def __str__(self):
        return f"Tenant ID: {self.tenant_id}, Account ID: {self.account_id}, User ID: {self.user_id}, Category ID: {self.category_id}, Amount: {self.amount}, Type: {self.type}, Description: {self.description}, Transaction At: {self.transaction_at}, Added By ID: {self.added_by_id}"   