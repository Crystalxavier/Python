list1 = [10, 20, 30, 40, 50, 10, 50]

unique = sorted(set(list1))

second_smallest = unique[1]
second_largest = unique[-2]

print("Second Smallest Element:", second_smallest)
print("Second Largest Element:", second_largest)
