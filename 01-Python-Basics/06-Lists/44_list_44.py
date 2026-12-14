
# Q44: Find the Second Smallest Element in a List

numbers = [10, 25, 8, 40, 15, 30]

unique_numbers = list(set(numbers))
unique_numbers.sort()

second_smallest = unique_numbers[1]

print("Second Smallest Element:", second_smallest)
  