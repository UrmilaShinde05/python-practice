#Vowel count: Return how many vowels (a, e, i, o, u) are in a string, ignoring case.
#"Python" → 1

def check_vowel(text):

    vowels = [ "a", "e", "i" , "o" , "u"]
    count = 0

    for letter in text.lower():

        if letter in vowels:
            count += 1

    return count

print(check_vowel("Python"))

#____________________________________________________________________________________________

#Reverse string: Return the string reversed, without using [::-1].
#"hello" → "olleh"

def reverse_string(text):

    letter = ""

    for i in range(len(text) - 1, -1, -1):
        letter += text[i]

    return letter

print(reverse_string("hello"))


#__________________________________________________________________________

## The repr() of a string adds string quotes and backslashes:
s = 'Hello, world.'
print(str(s))
print(repr(s))

#______________________________________________________________________________

#The str.rjust() method of string objects right-justifies a string in a field of a given 
# width by padding it with spaces on the left. There are similar methods str.ljust() and str.center(). 

for x in range(1, 11):

    print(repr(x).rjust(2), repr(x*x).rjust(3), end=' ')

    # Note use of 'end' on previous line

    print(repr(x*x*x).rjust(4))

#____________________________________________________________________________________
