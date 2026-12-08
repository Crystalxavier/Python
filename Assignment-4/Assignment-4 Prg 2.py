class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    def convert(self):
        fahrenheit = (self.celsius * 9 / 5) + 32
        print("Temperature in Fahrenheit:", fahrenheit)

    @staticmethod
    def below_freezing(temp):
        if temp < 0:
            print("Temperature is below freezing point")
        else:
            print("Temperature is above freezing point")


c = float(input("Enter temperature in Celsius: "))

t = Temperature(c)

t.convert()

Temperature.below_freezing(c)