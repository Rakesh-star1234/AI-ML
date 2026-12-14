
# Q43: Find the Second Largest Element in a List

numbers = [10, 25, 8, 40, 15, 30]

unique_numbers = list(set(numbers))
unique_numbers.sort()

second_largest = unique_numbers[-2]

print("Second Largest Element:", second_largest)
