#Largest number: Given a list nums, return the largest value without using max().
#[3, 9, 2, 7] → 9
def largest_number(nums):
    largest_number = nums[0]

    for num in nums:

        if num > largest_number:

            largest_number = num

    return largest_number


#Second largest: Return the second largest distinct value in nums. Return None if there isn't one.
#[3, 9, 2, 9, 7] → 7

def second_largest(nums):

    unique = sorted(set(nums))

    if len(unique) < 2 :
        return None
    return unique[-2]

print(second_largest([3, 9, 2, 9, 7])) 

#Reverse a list: Return a new list with the items in reverse order, without using reverse() or [::-1].
#[1, 2, 3] → [3, 2, 1]

def reverse_list(nums):

    result = []

    for i in range(len(nums) - 1, -1, -1):
        result.append(nums[i])

    return result

print(reverse_list([5, 6, 7]))

#Remove duplicates: Return a list with each value kept once, in the original order.
#[1, 2, 2, 3, 1] → [1, 2, 3]

def remove_list_duplicate(nums):

    duplicate_num = []

    for num in nums:
        
        if num not in duplicate_num:
            duplicate_num.append(num)
    
    return duplicate_num

print(remove_list_duplicate([1, 2, 2, 3, 1]))

#Palindrome: Return True if the string reads the same forwards and backwards, ignoring case.
#"Level" → True

def is_palindrome(text):
    text = text.lower()
    return text == text[::-1]

print(is_palindrome("MADAM"))   # True
print(is_palindrome("Level"))   # True
print(is_palindrome("Python"))  # False



