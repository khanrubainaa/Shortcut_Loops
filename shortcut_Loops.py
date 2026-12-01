# 1. List comprehension: Squares from 1 to 10
squares = [number ** 2 for number in range(1, 11)]
print("Squares from 1 to 10:", squares)


# Normal loop version of Task 1:
# squares = []
# for number in range(1, 11):
#     squares.append(number ** 2)

# List comprehension is shorter because it combines
# creating a list, looping, and adding values into one line.


# 2. List comprehension: Even numbers from 1 to 20
even_numbers = [number for number in range(1, 21) if number % 2 == 0]
print("Even numbers from 1 to 20:", even_numbers)


# 3. Dictionary comprehension: Cubes from 1 to 5
cubes = {number: number ** 3 for number in range(1, 6)}
print("Number and their cubes:", cubes)


# 4. Lambda functions
square = lambda number: number ** 2
add_numbers = lambda first_number, second_number: first_number + second_number

print("Square of 5:", square(5))
print("Addition of 10 and 20:", add_numbers(10, 20))


# 5. Map with lambda: Double every number
numbers = [10, 20, 30, 40, 50]
doubled_numbers = list(map(lambda number: number * 2, numbers))

print("Doubled numbers:", doubled_numbers)


# 6. Filter with lambda: Numbers greater than 50
values = [15, 35, 55, 65, 45, 80, 25, 90]
greater_than_50 = list(filter(lambda number: number > 50, values))

print("Numbers greater than 50:", greater_than_50)
