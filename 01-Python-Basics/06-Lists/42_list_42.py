
# Q42: Find the smallest even number in a list

numbers = [10, 25, 40, 15, 60, 35, 80]

even_numbers = []

for number in numbers:
    if number % 2 == 0:
        even_numbers.append(number)

smallest = min(even_numbers)

print(smallest)
     