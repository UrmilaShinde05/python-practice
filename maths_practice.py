#Two-sum: Given a list nums and a number target, return the indexes of the two numbers that add up to target.
#[2, 7, 11, 15], target 9 → [0, 1]
"""
def two_sum(nums, target):

    for i in range(len(nums)):

        for j in range(i + 1, len(nums)):

            if nums[i] + nums[j] == target:

                return [i, j]

    return None

print(two_sum([2, 7, 11, 15], 17))"""


#Count characters: Return a dictionary showing how many times each character appears in a string.
#"aab" → {'a': 2, 'b': 1}

"""def count_characters(string):

    char_count = {}

    for char in string:

        if char in char_count:

            char_count[char] += 1

        else:

            char_count[char] = 1

    return char_count    

print(count_characters("Sweet")) """ 

#__________________________________________________________________________________________

#Prime check: Return True if n is a prime number, and False otherwise.
#7 → True, 9 → False

"""def is_prime(n):
    if n <= 1:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True

print(is_prime(7))   # True
print(is_prime(9))   # False
"""
#______________________________________________________________________________________________

#Sum of list: Return the total of all numbers in nums without using sum().
#[4, 5, 6] → 15

def sum_of_list(nums):
    total = 0

    for num in nums:
        total += num

    return total

print(sum_of_list([4, 5, 6]))  # 15

#_____________________________________________________________________________________________________

#Count evens: Return how many even numbers are in nums.
#[1, 2, 3, 4] → 2

"""def is_even(n):

    evens = []

    for i in n:
        
        if i % 2 == 0:
            evens.append(i)

    return evens

print(is_even([1, 2, 3, 4]))"""


#______________________________________________________________________________________________________

def is_prime(nums):
    if nums <= 1:
            return False

    for num in range(2, nums):
        
        if nums % num == 0: 

            return False   # found a divisor, so stop right away


    return True   # no divisor found, so it's prime


def prime_in_list(nums):
    primes = []

    for num in nums:

        if is_prime(num):
            primes.append(num)

    return primes

print(prime_in_list([2, 4, 7, 9, 11]))

#______________________________________________________________________________________________

#Minimum: Return the smallest value in nums without using min(). Return None for an empty list.
#[7, 2, 9] → 2

def minimum_num(nums):

    if nums == 0:
        return None

    min_num = nums[0]

    for num in nums:

        if num <min_num:

            min_num = num
    return min_num

print(minimum_num([7, 2, 9]))










    



