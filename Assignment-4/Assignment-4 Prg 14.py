class AreaCalculation:
    def calculate_area(self, length, breadth=None):
        if breadth is None:
            area = length * length
            print("Area of Square:", area)
        else:
            area = length * breadth
            print("Area of Rectangle:", area)


obj = AreaCalculation()

obj.calculate_area(5)
obj.calculate_area(10, 5)