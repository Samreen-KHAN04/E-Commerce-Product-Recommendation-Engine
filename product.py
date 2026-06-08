class Product:
    def __init__(self, item_id, category_id=None):
        self.item_id = item_id
        self.category_id = category_id

    def __repr__(self):
        return f"Product(ID={self.item_id}, Category={self.category_id})"