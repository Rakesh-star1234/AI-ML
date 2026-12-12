
# Q41: Find the largest even number in a list

numbers = [10, 25, 40, 15, 60, 35, 80]

even_numbers = []

for number in numbers:
    if number % 2 == 0:
        even_numbers.append(number)

largest = max(even_numbers)

print(largest)
