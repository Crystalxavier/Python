class Product:
    def __init__(self, pid, pname):
        self.pid = pid
        self.pname = pname


class Supplier:
    def __init__(self, sname, contact):
        self.sname = sname
        self.contact = contact


class Inventory(Product, Supplier):
    def __init__(self, pid, pname, sname, contact):
        Product.__init__(self, pid, pname)
        Supplier.__init__(self, sname, contact)

    def display(self):
        print("\nProduct Details")
        print("Product ID:", self.pid)
        print("Product Name:", self.pname)
        print("Supplier Name:", self.sname)
        print("Contact Number:", self.contact)


obj = Inventory(101, "Laptop", "ABC Company", "9876543210")

obj.display()