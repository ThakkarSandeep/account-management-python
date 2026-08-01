class Category:
    __tablename__ = 'categories'
    def __init__(self, tenant_id, category, type, created_by_id):
        self.tenant_id = tenant_id
        self.category = category   
        self.type = type # will income, expense
        self.created_by_id = created_by_id

    def __str__(self):
        return f"Tenant ID: {self.tenant_id}, Category: {self.category}, Type: {self.type}, Created By ID: {self.created_by_id}"