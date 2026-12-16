
# Q17: Find the Second Largest Element in a Tuple

numbers = (10, 25, 8, 40, 15, 30)

unique_numbers = sorted(set(numbers))

second_largest = unique_numbers[-2]

print("Original Tuple:", numbers)
print("Second Largest Element:", second_largest)
