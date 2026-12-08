class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model


class Laptop(Device):
    def __init__(self, brand, model, ram, storage):
        super().__init__(brand, model)

        self.ram = ram
        self.storage = storage

    def display(self):
        print("\nLaptop Details")
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("RAM:", self.ram)
        print("Storage:", self.storage)


l = Laptop("HP", "Pavilion", "8GB", "512GB")

l.display()