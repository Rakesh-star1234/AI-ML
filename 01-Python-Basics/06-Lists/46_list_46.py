
# Q46: Remove Duplicates While Maintaining Order

numbers = [10, 20, 10, 30, 20, 40, 50]

unique_numbers = []

for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)

print("Original List:", numbers)
print("List After Removing Duplicates:", unique_numbers)
