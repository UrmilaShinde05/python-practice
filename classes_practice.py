
"""#Scope of variables in python

from ast import Store


def scope_test():
    def do_local():
        spam = "local spam"

    def do_nonlocal():
        nonlocal spam
        spam = "nonlocal spam"

    def do_global():
        global spam
        spam = "global spam"

    spam = "test spam"
    do_local()
    print("After local assignment:", spam)
    do_nonlocal()
    print("After nonlocal assignment:", spam)
    do_global()
    print("After global assignment:", spam)

scope_test()
print("In global scope:", spam)"""

#_________________________________________________________________________________________________________________________
"""
class Dog:

    kind = 'canine'         # class variable shared by all instances

    def __init__(self, name):
        self.name = name    # instance variable unique to each instance

d = Dog('Fido')
e = Dog('Buddy')
print(d.kind)                  # shared by all dogs
print(e.kind)                  # shared by all dogs
print(d.name)                  # unique to d
print(e.name)                  # unique to e"""

#________________________________________________________________________________________________________________

"""class Dog:

    def __init__(self, name):
        self.name = name
        self.trick = []  # creates a new empty list for each dog

    def add_tricks(self, trick):
        self.trick.append(trick)

d = Dog('Fido')
e = Dog('Buddy')
d.add_tricks('roll over')
e.add_tricks('play dead')
print(d.trick)
print(e.trick)"""

#___________________________________________________________________________________

#Random Remark

"""class Warehouse:
   purpose = 'storage'
   region = 'west'

w1 = Warehouse()
print(w1.purpose, w1.region)

w2 = Warehouse()

w2.region = "east"

print(w2.purpose, w2.region)
"""
#__________________________________________________________________________________________

#Now f, g and h are all attributes of class C that refer to function objects, 
# and consequently they are all methods of instances of C — h being exactly equivalent to g. 
# Note that this practice usually only serves to confuse the reader of a program.

"""# Function defined outside the class
def f1(self, x, y):
    return min(x, x+y)

class C:
    f = f1

    def g(self):
        return 'hello world'

    h = g"""

#______________________________________________________________________________________________

"""#Level 1: printing and variables

# Print your name.
# Store your age in a variable called age, and print it.
# Store two numbers, a = 4 and b = 6, and print their sum.

class Calculator:

    def printing(self, name, age):
        print(f"Hello, {name}")
        print(f"Age : {age}")



    def add(self, a, b):
        return a + b

#Level 3: simple decisions
#Ask for a number. Print "positive" if it's above 0, and "not positive" otherwise.
#Ask for a number. Print "even" if it's even, and "odd" if it's odd.

    def is_positive(self, a):
        return a > 0
    
    def is_even(self, a):
        return a % 2 == 0

#Level 4: simple loops
#Print the numbers 1 to 5, one per line, using a for loop.
#Print the numbers 10 down to 1 using a while loop.

    def print_range(self, start, end):
        
         for num in range(start, end + 1):
             print(num,"\n")

    def count_down(self, start):

            num = start

            while num >= 1:
             print(num)
             num -= 1

calc = Calculator()
name = input("Enter you name:")
age =int(input("Enter your Age"))
calc.printing(name,age)

a = int(input("Enter 1st Num:"))
b = int(input("Enter 2nd Num: "))

print("Sum :", calc.add(a,b))

n = int(input("Enter a number: "))
print(calc.is_positive(n))

a = int(input("Enter The No."))
print("Positive" if calc.is_positive(n) else "Not positive")
print("Even" if calc.is_even(n) else "Odd")

calc.print_range(1, 5)
calc.count_down(10)"""

#____________________________________________________________________________________________________

class Shape:

    def area_square(self, side):
        return side * side

    def area_rectangle(self, length, breadth):
        return length * breadth

class Student:

    def __init__(self):
        self.name = ""
        self.marks = []

    def set_name(self, name):
        self.name = name

    def show(self):
        print(f"Student: {self.name}")

    def add_marks(self, mark):
            self.marks.append(mark)

class Checker:

    def grade(self, score):

        if score >= 90:
            return "A"
        elif score >= 70:
            return "B" 
        elif score >= 50:
            return "C"
        else:
            return "F"

    def is_adult(self, age):

        if age >=18 :
            return True
        else:
            return False
class Counter:

    def count_up(self, n):

        for num in range(1, n + 1):
            print(num)

    def total_even(self, nums):
        total = 0
        for num in nums:
            if num % 2 == 0:
                total += num
        return total

# Calls go outside the classes, without print around methods that print
s = Student()
s.set_name("Ravi")
s.show()
s.add_marks(70)
s.add_marks(80)
s.add_marks(90)
print("Marks:", s.marks)

c = Checker()
print(c.grade(85))     
print(c.grade(30))    

counter = Counter()
counter.count_up(3)
print(counter.total_even([1, 2, 3, 4])) 







        













    







    



    



