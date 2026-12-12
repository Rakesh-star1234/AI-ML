
# Q40: Find the sum of odd numbers in a list

numbers = [10, 15, 20, 25, 30, 35]

total = 0

for number in numbers:
    if number % 2 != 0:
        total += number

print(total)
