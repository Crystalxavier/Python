list1 = [10, 20, 30, 40]

# Aliasing
list2 = list1

# Cloning
list3 = list1.copy()

list2.append(60)

print("Original List:", list1)
print("Aliasing List:", list2)
print("Cloning List:", list3)
