class User:
    def __init__(self, visitor_id):
        self.visitor_id = visitor_id
        self.views = []
        self.cart = []
        self.purchases = []

    def add_interaction(self, event, item_id):
        if event == "view":
            self.views.append(item_id)

        elif event == "addtocart":
            self.cart.append(item_id)

        elif event == "transaction":
            self.purchases.append(item_id)

    def __repr__(self):
        return (
            f"User({self.visitor_id}, "
            f"Views={len(self.views)}, "
            f"Cart={len(self.cart)}, "
            f"Purchases={len(self.purchases)})"
        )