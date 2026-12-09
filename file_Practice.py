"""# 1. Create fruits.txt and write four fruit names into it, one per line
with open("fruits.txt", "w") as file:
    file.write("Apple\n")
    file.write("Banana\n")
    file.write("Mango\n")
    file.write("Orange\n")

# 2. Read fruits.txt and print how many lines it has
with open("fruits.txt", "r") as file:
    lines = file.readlines()
    print("Number of lines in fruits.txt:", len(lines))

# 3. Ask the user for a fruit and add it to the end of fruits.txt
with open("fruits.txt", "a") as file:
    fruit_name = input("Enter a fruit name to add: ")
    file.write(fruit_name + "\n")

# 4. Read fruits.txt and print each fruit name in capital letters
with open("fruits.txt", "r") as file:
    for line in file:
        print(line.strip().upper())

# 5. Read fruits.txt and print only the fruits that start with "a"
with open("fruits.txt", "r") as file:
    for line in file:
        if line.strip().lower().startswith("a"):
            print(line.strip())
"""
#_________________________________________________________________________________

# Step 1: create the file and write fruits
with open("fruits.txt", "w") as file:
    file.write("Apple\n")
    file.write("Banana\n")
    file.write("Mango\n")
    file.write("Orange\n")

# Step 2: count the lines
with open("fruits.txt", "r") as file:
    lines = file.readlines()
    print("Number of Lines in File contain: ", len(lines))

# Step 3: add a new fruit at the end
name = input("Enter the Fruit name:")
with open("fruits.txt", "a") as file:
    file.write(name + "\n")

# Step 4: print each fruit in capital letters
with open("fruits.txt" , "r") as file:
    for line in file:
        print(line.strip().upper())

# Step 5: print fruits that start with "a"
with open("fruits.txt", "r") as file:
    for line in file:
        if line.startswith("J"):
            print(line.strip())
    

    


