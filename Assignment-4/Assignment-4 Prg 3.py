class Polygon:
    def input_sides(self, n):
        sides = []

        for i in range(n):
            value = float(input("Enter side: "))
            sides.append(value)

        return sides


class Triangle(Polygon):
    def area(self):
        s = self.input_sides(3)

        a, b, c = s
        semi = (a + b + c) / 2

        area = (semi * (semi-a) * (semi-b) * (semi-c)) ** 0.5

        print("Area of Triangle:", area)


class Rectangle(Polygon):
    def area(self):
        s = self.input_sides(2)

        area = s[0] * s[1]

        print("Area of Rectangle:", area)


class Square(Polygon):
    def area(self):
        s = self.input_sides(1)

        area = s[0] * s[0]

        print("Area of Square:", area)


print("1. Triangle")
print("2. Rectangle")
print("3. Square")

choice = int(input("Enter your choice: "))

if choice == 1:
    obj = Triangle()
elif choice == 2:
    obj = Rectangle()
elif choice == 3:
    obj = Square()
else:
    print("Invalid Choice")
    exit()

obj.area()