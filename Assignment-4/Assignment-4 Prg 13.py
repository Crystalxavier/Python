class Transport:
    def calculate_fare(self, distance):
        print("Transport Fare:", distance * 10)


class Bus(Transport):
    def calculate_fare(self, distance):
        print("Bus Fare:", distance * 5)


class Taxi(Transport):
    def calculate_fare(self, distance):
        print("Taxi Fare:", distance * 15)


b = Bus()
t = Taxi()

b.calculate_fare(10)
t.calculate_fare(10)