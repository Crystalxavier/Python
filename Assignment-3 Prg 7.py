marks = {
    "Rahul": 85,
    "Priya": 95,
    "Amit": 75,
    "Neha": 90
}

sorted_dict = dict(
    sorted(marks.items(), key=lambda x: x[1])
)

print("Original Dictionary:", marks)
print("Sorted Dictionary:", sorted_dict)