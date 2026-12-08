class Vehicle:
    def __init__(self, number, brand):
        self.number = number
        self.brand = brand


class ElectricVehicle(Vehicle):
    def __init__(self, number, brand, capacity, price):
        super().__init__(number, brand)
        self.capacity = capacity
        self.price = price


n = int(input("Enter number of vehicles: "))

vehicles = []

for i in range(n):
    print("Enter details of vehicle", i + 1)

    number = input("Vehicle Number: ")
    brand = input("Brand: ")
    capacity = float(input("Battery Capacity: "))
    price = float(input("Price: "))

    v = ElectricVehicle(number, brand, capacity, price)
    vehicles.append(v)


highest = max(vehicles, key=lambda x: x.capacity)

print("\nVehicle with Highest Battery Capacity")
print("Vehicle Number:", highest.number)
print("Brand:", highest.brand)
print("Battery Capacity:", highest.capacity)
print("Price:", highest.price)