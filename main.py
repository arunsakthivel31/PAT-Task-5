## 1. Filter out people under 18 and then map the remaining people's names to a new list.
from functools import reduce
from itertools import product

Employee_list = [ {"name": "Arun", "age": "29"},
                  {"name": "Kumar", "age": "25"},
                  {"name": "Nithya", "age": "23"},
                  {"name": "Harsha", "age": "10"},
                  {"name": "Pasuthan", "age": "15"},
                  {"name": "Harini", "age": "18"}]  # list of dictionaries
adults = filter(lambda people: int(people["age"]) >= 18, Employee_list) # Filter the 18 years old Employee using lambda
adult_names = list(map(lambda people:people["name"], adults)) # Map only the names of the filtered people
print(f"Employee list above age 18 :{adult_names}") # Print the filtered list


########################################################################################################################

## 2. Given a list of numbers, use the reduce function and a lambda expression to calculate the product of all the numbers in the list.

num = [1,2,3,4,5,6]
product = reduce(lambda x,y:x*y, num)
print(f"Product of all the numbers : {product}")


########################################################################################################################

## 3. Write a list comprehension that creates a new list of squares of even numbers from a given list, using a lambda function to check for even numbers.

num = [1,2,3,4,5,6,7,8,9]
square_even = [x*x for x in num if (lambda n: n % 2 ==0)(x)]
print(f"Square of the even number : {square_even}")


########################################################################################################################

## 4. Write a lambda function to check if a given string is a number.

is_number = lambda s: s.isdigit()
print(is_number("12345"))
print(is_number("12.5"))
print(is_number("-123"))
print(is_number("abc"))
print(is_number("123a"))


########################################################################################################################

## 5. Use a lambda function to extract the year, month, and day from a datetime object.

from datetime import datetime
dt = datetime(2025, 2, 16)
extract_date = lambda d: (d.year, d.month, d.day)
result = extract_date(dt)
print("Year, Month, Day:", result)


########################################################################################################################

## 6. Create a lambda function to generate a Fibonacci series up to n terms.

fib = lambda a, b: a + b
n = 10
a, b = 0, 1
series = []
for i in range(n):
    series.append(a)
    a, b = b, fib(a, b)
print("Fibonacci series:", series)


########################################################################################################################