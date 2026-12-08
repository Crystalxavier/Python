class ShoppingCart:
    def __init__(self, total):
        self.total = total

    def __add__(self, other):
        return ShoppingCart(self.total + other.total)

    def display(self):
        print("Total Price:", self.total)


cart1 = ShoppingCart(500)
cart2 = ShoppingCart(1000)

cart3 = cart1 + cart2

cart3.display()