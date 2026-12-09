"""def greet():
    print("Hello, world!")

greet()"""

#_________________________________________________________________________________
"""
def greet(name):
    print(f"Hello, {name}!")

greet("Urmila")    
greet("Aarav")  """ 

#_____________________________________________________________________________________

"""def greet(name, greeting):
    print(f"{greeting}, {name}! ")

greet("Urmila" , "Hi")"""

#_____________________________________________________________________________________

"""def greet(name, greeting = "Hello"):
    print(f"{greeting}, {name}")

greet("Urmila")
greet("Urmila", "Welcome!")"""

#__________________________________________________________________________________________

#Return values from functions

"""def add(a,b):
    return a + b

x = add(3,4)
print(x)

print(add(5,2) * 10 )"""
#_________________________________________________________________________________________
"""
def get_cordinates():
    return 10.2, 12.0

x, y = get_cordinates()
print(f"x: {x} , y: {y}")"""

#_____________________________________________________________________________________

#Functions with no return value result is none
"""def greet(name):
    print(f"Hello, {name}!")

result = greet("Alex")
print(result) """

#_________________________________________________________________________________

#Local variables (Name Error Example)

"""def calculate_total(price, tax):
    total = price + tax
    return total

calculate_total(1300 , 20)
print(total)"""
#____________________________________________________________________________________

#Global variable
"""
message = "Hello"

def greet():
    print(message)   # Reading a global variable is fine

greet() """             # Output: Hello

#________________________________________________________________________________________

#Global Variable 

"""color = "blue"

def change_color():
    color = "red"   # This creates a new local variable, not the global one

change_color()
print(color)        # Output: blue"""

#___________________________________________________________________________________________

#Global Keyword 

count = 0

"""def increment():
    global count
    count = count + 1

increment()
print(count)   # Output: 1"""

#____________________________________________________________________________________________


"""def increment(count):
    return count + 1

count = 0
count = increment(count)
print(count)   # Output: 1"""

#_________________________________________________________________________________________________

"""def find_largest_number(numbers: list[int]) -> int | None:
    
    Find the largest number in a list.
    
    numbers: a list of integers
    
    Returns the largest number in the list.
    If the list is empty, returns None (meaning "no value").
  
    if not numbers:  # if the list is empty
        return None
    
    largest = numbers[0]
    for number in numbers:
        if number > largest:
            largest = number
    
    return largest

print(find_largest_number([4, 17, 9]))
print(find_largest_number([]))"""

#___________________________________________________________________________________

"""total_price = 100
item_count = 0

try:
    average_price = total_price / item_count
    print(average_price)
except ZeroDivisionError:
    print("Error: Can't divide by zero. The cart has no items.")

print("Program continues running")
"""
#____________________________________________________________________________________

"""def check_age(age_text):
    Return the age as an int from 0 to 150, or None if the input is invalid.
    try:
        age = int(age_text)
    except (ValueError, TypeError):
        return None

    if age < 0 or age > 150:
        return None

    return age

print(check_age("25"))
print(check_age("abc"))
print(check_age("-5"))
print(check_age("200"))"""

#_______________________________________________________________________________________________________

"""def check_age(age_text):
    
    try:
        age = int(age_text)
    except(ValueError,TypeError):
        return None
    
    if age < 0 or age > 150:
        return None

    return age

print(check_age("25"))
print(check_age("abc"))
print(check_age("-5"))
print(check_age("200"))"""

#______________________________________________________________________________________

def double(n):
    return n * 2

print(double(5))
print(double(double(3)))
    
#_____________________________________________________________________________________

#Write a function is_even(n) that returns True if n is even and False if it isn't.

def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False

is_even(4)  # Returns True
is_even(7)  # Returns False


