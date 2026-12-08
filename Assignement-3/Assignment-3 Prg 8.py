dict1 = {
    "Apple": 100,
    "Banana": 50,
    "Mango": 80
}

dict2 = {
    "Apple": 200,
    "Banana": 30,
    "Orange": 60
}

result = dict1.copy()

for key, value in dict2.items():
    if key in result:
        result[key] += value
    else:
        result[key] = value

print("First Dictionary:", dict1)
print("Second Dictionary:", dict2)
print("Merged Dictionary:", result)