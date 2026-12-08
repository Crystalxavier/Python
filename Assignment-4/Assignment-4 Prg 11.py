class Time:
    def __init__(self, hours, minutes):
        self.hours = hours
        self.minutes = minutes

    def __add__(self, other):
        total_minutes = self.minutes + other.minutes
        total_hours = self.hours + other.hours

        total_hours += total_minutes // 60
        total_minutes = total_minutes % 60

        return Time(total_hours, total_minutes)

    def display(self):
        print("Time:", self.hours, "Hours",
              self.minutes, "Minutes")


t1 = Time(2, 40)
t2 = Time(1, 30)

t3 = t1 + t2

t3.display()