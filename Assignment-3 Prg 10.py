def add_numbers(*args):
    total = 0

    for num in args:
        total += num

    print("Sum:", total)


def student_details(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)


add_numbers(10, 20, 30, 40)

student_details(
    name="Rahul",
    age=21,
    course="MCA"
)