class Account:
    def __init__(self, tenant_id,name,type, opening_balance, current_balance):
        self.tenant_id = tenant_id
        self.name = name
        self.type = type # will income, expense
        self.opening_balance = opening_balance
        self.current_balance = current_balance
        

    def __str__(self):
        return f"Tenant ID: {self.tenant_id}, Name: {self.name}, Type: {self.type}, Opening Balance: {self.opening_balance}, Current Balance: {self.current_balance}"
